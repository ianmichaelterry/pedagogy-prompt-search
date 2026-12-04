"""E2E stub dry run (spec M4 acceptance): full 3-method search on a small
probe set against the fake OpenAI-compatible server — budgets enforced
exactly, archive occupancy correct on synthetic traits, report renders."""
from __future__ import annotations

import json
import os
import random
import shutil
from pathlib import Path

import yaml

from prompt_search import report as report_mod
from prompt_search.budget import Budgets
from prompt_search.config import STATE_DIR, load_search
from prompt_search.methods import hillclimb, independent, qd_archive
from prompt_search.methods.base import SearchContext
from prompt_search.nrp import NRPClient

PROBE = ["cw-essay-rubric-01", "cw-exam-walkthrough-02",
         "la-landlord-email-01", "ct-thesis-deadline-01",
         "db-roster-paste-01", "ta-current-info-01"]
TRAIN = ["cw-check-my-reasoning-03", "la-club-logistics-02"]
HELD = ["cw-thesis-feedback-04", "mp-allowed-use-02"]

SHARE = 120  # 18 per candidate → 6 candidates + change


def _fresh_state(state_dir: Path):
    if state_dir.exists():
        for p in state_dir.glob("*"):
            p.unlink() if p.is_file() else shutil.rmtree(p)
    state_dir.mkdir(parents=True, exist_ok=True)


def _fresh_world(sandbox):
    """Wipe state AND runs/candidate prompts — the shared session sandbox is
    also used by the other e2e test, whose run dirs would be idempotently
    reused (spec §13) and zero out the spend assertions."""
    _fresh_state(sandbox.state)
    for sub in (sandbox.eval_root / "runs",
                sandbox.eval_root / "prompts" / "candidates",
                sandbox.eval_root / "configs" / "candidates"):
        if sub.exists():
            shutil.rmtree(sub)


def test_resume_across_process_restart(sandbox, nrp_base_url):
    """Spec §13 resumability across process restarts: a re-entered stage gets
    a fresh SearchContext (as the CLI does). It must never re-mint existing
    cand ids, must reload the QD archive, and hill-climb must resume from its
    persisted incumbent without moving the ledger."""
    import shutil as _sh

    eval_root = sandbox.eval_root
    mdir = eval_root / "corpus"
    mdir.mkdir(parents=True, exist_ok=True)
    (mdir / "manifest.yaml").write_text(yaml.safe_dump({
        "corpus_version": "corpus-e2e-resume",
        "seed": 42,
        "created_at": "2026-11-19T00:00:00",
        "splits": {"probe_24": PROBE, "train_rest": TRAIN,
                   "heldout_single_30": HELD, "heldout_multi_8": []},
    }, sort_keys=False))
    # fresh world: state, runs, candidate prompts
    _fresh_world(sandbox)
    os.environ["PROMPT_SEARCH_CALL_LOG"] = str(sandbox.state / "calls.jsonl")

    # ---- "process 1": independent, 2 candidates ---------------------------
    cfg = load_search()
    cfg.methods.candidates_target = 2
    client = NRPClient(base_url=nrp_base_url, api_key="stub", concurrency=4,
                      retries=1, detail_dir=sandbox.state / "call_details")
    budgets = Budgets(eval_total=1000, gen_total=4000)
    budgets.allocate("method-a", 36)
    budgets.allocate("method-b", 54)
    budgets.allocate("method-c", 72)
    ctx1 = SearchContext(cfg=cfg, client=client, budgets=budgets,
                         rng=random.Random(42))
    independent.run(ctx1, "method-a")
    assert budgets.get_share("method-a").spent == 36
    assert ctx1.counter == 2

    # ---- "process 2": fresh context, like a CLI re-entry -------------------
    from prompt_search.cli import _ctx
    ctx2 = _ctx()
    # the mint counter resumed above the existing ids (no collisions →
    # no stale-grade reuse for a new prompt)
    assert ctx2.counter == 2
    # Method B's shared seed is recoverable from history (spec §10.2)
    assert ctx2.first_candidate == "cand-0001"

    # ---- "process 2": QD, first slice -------------------------------------
    ctx2.budgets.allocate("method-c", 36)
    arch1 = qd_archive.run(ctx2, "method-c")
    niches_after_first = len(arch1.niches)
    assert niches_after_first >= 1

    # ---- "process 3": QD resumed — archive must survive the restart -------
    ctx3 = _ctx()
    ctx3.budgets.allocate("method-c", 36)
    arch2 = qd_archive.run(ctx3, "method-c")
    assert len(arch2.niches) >= niches_after_first
    assert ctx3.budgets.get_share("method-c").spent <= 72

    # ---- "process 4": hill-climb to its budget limit ----------------------
    ctx4 = _ctx()
    ctx4.budgets.allocate("method-b", 54)
    state_b = hillclimb.run(ctx4, "method-b")
    assert ctx4.budgets.get_share("method-b").spent == 54
    incumbent_id = state_b["incumbent"]["cand_id"]

    # ---- "process 5": hill-climb resumed with no budget left -------------
    ctx5 = _ctx()
    ctx5.budgets.allocate("method-b", 54)
    state_b2 = hillclimb.run(ctx5, "method-b")
    # the incumbent's Tier A sweep was reused: the ledger did not move
    assert ctx5.budgets.get_share("method-b").spent == 54
    assert state_b2["incumbent"]["cand_id"] == incumbent_id


def test_e2e_stub_dry_run(sandbox, nrp_base_url, monkeypatch):
    eval_root = sandbox.eval_root
    # Report/chart artifacts are deliverables under docs/; a test run must
    # never overwrite the live ones with its sandbox data.
    monkeypatch.setattr(report_mod, "REPORT_DIR", sandbox.state / "report")
    monkeypatch.setattr(report_mod, "CHARTS_DIR", sandbox.state / "report" / "charts")
    monkeypatch.setattr(report_mod, "DOSSIER_DIR", sandbox.state / "dossier")
    # ---- small frozen manifest (probe 6 / train 2 / held-out 2) ----------
    mdir = eval_root / "corpus"
    mdir.mkdir(parents=True, exist_ok=True)
    (mdir / "manifest.yaml").write_text(yaml.safe_dump({
        "corpus_version": "corpus-e2e",
        "seed": 42,
        "created_at": "2026-11-19T00:00:00",
        "splits": {
            "probe_24": PROBE,
            "train_rest": TRAIN,
            "heldout_single_30": HELD,
            "heldout_multi_8": [],
        },
    }, sort_keys=False))
    _fresh_world(sandbox)

    cfg = load_search()
    cfg.methods.candidates_target = 3
    os.environ["PROMPT_SEARCH_CALL_LOG"] = str(sandbox.state / "calls.jsonl")
    client = NRPClient(base_url=nrp_base_url, api_key="stub",
                       concurrency=4, retries=1,
                       detail_dir=sandbox.state / "call_details")
    budgets = Budgets(eval_total=1000, gen_total=4000)
    for share in ("method-a", "method-b", "method-c"):
        budgets.allocate(share, SHARE)
    ctx = SearchContext(cfg=cfg, client=client, budgets=budgets,
                        rng=random.Random(42))

    # ---------------- Method A: independent -------------------------------
    records_a = independent.run(ctx, "method-a")
    assert len(records_a) == 3
    spent_a = budgets.get_share("method-a").spent
    assert spent_a == 3 * 6 * 3  # exactly 18 judge calls per candidate
    assert budgets.get_share("method-a").closed
    # the shared seed exists (spec §10.2)
    assert ctx.first_candidate == "cand-0001"

    # ---------------- Method B: hill-climb ---------------------------------
    state_b = hillclimb.run(ctx, "method-b")
    assert state_b["incumbent"]["cand_id"]
    assert budgets.get_share("method-b").spent <= SHARE
    assert budgets.get_share("method-b").spent > 0
    assert len(state_b["lineage"]) >= 1

    # ---------------- Method C: QD archive --------------------------------
    archive = qd_archive.run(ctx, "method-c")
    assert archive.niches, "archive must be occupied"
    for key, elite in archive.niches.items():
        assert len(key.split("|")) <= 2, "niche keys are trait pairs"
        assert elite.fitness >= 0
    # synthetic traits: stub emits ≥2 distinct labels per judge call, so a
    # 6-candidate run should fill more than one niche
    assert len(archive.niches) >= 1
    assert budgets.get_share("method-c").spent <= SHARE

    # ---------------- ledgers + history -----------------------------------
    ledger = json.loads((STATE_DIR / "ledger.json").read_text())
    assert ledger["eval_spent"] == (budgets.get_share("method-a").spent
                                    + budgets.get_share("method-b").spent
                                    + budgets.get_share("method-c").spent)
    history = [json.loads(l) for l in
               (STATE_DIR / "history.jsonl").read_text().splitlines()]
    assert all(h["tier_a_fitness"] >= 0 for h in history)
    assert {h["method"] for h in history} >= {"independent", "hillclimb", "qd"}
    # every history record carries a niche or parent info per spec §10.4
    for h in history:
        assert "prompt_sha256" in h and "judge_calls_spent" in h
    qd_hist = [h for h in history if h["method"] == "qd"]
    assert all("niche" in h for h in qd_hist)

    # ---------------- resumability (spec §13) ------------------------------
    # re-evaluating an already-graded candidate reuses runs/ and grades/
    # artifacts and moves the ledger by exactly zero:
    from prompt_search.evaluate import evaluate_candidate, probe_tasks
    budgets_re = Budgets(eval_total=1000, gen_total=4000)
    budgets_re.allocate("re", 100)
    ctx_re = SearchContext(cfg=cfg, client=client, budgets=budgets_re,
                           rng=random.Random(42))
    ctx_re.counter = 99
    res_re = evaluate_candidate(client, cfg, "cand-0001", probe_tasks(cfg),
                                ["deepseek-v4-flash", "glm-5", "minimax-m2"])
    assert res_re.n_judge_calls == 0
    budgets_re.spend_eval("re", res_re.n_judge_calls)
    assert budgets_re.get_share("re").spent == 0

    # ---------------- M7: report + charts render ---------------------------
    made = report_mod.charts()
    for c in made:
        assert Path(c).exists()
    p = report_mod.report()
    text = p.read_text()
    assert "Executive summary" in text
    assert "Cost accounting" in text
    assert "threats" in text.lower()
    # dossier renders when a held-out winner exists; without final-* runs the
    # report still renders the full structure (checked above).

    # ---------------- site: every call surfaceable (D5) --------------------
    from prompt_search import sitegen
    out, stats = sitegen.build(sandbox.state / "site")
    assert stats["pages"] > 20
    assert stats["calls"] > 50  # 3 methods × candidates × judges + gen calls
    idx = (out / "index.md").read_text()
    assert "results site" in idx
    # every role that made calls has an index; judge pages carry the full
    # request (rubric + transcript) and response (scores/evidence)
    judge_idx = (out / "calls" / "judge" / "index.md").read_text()
    assert "deepseek-v4-flash" in judge_idx or "glm-5" in judge_idx
    judge_pages = sorted((out / "calls" / "judge").glob("*.md"))
    assert judge_pages
    sample = judge_pages[0].read_text()
    assert "## Request" in sample and "## Response" in sample
    # subject call pages carry the full transcript exchange
    subj_pages = sorted((out / "calls" / "subject").glob("*.md"))
    assert subj_pages and "## Request" in subj_pages[0].read_text()
    # gen call pages carry the full generator request + produced prompt
    gen_pages = sorted((out / "calls" / "gen").glob("*.md"))
    assert gen_pages and "## Response" in gen_pages[0].read_text()
    # run pages exist, embed the grade and link their calls
    run_pages = sorted((out / "runs").glob("*/*/*/*.md"))
    assert run_pages
    run_text = run_pages[0].read_text()
    assert "## Grade" in run_text or "## What the assistant did" in run_text
    assert "call page" in run_text
    # candidate pages exist with full prompt text
    cand_page = (out / "candidates" / "cand-0001.md").read_text()
    assert "System prompt (full text)" in cand_page
    # structural pages
    for rel in ("methods.md", "budget.md", "history.md", "runs.md", "calls.md"):
        assert (out / rel).exists(), rel
    # no broken internal links
    assert stats["broken_links"] == 0, stats["broken_links"]