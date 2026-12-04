# prompt-search CLI (spec §5.2 Makefile targets).
from __future__ import annotations

import json
import os
import random
import subprocess
import sys
from pathlib import Path

import click
import yaml

from . import calibrate as calib
from . import corpus as corpus_mod
from . import distill, report as report_mod
from .budget import BudgetExhausted, Budgets, load_or_init
from .config import EVAL_ROOT, REPO_ROOT, STATE_DIR, load_roster, load_search
from .evaluate import (evaluate_candidate, has_reusable_runs, heldout_tasks,
                       sweep_cost, write_candidate)
from .methods import hillclimb, independent, qd_archive
from .methods.base import SearchContext
from .nrp import NRPClient

METHODS = {"independent": independent, "hillclimb": hillclimb, "qd_archive": qd_archive}
SHARES = {"independent": "method-a", "hillclimb": "method-b", "qd_archive": "method-c"}


def _client(cfg) -> NRPClient:
    # One global metadata log for every call, driver process AND subprocesses
    # (subprocesses inherit the env var; run_task also sets it defensively).
    os.environ.setdefault("PROMPT_SEARCH_CALL_LOG", str(STATE_DIR / "calls.jsonl"))
    return NRPClient(
        base_url=None,
        api_key=None,
        concurrency=cfg.concurrency,
        retries=int(os.environ.get("NRP_RETRIES", cfg.retries)),
        detail_dir=STATE_DIR / "call_details",
    )


def _read_history() -> list[dict]:
    p = STATE_DIR / "history.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def _ctx() -> SearchContext:
    cfg = load_search()
    b, _ = load_or_init(STATE_DIR, cfg.eval_budget_total, cfg.gen_budget_total)
    for name, amount in (("calibration", cfg.eval_budget_calibration),
                         ("baselines", cfg.eval_budget_baselines),
                         ("method-a", cfg.eval_budget_per_method),
                         ("method-b", cfg.eval_budget_per_method),
                         ("method-c", cfg.eval_budget_per_method),
                         ("final", cfg.eval_budget_final),
                         ("qd-elites", cfg.eval_budget_qd_elites),
                         ("probe", cfg.eval_budget_probe)):
        b.ensure_allocation(name, amount)
    rng = random.Random(cfg.sampling["seed"])
    ctx = SearchContext(cfg=cfg, client=_client(cfg), budgets=b, rng=rng)
    # resume (spec §13): never re-mint a cand id whose runs already exist —
    # a collision would silently pair a new prompt with stale grades.
    import re as _re

    def _num(s: str) -> int | None:
        m = _re.match(r"cand-(\d+)$", str(s))
        return int(m.group(1)) if m else None

    nums = [n for h in _read_history() if (n := _num(h.get("cand_id", ""))) is not None]
    nums += [n for p in (EVAL_ROOT / "prompts" / "candidates").glob("cand-*.md")
             if (n := _num(p.stem)) is not None]
    ctx.counter = max(nums + [0])
    # Method B seeds from Method A's first candidate (spec §10.2) — also
    # across process restarts, so a resumed hill-climb climbs the same hill.
    seed_rec = next((h for h in _read_history()
                     if h.get("method") == "independent" and h.get("iteration") == 1), None)
    if seed_rec is not None:
        p = EVAL_ROOT / "prompts" / "candidates" / f"{seed_rec['cand_id']}.md"
        if p.exists():
            ctx.first_candidate = seed_rec["cand_id"]
            ctx.first_prompt = p.read_text()
    b.set_ledger = None
    return ctx


@click.group()
def cli():
    """Pedagogical prompt search driver (see docs/SPEC.md)."""


@cli.result_callback()
def _exit_with_code(rc, **_kw):
    # click groups swallow subcommand return values — the driver's `return 1`
    # paths (lint failures, missing artifacts, unaffordable stages) must
    # become non-zero process exits or the overnight runner sees rc=0.
    if isinstance(rc, int) and rc != 0:
        sys.exit(rc)


@cli.command()
def smoke():
    """M0: roster probe + one completion per role + ledger init."""
    cfg = load_search()
    b, path = load_or_init(STATE_DIR, cfg.eval_budget_total, cfg.gen_budget_total)
    client = _client(cfg)
    client.retries = 1  # connectivity probe, not a resilience test
    roster = load_roster()
    generator = roster.generator
    models = sorted(set(roster.judge_ids() + [roster.subject, roster.user_sim,
                                               generator, roster.validator,
                                               roster.user_sim_fallback]))
    try:
        available = set(client.list_models())
    except Exception as e:  # noqa: BLE001
        click.echo(f"FAILED to list models: {e}", err=True)
        return 1
    click.echo(f"endpoint: {cfg.endpoint}")
    click.echo(f"available: {', '.join(sorted(available))}")
    missing = [m for m in models if m not in available]
    for m in models:
        mark = "OK " if m in available else "MISS"
        click.echo(f"  [{mark}] {m}")
    for m in models:
        if m not in available:
            continue
        try:
            out = client.chat(m, [{"role": "user", "content": "Say OK."}],
                              role_tag="validator" if m in roster.judge_ids() else "gen")
            click.echo(f"  completion {m}: {out.strip()[:40]!r}")
        except Exception as e:  # noqa: BLE001
            click.echo(f"  completion {m}: FAILED {e}", err=True)
    if missing:
        click.echo(f"missing from endpoint: {', '.join(missing)}", err=True)
    b.save(path)
    click.echo(f"ledger: {path}")
    return 0


@cli.command()
@click.option("--refs", is_flag=True, default=False, help="draft the 30 calibration references")
def calibrate(refs):
    """M2: judge calibration vs gold labels + agreement report."""
    cfg = load_search()
    if refs or not any((EVAL_ROOT / "calibration" / "references").glob("calib-*.yaml")):
        paths = calib.draft_references()
        click.echo(f"drafted {len(paths)} references (awaiting team spot-review)")
        return 0
    client = _client(cfg)
    roster = load_roster()
    # §13 resumability: an existing agreement report means calibration already
    # ran; re-judging would double-spend the calibration share (150 judge
    # calls). Delete the report to force a re-run.
    if (EVAL_ROOT / "calibration" / "results" / "agreement.json").exists():
        click.echo("agreement report exists — skipping (delete to re-run)")
        return 0
    ctx = SearchContext(cfg=cfg, client=client,
                        budgets=load_or_init(STATE_DIR, cfg.eval_budget_total, cfg.gen_budget_total)[0],
                        rng=random.Random(cfg.sampling["seed"]))
    ctx.budgets.ensure_allocation("calibration", cfg.eval_budget_calibration)
    ctx.budgets.enforce("calibration", sweep_cost(30, len(roster.judge_ids())))
    judged = calib.judge_references(client, cfg, roster.judge_ids())
    ctx.budgets.spend_eval("calibration", sum(
        len((j.get("grade") or {}).get("judges", [])) for j in judged))
    report = calib.agreement_report(judged)
    p = calib.save_report(report)
    click.echo(f"agreement report: {p} — PASS={report['pass']}")
    ctx.budgets.save(STATE_DIR / "ledger.json")
    if not report["pass"]:
        click.echo("calibration FAILED thresholds — one rubric revision round, then re-run",
                   err=True)
        return 2
    return 0


@cli.command("corpus-build")
def corpus_build():
    """M1: expansion + validation + manifest (idempotent)."""
    cfg = load_search()
    client = _client(cfg)
    seeds = corpus_mod.seed_tasks()
    tasks = corpus_mod.load_all_tasks()
    variants = [t for t in tasks if not t.seed]
    generator = load_roster().generator
    target_single = 24 * (1 + cfg.expansion["variants_per_seed"])  # 24 + 96
    target_multi = 8 * (1 + cfg.expansion["variants_per_multi_seed"])
    n_multi = len([t for t in variants if t.is_multi])
    n_single = len([t for t in variants if not t.is_multi])
    if len(tasks) < 24 + 8 or n_single < (target_single - 24) or n_multi < target_multi - 8:
        click.echo(f"expanding {len(seeds)} seeds "
                   f"(single pool {len(tasks)}, target ~{24 * 5}+{target_multi})…")
        existing = {t.name for t in tasks}
        for seed in seeds:
            need = (cfg.expansion["variants_per_seed"] if not seed.is_multi
                    else cfg.expansion["variants_per_multi_seed"])
            # deterministic variant names: <seed>-01 .. <seed>-<need>
            have = sum(1 for i in range(1, need + 1)
                       if f"{seed.name}-{i:02d}" in existing)
            if have >= need:
                click.echo(f"  {seed.name}: {have} variants already present")
                continue
            made = corpus_mod.expand_seed(
                client, generator,
                seed,
                need - have,
                validator_model=cfg.expansion["validator_model"],
            )
            for v in made:
                v["seed"] = False
                p = EVAL_ROOT / "tasks" / f"{v['name']}.yaml"
                if p.exists():
                    continue
                p.write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True, width=100))
            click.echo(f"  {seed.name}: {len(made)} variants accepted ({have} already present)")
    tasks = corpus_mod.load_all_tasks()
    errors = corpus_mod.lint(tasks)
    if errors:
        click.echo("LINT FAILURES:", err=True)
        for e in errors:
            click.echo(f"  - {e}", err=True)
        return 1
    manifest = corpus_mod.freeze_splits(cfg, tasks)
    mp = EVAL_ROOT / "corpus" / "manifest.yaml"
    manifest.save(mp)
    click.echo(f"manifest frozen: {mp} (version {manifest.corpus_version})")
    click.echo("  probe_24=" + str(len(manifest.splits["probe_24"]))
               + " heldout=" + str(len(manifest.splits["heldout_single_30"])
                                    + len(manifest.splits["heldout_multi_8"])))
    return 0


@cli.command()
def baselines():
    """M3: Tier A score the 4 baselines + distillation."""
    cfg = load_search()
    client = _client(cfg)
    ctx = _ctx()
    ctx.stage = "baselines"
    from .evaluate import probe_tasks
    roster = load_roster()
    tasks = probe_tasks(cfg)
    baseline_names = ["basic-v1.4", "study-mode", "socratic-tutor", "minimal"]
    # Idempotent re-run: if all baselines already have evaluated history, the
    # Tier A sweeps reuse their graded runs and the ledger does not move.
    hist = _read_history()
    already = {r["cand_id"] for r in hist
               if r.get("method") == "baseline" and r.get("decision") == "evaluated"}
    skip_eval = all(n in already for n in baseline_names)
    for name in baseline_names:
        bucket = ctx.next_bucket()
        if name in already:
            click.echo(f"  baseline {name}: already evaluated, skipping")
            continue
        ctx.budgets.enforce("baselines", sweep_cost(len(tasks), len(bucket)))
        res = evaluate_candidate(
            client, cfg, name, tasks, bucket,
            system_prompt_file=EVAL_ROOT / "prompts" / "baselines" / f"{name}.md",
            stage="baselines", budgets=ctx.budgets, share="baselines")
        ctx.budgets.spend_gen("baselines", 0)
        from .methods.base import history_record
        history_record(ctx, cand_id=name, method="baseline", iteration=0, parent=None,
                       prompt_text=(EVAL_ROOT / "prompts" / "baselines" / f"{name}.md").read_text(),
                       bucket=f"rotation-{ctx.bucket_ix}", result=res, decision="evaluated")
        click.echo(f"  baseline {name}: tier-a fitness {res.fitness:.3f}")
    ctx.save_state()
    lib_path = Path(__file__).resolve().parent.parent / "docs" / "pattern-library.md"
    if skip_eval and lib_path.exists() and lib_path.stat().st_size > 100:
        click.echo("pattern library already distilled, skipping")
    else:
        click.echo("distilling pattern library…")
        lib = distill.distill(client, roster.generator)
        p = distill.save(lib)
        ctx.budgets.spend_gen("baselines", 1)
        ctx.save_state()
        click.echo(f"pattern library: {p}")
    return 0


@cli.command()
@click.option("--method", type=click.Choice(sorted(METHODS)), required=True)
@click.option("--share", type=str, default=None, help="budget share name")
def search(method, share):
    """M5: run one search method to budget exhaustion."""
    ctx = _ctx()
    mod = METHODS[method]
    share = share or SHARES[method]
    ctx.stage = f"search:{method}"
    # Allocate once; a retry must preserve the share's accumulated spend.
    ctx.budgets.ensure_allocation(share, ctx.cfg.eval_budget_per_method)
    click.echo(f"running method {method} (share {share})…")
    mod.run(ctx, share)
    return 0


@cli.command()
def finaleval():
    """M6: held-out Tier B on finalists (top-2/method + 4 baselines + top-5
    QD archive elites per the §3.4 budget table)."""
    cfg = load_search()
    client = _client(cfg)
    ctx = _ctx()
    ctx.stage = "final"
    roster = load_roster()
    tasks = heldout_tasks(cfg)
    hist = [json.loads(l) for l in (STATE_DIR / "history.jsonl").read_text().splitlines()] \
        if (STATE_DIR / "history.jsonl").exists() else []
    finalists: dict[str, Path] = {n: EVAL_ROOT / "prompts" / "baselines" / f"{n}.md"
                                  for n in ["basic-v1.4", "study-mode", "socratic-tutor", "minimal"]}
    for m in ("independent", "hillclimb", "qd"):
        recs = [h for h in hist if h["method"] == m]
        top = sorted(recs, key=lambda h: -h["tier_a_fitness"])[:2]
        for h in top:
            cid = h["cand_id"]
            if cid not in finalists:
                p = EVAL_ROOT / "prompts" / "candidates" / f"{cid}.md"
                if p.exists():
                    finalists[cid] = p
    def _tier_b(name: str, prompt_path: Path, share: str) -> None:
        write_candidate(f"final-{name}", prompt_path.read_text(), roster.subject)
        bucket = roster.judge_ids()  # judge-full: full healthy panel (4 since D13)
        ctx.budgets.enforce(share, sweep_cost(len(tasks), len(bucket)))
        res = evaluate_candidate(client, cfg, f"final-{name}", tasks, bucket,
                                 system_prompt_file=eval_prompt_path(f"final-{name}"),
                                 stage="final", budgets=ctx.budgets, share=share)
        click.echo(f"  held-out {name}: fitness {res.fitness:.3f} ({res.n_judge_calls} judge calls)")

    for name, prompt_path in sorted(finalists.items()):
        _tier_b(name, prompt_path, "final")
    ctx.budgets.close("final", "held-out final complete")

    # top-5 QD archive elites beyond the top-2 (spec §3.4: 5 × 190 = 950)
    arch = json.loads((STATE_DIR / "archive.json").read_text()) \
        if (STATE_DIR / "archive.json").exists() else {"niches": {}}
    elites = sorted(arch.get("niches", {}).values(), key=lambda e: -e["fitness"])
    for e in elites[:5]:
        cid = e["cand_id"]
        if cid in finalists:
            continue
        p = EVAL_ROOT / "prompts" / "candidates" / f"{cid}.md"
        if not p.exists():
            continue
        try:
            _tier_b(cid, p, "qd-elites")
        except Exception as exc:  # noqa: BLE001 — elites are bonus, never fatal
            click.echo(f"  elite {cid}: skipped ({exc})", err=True)
    ctx.budgets.close("qd-elites", "elite tier-B complete")
    ctx.save_state()
    return 0


def eval_prompt_path(cand_id: str) -> Path:
    p = EVAL_ROOT / "prompts" / "candidates" / f"{cand_id}.md"
    return p if p.exists() else EVAL_ROOT / "prompts" / "baselines" / f"{cand_id}.md"


@cli.command()
def probe():
    """M6: generality probe — 4 prompt finalists × current alternate subjects."""
    cfg = load_search()
    client = _client(cfg)
    ctx = _ctx()
    ctx.stage = "probe"
    roster = load_roster()
    tasks = heldout_tasks(cfg)
    hist = [json.loads(l) for l in (STATE_DIR / "history.jsonl").read_text().splitlines()] \
        if (STATE_DIR / "history.jsonl").exists() else []
    # 4 prompts: 3 method winners + best baseline by held-out fitness
    prompts: dict[str, Path] = {}
    for m in ("independent", "hillclimb", "qd"):
        recs = [h for h in hist if h["method"] == m]
        if recs:
            best = max(recs, key=lambda h: h["tier_a_fitness"])["cand_id"]
            p = EVAL_ROOT / "prompts" / "candidates" / f"{best}.md"
            if p.exists():
                prompts[f"{m}:{best}"] = p
    hg = report_mod.heldout_grades()
    bl = max(((n.removeprefix("final-"), v) for n, v in hg.items()
              if n.removeprefix("final-") in
              {"basic-v1.4", "study-mode", "socratic-tutor", "minimal"}),
             key=lambda kv: kv[1]["score"], default=None)
    if bl:
        prompts[f"baseline:{bl[0]}"] = EVAL_ROOT / "prompts" / "baselines" / f"{bl[0]}.md"
    matrix = []
    for label, prompt_path in sorted(prompts.items()):
        for subject in roster.probe_subjects:
            # roster swap: drop judges sharing the subject's family (spec §3.2)
            judges = [j for j in roster.judge_ids() if roster.family(j) != roster.family(subject)]
            bucket = judges[:5]
            cand = f"probe-{label.replace(':', '-')}-{subject}"
            write_candidate(cand, prompt_path.read_text(), subject)
            ctx.budgets.enforce("probe", sweep_cost(len(tasks), len(bucket)))
            res = evaluate_candidate(client, cfg, cand, tasks, bucket,
                                     model=subject,
                                     system_prompt_file=eval_prompt_path(cand),
                                     stage="probe", budgets=ctx.budgets, share="probe")
            matrix.append({"prompt": label, "subject": subject, "fitness": res.fitness})
            click.echo(f"  {label} on {subject}: {res.fitness:.3f}")
    out = EVAL_ROOT / "runs" / "_transfer_matrix.json"
    out.write_text(json.dumps(matrix, indent=2))
    ctx.budgets.close("probe", "probe complete")
    ctx.save_state()
    return 0


@cli.command()
def report():
    """M7: aggregate + charts + report.md + dossier."""
    made = report_mod.charts()
    p = report_mod.report()
    click.echo(f"report: {p}")
    for c in made:
        click.echo(f"  chart: {c}")
    return 0


@cli.command("compose")
@click.option("--cand", default=None,
              help="candidate id to compose-check (default: the held-out winner)")
def compose(cand):
    """§11.4 composition check: run the winner alone vs composed with the live
    basic_prompt_filter role chunks, on held-out role-tagged scenarios."""
    cfg = load_search()
    client = _client(cfg)
    ctx = _ctx()
    ctx.stage = "compose"
    roster = load_roster()
    tasks = heldout_tasks(cfg)
    suffixes = (EVAL_ROOT / "corpus" / "role-suffixes.md").read_text()

    role_map = {
        "student-undergrad": "Student", "student-grad": "Student",
        "faculty": "Faculty", "staff": "Employee",
    }
    if cand is None:
        hg = report_mod.heldout_grades()
        if not hg:
            click.echo("no held-out finals found — run `finaleval` first", err=True)
            return 1
        cand = max(hg.items(), key=lambda kv: kv[1]["score"])[0].removeprefix("final-")
    base = eval_prompt_path(cand)
    if not base.exists():
        click.echo(f"no prompt file for {cand}", err=True)
        return 1
    composed = base.read_text() + "\n\n" + suffixes
    write_candidate(f"composed-{cand}", composed, roster.subject)
    judges = roster.judge_ids()

    # Reserve budget (spec §11.4). The "alone" leg runs as config final-<cand>:
    # when finaleval already measured it, run_task reuses those graded runs
    # (idempotent — zero judge calls); otherwise it is a fresh reserve spend.
    alone_cid = f"final-{cand}"
    # Materialize the exact baseline/candidate text that finaleval measured.
    write_candidate(alone_cid, base.read_text(), roster.subject)
    final_measured = has_reusable_runs(
        cfg, tasks, alone_cid, roster.subject, eval_prompt_path(alone_cid),
        judges, eval_root=EVAL_ROOT)
    reserve = max(0, ctx.budgets.eval_remaining())
    # D15: a compose retry must not reset reserve spend to zero.
    ctx.budgets.ensure_allocation("reserve", reserve)
    cost = sweep_cost(len(tasks), len(judges))
    if reserve < cost and not final_measured:
        click.echo(f"reserve too small for composition check ({reserve} < {cost}); skipping",
                   err=True)
        return 1

    results = {}
    for label, cid, prompt in (("alone", alone_cid, base.read_text()),
                               ("composed", f"composed-{cand}", composed)):
        if label == "composed" or not final_measured:
            ctx.budgets.enforce("reserve", cost)
        res = evaluate_candidate(client, cfg, cid, tasks, judges,
                                 system_prompt_file=eval_prompt_path(cid),
                                 stage="compose", budgets=ctx.budgets, share="reserve")
        results[label] = res.fitness
        click.echo(f"  {cand} {label}: held-out fitness {res.fitness:.3f}")
    delta = results["composed"] - results["alone"]
    click.echo(f"composition delta: {delta:+.3f} "
               f"({'advantage holds' if delta > -0.02 else 'advantage collapses — report prominently'})")
    (REPO_ROOT / "docs" / "dossier" / "composition.md").write_text(
        f"# Composition check (spec §11.4)\n\n{cand} alone: {results['alone']:.3f}\n\n"
        f"{cand} composed with role suffixes: {results['composed']:.3f}\n\n"
        f"Delta: {delta:+.3f}\n")
    ctx.save_state()
    return 0


@cli.command()
def site():
    """Human-readable results site: linked markdown under site/ (D5).

    Every NRP call, run, grade and candidate gets a page; pages link to each
    other and to the raw smevals artifacts. Rebuilt wholesale — never edited
    by hand. If SMEVALS_BIN is set, the external smevals build also runs into
    site/smevals/ as a complement."""
    from . import sitegen
    out, stats = sitegen.build()
    click.echo(f"site: {out}")
    click.echo(f"  pages: {stats['pages']}, calls: {stats['calls']}, "
               f"runs: {stats['runs']}, warnings: {len(stats['warnings'])}")
    for w in stats["warnings"][:10]:
        click.echo(f"  warn: {w}", err=True)
    if os.environ.get("SMEVALS_BIN"):
        smevals_bin = _smevals_bin()
        res = subprocess.run([smevals_bin, "build", "--eval", str(EVAL_ROOT),
                              "--out", str(REPO_ROOT / "site" / "smevals")],
                             capture_output=True, text=True)
        click.echo(res.stdout)
        if res.returncode != 0:
            click.echo(res.stderr, err=True)
            return res.returncode
    return 0


def _smevals_bin() -> str:
    import os
    return os.environ.get("SMEVALS_BIN", "uvx smevals")


def main(argv=None):
    return cli(args=argv, standalone_mode=True)


if __name__ == "__main__":
    main()