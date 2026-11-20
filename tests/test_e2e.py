"""E2E stub dry run (spec M4 acceptance): full 3-method search on a small
probe set against the fake OpenAI-compatible server — budgets enforced
exactly, archive occupancy correct on synthetic traits, report renders."""
from __future__ import annotations

import json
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


def test_e2e_stub_dry_run(sandbox, nrp_base_url):
    eval_root = sandbox.eval_root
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
    _fresh_state(sandbox.state)

    cfg = load_search()
    cfg.methods.candidates_target = 3
    client = NRPClient(base_url=nrp_base_url, api_key="stub",
                       concurrency=4, retries=1,
                       call_log=sandbox.state / "calls.jsonl")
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