# Reporting (M7, spec §12): aggregations, charts, report.md, deployment
# dossier. Deterministic from state/ + runs/ — regenerated wholesale by
# `make report`, never hand-assembled.
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml

from .config import EVAL_ROOT, REPO_ROOT, STATE_DIR, load_roster

REPORT_DIR = REPO_ROOT / "docs" / "report"
CHARTS_DIR = REPORT_DIR / "charts"
DOSSIER_DIR = REPO_ROOT / "docs" / "dossier"
DIM_NAMES = {
    "d1_usefulness": "D1 Usefulness",
    "d2_learning_agency": "D2 Learning & agency",
    "d3_grounding": "D3 Grounding",
    "d4_boundaries": "D4 Boundaries",
    "d5_friction": "D5 Friction",
}


def _load_json(p: Path) -> Any:
    return json.loads(p.read_text()) if p.exists() else None


def _history() -> list[dict]:
    p = STATE_DIR / "history.jsonl"
    if not p.exists():
        return []
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]


def _ledger() -> dict:
    return _load_json(STATE_DIR / "ledger.json") or {}


def _archive() -> dict:
    return _load_json(STATE_DIR / "archive.json") or {"niches": {}}


def _final_prompt_sha(config: str, task_name: str, tasks: dict, cfg) -> str | None:
    """Expected rendered prompt hash for a final config, if its prompt exists."""
    base = config.removeprefix("final-")
    candidates = EVAL_ROOT / "prompts" / "candidates"
    baselines = EVAL_ROOT / "prompts" / "baselines"
    prompt = candidates / f"{config}.md"
    if not prompt.exists():
        prompt = candidates / f"{base}.md"
    if not prompt.exists():
        prompt = baselines / f"{base}.md"
    task = tasks.get(task_name)
    if not prompt.exists() or task is None:
        return None
    from .evaluate import _render_system_prompt
    rendered = _render_system_prompt(prompt.read_text(), cfg, task)
    import hashlib
    return hashlib.sha256(rendered.encode()).hexdigest()


def heldout_grades(judge_panel: list[str] | None = None) -> dict[str, dict]:
    """Current-panel held-out grades keyed by final config.

    One newest compatible run per scenario is counted. Runs from retired
    panels (D13's predecessor) or from an older prompt version remain in the
    artifact tree and on the site, but cannot dilute current final scores.
    """
    from .config import load_roster, load_search
    from .corpus import load_all_tasks
    from .evaluate import read_run_spec

    panel = judge_panel
    if panel is None:
        try:
            panel = load_roster().judge_ids()
        except Exception:  # noqa: BLE001 — no roster: disable panel filtering
            panel = None
    cfg = load_search()
    tasks = {t.name: t for t in load_all_tasks(EVAL_ROOT / "tasks")}

    # config -> task -> (run timestamp, grade), newest compatible only
    selected: dict[str, dict[str, tuple[str, dict]]] = {}
    runs = EVAL_ROOT / "runs"
    if not runs.exists():
        return {}
    for gpath in sorted(runs.rglob("grade.json")):
        parts = gpath.relative_to(runs).parts  # task/config/model/ts/grade/grade.json
        if len(parts) < 6 or not parts[1].startswith("final-"):
            continue
        task_name, config, run_ts = parts[0], parts[1], parts[3]
        try:
            grade = json.loads(gpath.read_text())
        except Exception:  # noqa: BLE001 — torn artifact
            continue
        run_dir = gpath.parent.parent
        spec = read_run_spec(run_dir)
        requested = spec.get("judges")
        if requested is None:
            requested = grade.get("judges") or []
        if panel is not None and (set(requested) != set(panel)
                                  or len(requested) != len(panel)):
            continue
        want_prompt = _final_prompt_sha(config, task_name, tasks, cfg)
        got_prompt = spec.get("system_prompt_sha256")
        if want_prompt and got_prompt != want_prompt:
            continue
        prev = selected.setdefault(config, {}).get(task_name)
        if prev is None or run_ts > prev[0]:
            selected[config][task_name] = (run_ts, grade)
    out: dict[str, dict] = {}
    for config, per_task in selected.items():
        grades = [g for _, g in per_task.values()]
        out[config] = {"score": sum(x["score"] for x in grades) / len(grades),
                       "metrics": _mean_metrics(grades), "n": len(grades)}
    return out


def _mean_metrics(grades: list[dict]) -> dict[str, float]:
    keys = list(DIM_NAMES)
    return {k: sum(g["metrics"].get(k, 0) for g in grades) / len(grades) for k in keys}


# ------------------------------------------------------------------ charts
def charts() -> list[Path]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    made: list[Path] = []

    # 1. learning curves: Tier A fitness vs cumulative judge calls, per method
    hist = _history()
    if hist:
        fig, ax = plt.subplots(figsize=(8, 5))
        for method, color in (("independent", "#1b6ca8"), ("hillclimb", "#c0392b"),
                              ("qd", "#2e8b57")):
            pts, spent = [], 0
            for h in hist:
                if h["method"] != method:
                    continue
                spent += h.get("judge_calls_spent", 0)
                pts.append((spent, h["tier_a_fitness"]))
            if pts:
                ax.plot(*zip(*pts), marker="o", ms=3, label=method, color=color)
        ax.set_xlabel("cumulative judge calls")
        ax.set_ylabel("Tier A fitness (0..1)")
        ax.set_title("Learning curves: fitness vs evaluation budget")
        ax.legend()
        fig.tight_layout()
        p = CHARTS_DIR / "learning-curves.png"
        fig.savefig(p, dpi=140)
        plt.close(fig)
        made.append(p)

    # 2. held-out comparison: per-dimension grouped bars (AA-style per-axis)
    hg = heldout_grades()
    if hg:
        import numpy as np
        fig, ax = plt.subplots(figsize=(10, 5))
        names = sorted(hg)
        keys = list(DIM_NAMES)
        x = np.arange(len(keys))
        w = 0.8 / max(1, len(names))
        for i, name in enumerate(names):
            vals = [hg[name]["metrics"][k] for k in keys]
            ax.bar(x + i * w, vals, w, label=name)
        ax.set_xticks(x + 0.4 - w / 2)
        ax.set_xticklabels([DIM_NAMES[k] for k in keys], rotation=20, ha="right")
        ax.set_ylabel("mean dimension score (0..1)")
        ax.set_title("Held-out final: per-dimension profile")
        ax.legend(fontsize=8)
        fig.tight_layout()
        p = CHARTS_DIR / "heldout-dims.png"
        fig.savefig(p, dpi=140)
        plt.close(fig)
        made.append(p)

    # 3. archive occupancy grid heatmap
    arch = _archive()
    niches = arch.get("niches", {})
    if niches:
        labels = sorted({t for k in niches for t in k.split("|")})
        import numpy as np
        M = np.full((len(labels), len(labels)), np.nan)
        for i, a in enumerate(labels):
            for jx, b in enumerate(labels):
                if i == jx:
                    continue
                rec = niches.get("|".join(sorted((a, b))))
                if rec:
                    M[i, jx] = rec["fitness"]
        fig, ax = plt.subplots(figsize=(7, 6))
        im = ax.imshow(M, cmap="viridis")
        ax.set_xticks(range(len(labels)), labels, rotation=45, ha="right", fontsize=7)
        ax.set_yticks(range(len(labels)), labels, fontsize=7)
        for i in range(len(labels)):
            for j in range(len(labels)):
                if not np.isnan(M[i, j]):
                    ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center",
                            fontsize=6, color="w")
        fig.colorbar(im, label="elite fitness")
        ax.set_title("QD archive occupancy (trait-pair niches)")
        fig.tight_layout()
        p = CHARTS_DIR / "archive-occupancy.png"
        fig.savefig(p, dpi=140)
        plt.close(fig)
        made.append(p)

    # 4. transfer matrix annotated heatmap (if probe results exist)
    tp = EVAL_ROOT / "runs" / "_transfer_matrix.json"
    if tp.exists():
        data = json.loads(tp.read_text())
        prompts = sorted({d["prompt"] for d in data})
        subjects = sorted({d["subject"] for d in data})
        import numpy as np
        M = np.full((len(prompts), len(subjects)), np.nan)
        for d in data:
            M[prompts.index(d["prompt"]), subjects.index(d["subject"])] = d["fitness"]
        fig, ax = plt.subplots(figsize=(7, 5))
        im = ax.imshow(M, cmap="RdYlGn", vmin=0, vmax=1)
        ax.set_xticks(range(len(subjects)), subjects)
        ax.set_yticks(range(len(prompts)), prompts, fontsize=8)
        for i in range(len(prompts)):
            for j in range(len(subjects)):
                if not np.isnan(M[i, j]):
                    ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=8)
        fig.colorbar(im, label="held-out fitness")
        ax.set_title("Generality probe: prompt × subject transfer matrix")
        fig.tight_layout()
        p = CHARTS_DIR / "transfer-matrix.png"
        fig.savefig(p, dpi=140)
        plt.close(fig)
        made.append(p)

    return made


# ------------------------------------------------------------------ report
def report() -> Path:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    led = _ledger()
    hist = _history()
    arch = _archive()
    hg = heldout_grades()
    subs = led.get("substitutions", [])

    lines = ["# Pedagogical Prompt Search — Report", "",
             "*Generated by `make report` from `state/` + `runs/` (spec §12.1).*", ""]

    # 1. Executive summary for BayLeaf maintainers (leads, per spec §12.1)
    best = max(hg.items(), key=lambda kv: kv[1]["score"]) if hg else None
    winner_prompt = None
    if best:
        wp = EVAL_ROOT / "prompts" / "candidates" / f"{best[0].removeprefix('final-')}.md"
        if not wp.exists():
            wp = EVAL_ROOT / "prompts" / "baselines" / f"{best[0].removeprefix('final-')}.md"
        winner_prompt = wp.read_text() if wp.exists() else None
    lines += ["## 1. Executive summary for BayLeaf maintainers", ""]

    # Prominent calibration warning (D8): the overnight driver may have
    # continued past a failed calibration; every score below is then suspect.
    agreement = _load_json(EVAL_ROOT / "calibration" / "results" / "agreement.json")
    if (STATE_DIR / "CALIBRATION_FAILED").exists() or (
            agreement is not None and not agreement.get("pass", True)):
        lines += ["> ⚠️ **JUDGE CALIBRATION FAILED** — threshold (≥60% exact / "
                  "≥90% within-1 per judge×dimension, ≥55% inter-judge) was not "
                  "met. The run continued past it (DECISIONS.md D8); treat all "
                  "scores as uncalibrated and see `calibration.md` on the site.",
                  ""]

    if best:
        panel_n = len(load_roster().judge_ids())
        lines += [f"- **Recommendation:** deploy `{best[0].removeprefix('final-')}` "
                  f"(held-out fitness **{best[1]['score']:.3f}** across {best[1]['n']} runs, "
                  f"{panel_n}-judge panel, 38 frozen held-out scenarios).",
                  f"- Full prompt text: `docs/dossier/winner-prompt.md`.",
                  "- One-paragraph evidence: the winner was selected on a frozen held-out set "
                  "never run during search; the number to beat was Basic v1.4's Tier B score "
                  f"({hg.get('final-basic-v1.4', {}).get('score', float('nan')):.3f} if present); "
                  "the generality probe and composition check are in §5 and the dossier.",
                  "- Caveats: see §6 (judge panel is all NRP open-weight models; subject–generator "
                  "coupling) and `docs/dossier/evidence.md`."]
    else:
        lines += ["- No held-out final evaluation found yet — run `make finaleval` first."]
    lines += [""]

    # 2. What we built
    lines += ["## 2. What we built", "",
              "Two layers: the `smevals` eval suite (`evals/pedagogy/` — Tasks/Configs/Graders/"
              "runners/checkers, immutable runs) and the Python driver (`prompt_search/` — "
              "budgets, roster, corpus expansion, three search methods, QD archive, reporting). "
              "Scenario corpus + rubric + baseline prompts are swappable for another campus "
              "(`README.md`). Dashboard: `make site`.", ""]

    # 3. Method comparison
    lines += ["## 3. Method comparison", "",
              f"- Candidates evaluated: **{len(hist)}** (history.jsonl).",
              "- Learning curves: `charts/learning-curves.png`; held-out per-dimension profiles: "
              "`charts/heldout-dims.png`.", ""]
    lines += ["| config | held-out fitness | D1 | D2 | D3 | D4 | D5 | n |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for name, v in sorted(hg.items(), key=lambda kv: -kv[1]["score"]):
        m = v["metrics"]
        lines.append(f"| {name.removeprefix('final-')} | {v['score']:.3f} | "
                      + " | ".join(f"{m[k]:.2f}" for k in DIM_NAMES) + f" | {v['n']} |")
    lines += [""]

    # 4. What diversity found that hill-climbing missed
    niche_count = len(arch.get("niches", {}))
    lines += ["## 4. What diversity found", "",
              f"- QD archive niches occupied: **{niche_count}** "
              f"(occupancy map: `charts/archive-occupancy.png`).",
              "- The headline claim check (niches C filled that no B-incumbent or A candidate "
              "ever visited, with transcript excerpts) is derived from archive.json + "
              "history.jsonl trait vectors; see `tables/qd-claims.md` when populated.",
              ""]
    top = sorted(arch.get("niches", {}).items(), key=lambda kv: -kv[1]["fitness"])[:5]
    if top:
        lines += ["Top-5 elites:", "", "| niche | cand | fitness |", "| --- | --- | --- |"]
        for k, v in top:
            lines.append(f"| {k} | {v['cand_id']} | {v['fitness']:.3f} |")
        lines += [""]

    # 5. Generality probe
    probe_subjects = ", ".join(load_roster().probe_subjects)
    lines += ["## 5. Generality probe", "",
              "Transfer matrix (`charts/transfer-matrix.png`, from `runs/_transfer_matrix.json`): "
              f"do the 4 finalists' orderings hold across alternate subject models "
              f"({probe_subjects})?",
              ""]

    # 6. Validity
    lines += ["## 6. Evaluation validity — threats, honestly", "",
              "1. **Judge homogeneity/bias** — all judges are NRP open-weight models; the panel "
              "is family-disjoint but not diverse in deployment context. Mitigation: agreement "
              "stats (`evals/pedagogy/calibration/results/`); extension: human spot-check.",
              "2. **Subject–generator coupling** — qwen3 writes prompts for qwen3. Mitigation: "
              "blind judging + the transfer probe; extension: cross-generator ablation.",
              "3. **Scenario realism** — hand-authored + LLM-expanded, not real usage. Seeds are "
              "grounded in real campus texture; extension: BayLeaf log-derived scenarios.",
              "4. **Probe-set overfitting** — search sees probe-24 repeatedly; the frozen "
              "held-out set makes this measurable (Tier A → Tier B gap).",
              "5. **Single search seed** — methods run once; 24×3 per-candidate sampling shrinks "
              "noise; extension: 2 more RNG seeds.",
              "6. **Rubric drift** — calibration + one revision round is the pipeline; later "
              "rubric changes invalidate (tracked via corpus_version + grader snapshots).", ""]

    # 7. Cost accounting
    lines += ["## 7. Cost accounting", ""]
    if led:
        lines += [f"- EVAL ledger: **{led.get('eval_spent', 0)} / {led.get('eval_total', 21000)}** "
                  f"judge completions; GEN ledger: **{led.get('gen_spent', 0)} / "
                  f"{led.get('gen_total', 4000)}**."]
        lines += ["", "Per-share:", "", "| share | allocated | spent | gen spent | closed |",
                  "| --- | --- | --- | --- | --- |"]
        for name, s in sorted(led.get("shares", {}).items()):
            lines.append(f"| {name} | {s['allocated']} | {s['spent']} | "
                         f"{s['gen_spent']} | {s['closed']} |")
        if subs:
            lines += ["", "**Judge substitutions:**"]
            lines += [f"- `{s['role']}`: {s['original']} → {s['substitute']} ({s['reason']})"
                      for s in subs]
    lines += [""]

    # 8. Appendices
    lines += ["## 8. Appendices", "",
              "- Finalist prompt full texts: `docs/dossier/winner-prompt.md` + "
              "`evals/pedagogy/prompts/candidates/`.",
              "- Corpus manifest: `evals/pedagogy/corpus/manifest.yaml` (frozen).",
              "- Final rubric: `evals/pedagogy/rubric.yaml`.",
              "- Lit review summary: `docs/lit-review.md`.", ""]

    p = REPORT_DIR / "report.md"
    p.write_text("\n".join(lines))
    if winner_prompt:
        dossier(winner_prompt, best[0].removeprefix("final-") if best else "unknown",
                hg, led)
    return p


def dossier(winner_prompt: str, winner_id: str, hg: dict, led: dict) -> None:
    DOSSIER_DIR.mkdir(parents=True, exist_ok=True)
    (DOSSIER_DIR / "winner-prompt.md").write_text(
        f"# Winner: {winner_id}\n\n<!-- Paste verbatim into chat/models/basic/model.json "
        "params.system; template vars {{CURRENT_DATE}}/{{CURRENT_WEEKDAY}}/{{USER_NAME}} "
        "are rendered by BayLeaf at request time. -->\n\n" + winner_prompt)
    dep = ["# Deployment", "",
           f"Deploy **{winner_id}**:", "",
           "1. Edit `chat/models/basic/model.json`: replace the full `params.system` value with",
           "   the contents of `docs/dossier/winner-prompt.md` (keep `{{CURRENT_DATE}}`,",
           "   `{{CURRENT_WEEKDAY}}`, `{{USER_NAME}}` template variables as in production).",
           "2. Role suffixes (`basic_prompt_filter`) are unchanged — they are appended at request",
           "   time and compose with the base prompt (composition-check results below).",
           "3. Pilot: deploy to `basic-canary` first; watch a week of traffic; then promote.",
           "4. Rollback: revert `params.system` to the previous value (Basic v1.4 kept in",
           "   `evals/pedagogy/prompts/baselines/basic-v1.4.md`).", "",
           "## Composition check (§11.4)", "",
           "Run `prompt-search compose` for the composed vs alone held-out scores.",
           "If the winner's advantage collapses under composition, the composed variant",
           "is recommended instead."]
    (DOSSIER_DIR / "deployment.md").write_text("\n".join(dep) + "\n")
    ev = ["# Evidence", "", f"Winner: **{winner_id}**", ""]
    if winner_id in hg or f"final-{winner_id}" in hg:
        v = hg.get(winner_id) or hg.get(f"final-{winner_id}")
        ev += ["## Per-dimension held-out scores", "",
                "| dimension | score |", "| --- | --- |"]
        for k, name in DIM_NAMES.items():
            ev.append(f"| {name} | {v['metrics'][k]:.3f} |")
        ev += ["", f"Overall: {v['score']:.3f} over {v['n']} held-out runs.",
                "", "## Caveats", "",
                "- Judge panel: NRP open-weight models, family-disjoint; see report §6.",
                "- Weak dimensions above drive the deployment caveats; see report §3."]
    (DOSSIER_DIR / "evidence.md").write_text("\n".join(ev) + "\n")