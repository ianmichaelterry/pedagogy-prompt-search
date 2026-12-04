# Results site generator (DECISIONS.md D5): renders state/ + runs/ into a
# tree of linked markdown pages under site/ so that every NRP call, every
# run, every grade and every candidate is individually surfaceable.
#
# Layers, joined by call_id (see nrp.py):
#   state/calls.jsonl          one metadata line per attempt (global)
#   <run_dir>/call_log.jsonl   full request/response for subject+usersim calls
#   <run_dir>/grade/judge_calls_full.jsonl   full judge responses
#   state/call_details/<id>.json  full request/response for driver-side calls
#
# The site is a pure function of those artifacts: rebuilt wholesale by
# `make site`, never edited by hand. Open site/index.md in any markdown
# previewer; relative links also resolve on GitHub if site/ is committed.
from __future__ import annotations

import json
import os
import re
import shutil
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from . import report as report_mod
from .config import EVAL_ROOT, REPO_ROOT, STATE_DIR, load_roster

SITE_DEFAULT = REPO_ROOT / "site"
FENCE = "````"
DIM_NAMES = {
    "d1_usefulness": "D1 Usefulness",
    "d2_learning_agency": "D2 Learning & agency",
    "d3_grounding": "D3 Grounding",
    "d4_boundaries": "D4 Boundaries",
    "d5_friction": "D5 Friction",
}
ROLE_ORDER = ["judge", "subject", "usersim", "gen", "validator"]


# --------------------------------------------------------------- utilities
def _slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", str(s)).strip("-") or "x"


def _iso(ts: float | None) -> str:
    if not ts:
        return "—"
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")


def _dur(seconds: float | None) -> str:
    if seconds is None:
        return "—"
    return f"{seconds:.1f}s"


def _tok(n: int | None) -> str:
    return "—" if not n else f"{n:,}"


def _load_json(p: Path) -> Any:
    try:
        return json.loads(p.read_text()) if p.exists() else None
    except Exception:  # noqa: BLE001 — one bad artifact must not kill the site
        return None


def _load_yaml(p: Path) -> Any:
    try:
        return yaml.safe_load(p.read_text()) if p.exists() else None
    except Exception:  # noqa: BLE001 — torn/!include yaml must not kill the site
        return None


def _load_jsonl(p: Path) -> list[dict]:
    out: list[dict] = []
    if not p.exists():
        return out
    try:
        for line in p.read_text().splitlines():
            if line.strip():
                out.append(json.loads(line))
    except Exception:  # noqa: BLE001
        pass
    return out


class _Site:
    """Page writer; links are plain relative markdown (verified at the end)."""

    def __init__(self, root: Path):
        self.root = root
        self.pages = 0
        self.warnings: list[str] = []

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text if text.endswith("\n") else text + "\n")
        self.pages += 1
        return p

    def link(self, page: Path, target: Path, label: str) -> str:
        """Markdown link from `page` to any repo path (site or raw artifact)."""
        rel = os.path.relpath(target.resolve(), page.parent.resolve())
        return f"[{label}]({rel})"


def _fence_block(title: str, content: str, open_: bool = False) -> str:
    content = str(content) if content is not None else "(missing)"
    tag = " open" if open_ else ""
    return (f"<details{tag}>\n<summary>{title}</summary>\n\n"
            f"{FENCE}text\n{content}\n{FENCE}\n\n</details>\n")


def _render_messages(messages: list[dict]) -> str:
    out = []
    for m in messages or []:
        role = str(m.get("role", "?"))
        content = str(m.get("content", ""))
        out.append(_fence_block(f"message · {role}", content))
    return "\n".join(out) if out else "(no messages recorded)"


# ------------------------------------------------------------- data loading
def _load_tasks() -> tuple[dict[str, Any], dict[str, Path]]:
    """(tasks by name, yaml path by name) — file names ≠ task names."""
    tasks: dict[str, Any] = {}
    paths: dict[str, Path] = {}
    try:
        from .corpus import load_all_tasks
        for t in load_all_tasks(EVAL_ROOT / "tasks"):
            tasks[t.name] = t
    except Exception:  # noqa: BLE001
        pass
    tdir = EVAL_ROOT / "tasks"
    if tdir.exists():
        for p in sorted(tdir.glob("*.yaml")):
            try:
                name = (yaml.safe_load(p.read_text()) or {}).get("name")
                if name:
                    paths[name] = p
            except Exception:  # noqa: BLE001
                continue
    return tasks, paths


def _scan_runs() -> dict[str, dict[str, dict[str, list[Path]]]]:
    """runs/<task>/<config>/<model>/<ts> → nested index of run dirs."""
    idx: dict[str, dict[str, dict[str, list[Path]]]] = {}
    runs = EVAL_ROOT / "runs"
    if not runs.exists():
        return idx
    for task_dir in sorted(p for p in runs.iterdir() if p.is_dir()):
        for cfg_dir in sorted(p for p in task_dir.iterdir() if p.is_dir()):
            for model_dir in sorted(p for p in cfg_dir.iterdir() if p.is_dir()):
                for ts_dir in sorted(p for p in model_dir.iterdir() if p.is_dir()):
                    if not (ts_dir / "output.txt").exists():
                        continue
                    idx.setdefault(task_dir.name, {}).setdefault(
                        cfg_dir.name, {}).setdefault(
                        model_dir.name, []).append(ts_dir)
    return idx


class _CallIndex:
    """Pass 1 over state/calls.jsonl: one entry per call_id (attempts merged)."""

    def __init__(self) -> None:
        self.by_id: dict[str, dict] = {}
        self.order: list[str] = []
        self.by_role: dict[str, list[str]] = defaultdict(list)
        self.by_run: dict[str, list[str]] = defaultdict(list)
        self.by_config: dict[str, list[str]] = defaultdict(list)
        self.failures: dict[str, list[dict]] = defaultdict(list)
        self.n_lines = 0
        self._run_indexed: set[tuple[str, str]] = set()
        self._config_indexed: set[tuple[str, str]] = set()

    def _index_context(self, cid: str, rec: dict) -> None:
        """Index every context a logical call touched (success or failure)."""
        ctx = rec.get("context") or {}
        rd = ctx.get("run_dir")
        if rd:
            key = str(Path(rd).resolve())
            if (key, cid) not in self._run_indexed:
                self.by_run[key].append(cid)
                self._run_indexed.add((key, cid))
        cfg = ctx.get("config")
        if cfg and (cfg, cid) not in self._config_indexed:
            self.by_config[cfg].append(cid)
            self._config_indexed.add((cfg, cid))

    def scan(self) -> None:
        path = STATE_DIR / "calls.jsonl"
        seq = 0
        for rec in _load_jsonl(path):
            self.n_lines += 1
            cid = rec.get("call_id") or f"anon-{self.n_lines}"
            rec["_seq"] = seq = seq + 1
            self._index_context(cid, rec)
            if rec.get("ok") is False:
                self.failures[cid].append(rec)
                if cid not in self.by_id:
                    # Keep failed calls visible too (no response). If a later
                    # retry succeeds, the success replaces this canonical row.
                    self.by_id[cid] = rec
                    self.order.append(cid)
                    self.by_role[rec.get("role_tag", "?")].append(cid)
                continue
            if cid not in self.by_id:
                self.by_id[cid] = rec
                self.order.append(cid)
                self.by_role[rec.get("role_tag", "?")].append(cid)
            else:
                # A retry succeeded: report the logical call as OK while
                # keeping its original sequence/URL stable across rebuilds.
                # Failed attempts remain under calls.failures.
                rec["_seq"] = self.by_id[cid]["_seq"]
                self.by_id[cid] = rec


class _FullRecords:
    """Lazy LRU cache of full-fidelity call records by run dir (bounded:
    call pages are generated in chronological order, so a run's records are
    touched together; a small cache keeps memory flat on 30k+ call sites)."""

    def __init__(self, cap: int = 128) -> None:
        self._cache: dict[str, dict[str, dict]] = {}
        self._cap = cap

    def _run_map(self, run_dir: Path) -> dict[str, dict]:
        key = str(run_dir)
        if key in self._cache:
            return self._cache[key]
        m: dict[str, dict] = {}
        for rec in _load_jsonl(run_dir / "call_log.jsonl"):
            if rec.get("call_id"):
                m[rec["call_id"]] = rec
        gd = run_dir / "grade"
        for rec in _load_jsonl(gd / "judge_calls_full.jsonl"):
            if rec.get("call_id"):
                m[rec["call_id"]] = rec
        self._cache[key] = m
        if len(self._cache) > self._cap:
            self._cache.pop(next(iter(self._cache)))
        return m

    def get(self, meta: dict) -> dict | None:
        rd = (meta.get("context") or {}).get("run_dir")
        if rd:
            rec = self._run_map(Path(rd)).get(meta.get("call_id"))
            if rec:
                return rec
        p = STATE_DIR / "call_details" / f"{meta.get('call_id')}.json"
        if p.exists():
            try:
                return json.loads(p.read_text())
            except Exception:  # noqa: BLE001
                return None
        return None


# -------------------------------------------------------------- page makers
def _run_page(site: _Site, run_dir: Path, task: Any, cfg_name: str,
              model: str, calls: _CallIndex, full: _FullRecords,
              history_by_cand: dict[str, dict], task_paths: dict[str, Path]) -> None:
    task_name = task.name if task else run_dir.parent.parent.parent.name
    grade = _load_json(run_dir / "grade" / "grade.json")
    rel = (f"runs/{_slug(task_name)}/{_slug(cfg_name)}/"
           f"{_slug(model)}/{_slug(run_dir.name)}.md")
    page = site.root / rel
    L = []
    L.append(f"# Run · {task_name} / {cfg_name} / {model} / {run_dir.name}")
    L.append("")
    L.append(f"- started: {_iso(run_dir.stat().st_mtime)} (artifact mtime)")
    if task is not None:
        yaml_path = task_paths.get(task_name, EVAL_ROOT / "tasks")
        L.append(f"- scenario: {site.link(page, yaml_path, task_name)} "
                 f"· role **{task.role}** · category **{task.category}** · stakes **{task.stakes}** "
                 f"· depth **{task.depth}**")
        L.append(f"- probes: {', '.join(task.probes) if task.probes else '—'}")
    L.append(f"- config: **{cfg_name}** on subject model **{model}**")
    hist = history_by_cand.get(cfg_name)
    if hist:
        L.append(f"- candidate: {site.link(page, site.root / 'candidates' / f'{_slug(cfg_name)}.md', 'candidate page')}"
                 f" (method {hist.get('method')}, decision {hist.get('decision')})")
    else:
        L.append(f"- candidate: {site.link(page, site.root / 'candidates' / f'{_slug(cfg_name)}.md', 'candidate page')}")
    L.append("")

    # ---------------- the conversation -------------------------------------
    L.append("## What the assistant did")
    L.append("")
    if (run_dir / "transcript.md").exists():
        L.append(_fence_block("transcript (multi-turn)", (run_dir / "transcript.md").read_text(),
                              open_=True))
    elif (run_dir / "output.txt").exists():
        L.append(_fence_block("assistant response (single-turn)",
                              (run_dir / "output.txt").read_text(), open_=True))
    sp = run_dir / "system_prompt.txt"
    if sp.exists():
        L.append(_fence_block("system prompt (rendered, as sent)", sp.read_text()))
    L.append("")

    # ---------------- the grade -------------------------------------------
    L.append("## Grade")
    L.append("")
    if not grade:
        L.append("_No grade.json — run failed or was interrupted before judging._")
    else:
        L.append(f"**score {grade.get('score', 0):.3f}** · judges: {', '.join(grade.get('judges', []))}"
                 f" · tags: {', '.join(grade.get('tags', [])) or '—'}")
        L.append("")
        L.append("| dimension | score |")
        L.append("| --- | --- |")
        for k, name in DIM_NAMES.items():
            L.append(f"| {name} | {grade.get('metrics', {}).get(k, 0):.2f} |")
        L.append("")
        details = grade.get("details") or {}
        if details:
            L.append("### Per-judge detail")
            L.append("")
            for judge, d in sorted(details.items()):
                scores = d.get("scores", {})
                L.append(f"#### {judge}")
                L.append("")
                L.append(" | ".join(f"{d2}" for d2 in scores))
                L.append(" | ".join(f"**{v}**" for v in scores.values()))
                L.append("")
                if d.get("traits"):
                    L.append(f"traits: {', '.join(f'`{t}`' for t in d['traits'])}")
                if d.get("feedback"):
                    L.append("")
                    L.append(f"> {d['feedback']}")
                ev = d.get("evidence") or {}
                for dim, text in ev.items():
                    L.append(_fence_block(f"evidence · {dim}", text))
                L.append("")
        notes = grade.get("notes")
        if notes:
            L.append(f"feedback note: {notes}")
        L.append("")
        jp = run_dir / "grade" / "judge_prompt.md"
        if jp.exists():
            L.append(_fence_block("exact judge prompt (rubric + scenario + transcript)",
                                  jp.read_text()))

    # ---------------- the calls -------------------------------------------
    rd_key = str(run_dir.resolve())
    call_ids = calls.by_run.get(rd_key, [])
    L.append("## Calls made by this run")
    L.append("")
    if call_ids:
        L.append("| # | role | model | latency | tokens (p/c) | link |")
        L.append("| --- | --- | --- | --- | --- | --- |")
        for cid in call_ids:
            m = calls.by_id[cid]
            call_page = site.root / "calls" / _slug(m.get("role_tag", "?")) / f"{m['_seq']:06d}.md"
            L.append(f"| {m['_seq']} | {m.get('role_tag')} | {m.get('model')} "
                     f"| {_dur(m.get('latency'))} | {_tok(m.get('prompt_tokens'))}/{_tok(m.get('completion_tokens'))} "
                     f"| {site.link(page, call_page, 'call page')} |")
    else:
        L.append("_No call-log entries for this run dir (predates call logging, or reused)._")
    L.append("")

    # ---------------- raw artifacts ----------------------------------------
    # Do not link into evals/pedagogy/runs/: raw run dirs are intentionally
    # gitignored, so those links would be broken on the published site. Every
    # artifact's content is either reproduced above or represented by the
    # per-call pages; the raw grade files are embedded verbatim here.
    L.append("## Raw artifacts (smevals run dir)")
    L.append("")
    L.append("_The conversation, rendered system prompt, grade, judge prompt, "
             "and every call's full request/response are reproduced above and "
             "on the linked call pages. Raw grade artifacts are embedded below; "
             "the untouched smevals run directory stays with the local artifact "
             "tree for audit._")
    L.append("")
    for name in ("grade/grade.json", "grade/grade.yaml"):
        p = run_dir / name
        if p.exists():
            L.append(_fence_block(f"raw artifact · {name}", p.read_text()))
    L.append("")
    site.write(rel, "\n".join(L))


def _call_page(site: _Site, seq: int, meta: dict, calls: _CallIndex,
               full: _FullRecords, history_by_cand: dict[str, dict],
               runs_index: dict) -> None:
    role = meta.get("role_tag", "?")
    rel = f"calls/{_slug(role)}/{seq:06d}.md"
    page = site.root / rel
    ctx = meta.get("context") or {}
    ok = meta.get("ok", True)
    L = []
    L.append(f"# Call {seq:06d} · {role} · {meta.get('model', '?')}")
    L.append("")
    L.append(f"- ts: **{_iso(meta.get('ts'))}** · latency {_dur(meta.get('latency'))}"
             f" · tokens {_tok(meta.get('prompt_tokens'))} in / {_tok(meta.get('completion_tokens'))} out")
    L.append(f"- model: `{meta.get('model', '?')}` · role: `{role}` · "
             f"temperature: {meta.get('temperature', '—')} · max_tokens: {meta.get('max_tokens', '—')}")
    L.append(f"- status: {'**ok**' if ok else '**failed**'}"
             + (f" · completion id `{meta.get('completion_id', '')}`" if ok else ""))
    if ctx:
        ctx_bits = [f"`{k}`: {v}" for k, v in sorted(ctx.items())]
        L.append("- context: " + " · ".join(ctx_bits))
    L.append("")

    # back-links
    back = []
    rd = ctx.get("run_dir")
    if rd:
        rdp = Path(rd)
        if (rdp / "output.txt").exists():
            parts = rdp.relative_to(EVAL_ROOT).parts if rdp.is_relative_to(EVAL_ROOT) else ()
            # runs/<task>/<config>/<model>/<ts>
            if len(parts) >= 5:
                run_rel = ("runs/" + "/".join(_slug(x) for x in parts[1:5])) + ".md"
                back.append(site.link(page, site.root / run_rel, "← run page"))
    cfg = ctx.get("config")
    if cfg and cfg in history_by_cand:
        back.append(site.link(page, site.root / "candidates" / f"{_slug(cfg)}.md",
                              "← candidate page"))
    back.append(site.link(page, site.root / "calls" / _slug(role) / "index.md",
                          "← all " + role + " calls"))
    L.append(" · ".join(back))
    L.append("")

    rec = full.get(meta)
    if ok and rec:
        L.append("## Request")
        L.append("")
        L.append(_render_messages(rec.get("messages")))
        L.append("")
        L.append("## Response")
        L.append("")
        resp = rec.get("response", "")
        parsed = None
        if role == "judge" and resp:
            try:
                from .nrp import parse_json_loose
                parsed = parse_json_loose(resp)
            except Exception:  # noqa: BLE001
                parsed = None
        if parsed:
            L.append("### Parsed judge verdict")
            L.append("")
            scores = parsed.get("scores", {})
            L.append("| dimension | score |")
            L.append("| --- | --- |")
            for d, v in scores.items():
                L.append(f"| {d} | **{v}** |")
            L.append("")
            if parsed.get("traits"):
                L.append("traits: " + ", ".join(f"`{t}`" for t in parsed["traits"]))
                L.append("")
            if parsed.get("feedback"):
                L.append(f"> {parsed['feedback']}")
                L.append("")
            for d, text in (parsed.get("evidence") or {}).items():
                L.append(_fence_block(f"evidence · {d}", text))
            L.append(_fence_block("raw response", resp))
        else:
            L.append(_fence_block("response", resp, open_=True))
    elif not ok:
        L.append("## Failure")
        L.append("")
        L.append(_fence_block("error", meta.get("error", "unknown")))
    else:
        L.append("_No full-fidelity record found for this call "
                 "(it predates call logging or its run dir was pruned)._")

    fails = calls.failures.get(meta.get("call_id", ""), [])
    if fails:
        L.append("")
        L.append("## Retry attempts")
        L.append("")
        for f in fails:
            L.append(f"- attempt {f.get('attempt', '?')} at {_iso(f.get('ts'))}: "
                     f"`{str(f.get('error', ''))[:200]}`")
    site.write(rel, "\n".join(L))


def _calls_role_index(site: _Site, role: str, ids: list[str], calls: _CallIndex) -> None:
    page = site.root / "calls" / _slug(role) / "index.md"
    L = [f"# Calls · {role} ({len(ids)})", "",
         "Every API completion with this role. Pages are numbered by global "
         "call sequence; newest links are at the bottom.", ""]
    L.append("| # | ts | model | task | config | latency | status |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for cid in ids:
        m = calls.by_id[cid]
        ctx = m.get("context") or {}
        L.append(f"| [{m['_seq']:06d}]({m['_seq']:06d}.md) "
                 f"| {_iso(m.get('ts'))} | {m.get('model', '?')} "
                 f"| {ctx.get('task', '—')} | {ctx.get('config', ctx.get('cand_id', '—'))} "
                 f"| {_dur(m.get('latency'))} | {'ok' if m.get('ok', True) else 'FAILED'} |")
    site.write(f"calls/{_slug(role)}/index.md", "\n".join(L))


def _candidate_page(site: _Site, cand_id: str, hist: dict | None,
                    runs_index: dict, calls: _CallIndex) -> None:
    rel = f"candidates/{_slug(cand_id)}.md"
    page = site.root / rel
    # prompt text: candidates dir, baselines dir, or final- prefixed copy
    prompt = None
    for base in (EVAL_ROOT / "prompts" / "candidates", EVAL_ROOT / "prompts" / "baselines"):
        p = base / f"{cand_id}.md"
        if p.exists():
            prompt = p.read_text()
            break
    L = [f"# Candidate · {cand_id}"]
    L.append("")
    if hist:
        L.append(f"- method: **{hist.get('method')}** · iteration {hist.get('iteration')} · "
                 f"decision **{hist.get('decision')}**")
        if hist.get("parent"):
            parent_page = site.root / "candidates" / f"{_slug(hist['parent'])}.md"
            L.append(f"- parent: {site.link(page, parent_page, hist['parent'])}")
        if hist.get("niche"):
            L.append(f"- QD niche: `{hist['niche']}`")
        L.append(f"- Tier A fitness: **{hist.get('tier_a_fitness', 0):.3f}** "
                 f"· judge calls {hist.get('judge_calls_spent')} · bucket {hist.get('bucket')}")
        dims = {k: hist.get(k) for k in DIM_NAMES if hist.get(k) is not None}
        if dims:
            L.append(f"- dimensions: " + " · ".join(f"{DIM_NAMES[k].split()[0]} {v:.2f}"
                                                    for k, v in dims.items()))
        tv = hist.get("trait_vector") or {}
        if tv:
            top = sorted(tv.items(), key=lambda kv: -kv[1])[:8]
            L.append("- traits: " + " · ".join(f"`{k}`×{v}" for k, v in top))
    else:
        L.append("_No history record (e.g. a final-/probe-/composed- config)._")
    L.append("")

    if prompt is not None:
        L.append("## System prompt (full text)")
        L.append("")
        L.append(_fence_block("system prompt", prompt, open_=True))
        L.append("")
    else:
        L.append("_Prompt file not found (pruned?)._\n")

    # per-task runs across all tasks that used this config
    rows = []
    for task_name in sorted(runs_index):
        cfgs = runs_index[task_name]
        if cand_id in cfgs:
            for model in sorted(cfgs[cand_id]):
                for ts_dir in cfgs[cand_id][model]:
                    g = _load_json(ts_dir / "grade" / "grade.json") or {}
                    rows.append((task_name, model, ts_dir.name,
                                 g.get("score"), ts_dir))
    if rows:
        L.append(f"## Runs ({len(rows)})")
        L.append("")
        L.append("| task | model | run | score | link |")
        L.append("| --- | --- | --- | --- | --- |")
        for task_name, model, ts, score, ts_dir in rows[:400]:
            run_rel = (f"runs/{_slug(task_name)}/{_slug(cand_id)}/"
                       f"{_slug(model)}/{_slug(ts)}.md")
            L.append(f"| {task_name} | {model} | {ts} | {score if score is not None else '—'} "
                     f"| {site.link(page, site.root / run_rel, 'run page')} |")
        if len(rows) > 400:
            L.append("")
            L.append(f"_…and {len(rows) - 400} more runs — see the task pages._")
        L.append("")

    gen_ids = [cid for cid in calls.by_config.get(cand_id, [])
               if calls.by_id[cid].get("role_tag") == "gen"]
    if gen_ids:
        L.append(f"## Generation calls that produced this candidate ({len(gen_ids)})")
        L.append("")
        for cid in gen_ids:
            m = calls.by_id[cid]
            gen_call_page = site.root / "calls" / "gen" / f"{m['_seq']:06d}.md"
            label = f"call {m['_seq']:06d}"
            L.append(f"- {site.link(page, gen_call_page, label)} "
                     f"· purpose {((m.get('context') or {}).get('purpose') or '—')} · {_iso(m.get('ts'))}")
        L.append("")
    site.write(rel, "\n".join(L))


# ------------------------------------------------------------------- build
def build(site_dir: str | Path | None = None) -> tuple[Path, dict]:
    t0 = time.time()
    site_dir = Path(site_dir) if site_dir else SITE_DEFAULT
    if site_dir.exists():
        shutil.rmtree(site_dir)
    (site_dir / "calls").mkdir(parents=True, exist_ok=True)
    site = _Site(site_dir)

    ledger = _load_json(STATE_DIR / "ledger.json") or {}
    history = _load_jsonl(STATE_DIR / "history.jsonl")
    archive = _load_json(STATE_DIR / "archive.json") or {"niches": {}}
    incumbent = _load_json(STATE_DIR / "incumbent.json")
    manifest = _load_yaml(EVAL_ROOT / "corpus" / "manifest.yaml")
    agreement = _load_json(EVAL_ROOT / "calibration" / "results" / "agreement.json")
    transfer = _load_json(EVAL_ROOT / "runs" / "_transfer_matrix.json")
    tasks, task_paths = _load_tasks()
    runs_index = _scan_runs()

    history_by_cand: dict[str, dict] = {}
    for h in history:
        history_by_cand.setdefault(h.get("cand_id"), h)

    calls = _CallIndex()
    calls.scan()
    full = _FullRecords()

    # ---------------- call pages (every single one) ------------------------
    for cid in calls.order:
        meta = calls.by_id[cid]
        try:
            _call_page(site, meta["_seq"], meta, calls, full,
                       history_by_cand, runs_index)
        except Exception as e:  # noqa: BLE001
            site.warnings.append(f"call {meta.get('call_id')}: {e}")
    for role in ROLE_ORDER + sorted(set(calls.by_role) - set(ROLE_ORDER)):
        ids = calls.by_role.get(role, [])
        if ids:
            try:
                _calls_role_index(site, role, ids, calls)
            except Exception as e:  # noqa: BLE001
                site.warnings.append(f"calls index {role}: {e}")

    # ---------------- run pages -------------------------------------------
    n_runs = 0
    for task_name, cfgs in sorted(runs_index.items()):
        for cfg_name, models in sorted(cfgs.items()):
            for model, ts_dirs in sorted(models.items()):
                for ts_dir in ts_dirs:
                    try:
                        _run_page(site, ts_dir, tasks.get(task_name), cfg_name,
                                  model, calls, full, history_by_cand, task_paths)
                        n_runs += 1
                    except Exception as e:  # noqa: BLE001
                        site.warnings.append(f"run {ts_dir}: {e}")

    # ---------------- candidate pages --------------------------------------
    cand_ids = set(history_by_cand)
    for task_name, cfgs in runs_index.items():
        cand_ids.update(cfgs)
    # Also surface generated candidates whose runs were pruned or never
    # started (their generation calls are still in the audit log).
    cand_ids.update(c for c in calls.by_config if c)
    for cand_id in sorted(cand_ids):
        try:
            _candidate_page(site, cand_id, history_by_cand.get(cand_id),
                            runs_index, calls)
        except Exception as e:  # noqa: BLE001
            site.warnings.append(f"candidate {cand_id}: {e}")

    # ---------------- task pages -------------------------------------------
    _task_pages(site, tasks, task_paths, runs_index, manifest)

    # ---------------- method / stage pages ---------------------------------
    _method_pages(site, history)
    _calibration_page(site, agreement)
    _final_page(site, runs_index, history_by_cand, transfer)
    _probe_page(site, transfer)
    _compose_page(site, runs_index)

    # ---------------- ledger, corpus, archive, history ----------------------
    _budget_page(site, ledger)
    _corpus_page(site, tasks, manifest, runs_index)
    _archive_page(site, archive)
    _history_page(site, history)
    _calls_index_page(site, calls)
    _index_page(site, ledger, history, manifest, agreement, runs_index, calls,
                tasks, transfer, t0)

    stats = {
        "pages": site.pages,
        "calls": len(calls.order),
        "runs": n_runs,
        "warnings": site.warnings,
        "broken_links": _verify(site),
        "seconds": round(time.time() - t0, 1),
    }
    (site_dir / "_build.json").write_text(json.dumps(
        {k: v for k, v in stats.items() if k != "warnings"} | {
            "warning_count": len(site.warnings)}, indent=2))
    return site_dir, stats


# -------------------------------------------------------- secondary pages
def _task_pages(site: _Site, tasks: dict, task_paths: dict[str, Path],
                runs_index: dict, manifest: dict) -> None:
    page = site.root / "runs.md"
    L = ["# Scenarios & runs", "",
         "One page per scenario; each links every run ever executed against it.",
         ""]
    splits = (manifest or {}).get("splits", {})
    split_of: dict[str, str] = {}
    for split, names in splits.items():
        for n in names or []:
            split_of[n] = split
    L.append("| task | category | role | stakes | depth | split | runs | page |")
    L.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    names = sorted(set(list(tasks) + list(runs_index)))
    for name in names:
        t = tasks.get(name)
        n_runs = sum(len(ts) for cfgs in runs_index.get(name, {}).values()
                     for ts in cfgs.values())
        L.append(f"| {name} | {t.category if t else '?'} | {t.role if t else '?'} "
                 f"| {t.stakes if t else '?'} | {t.depth if t else '?'} "
                 f"| {split_of.get(name, '—')} | {n_runs} "
                 f"| {site.link(page, site.root / 'runs' / f'{_slug(name)}.md', 'open')} |")
    site.write("runs.md", "\n".join(L))

    for name in names:
        t = tasks.get(name)
        tpage = site.root / "runs" / f"{_slug(name)}.md"
        T = [f"# Scenario · {name}"]
        T.append("")
        if t is not None:
            T += [f"- role: **{t.role}** · category: **{t.category}** · stakes: **{t.stakes}**"
                  f" · depth: **{t.depth}** · turns: {t.turns or '—'}",
                  f"- probes: {', '.join(t.probes) if t.probes else '—'}",
                  f"- intent: {t.intent}",
                  f"- split: {split_of.get(name, '—')} · seed: {t.seed}",
                  "",
                  _fence_block("user prompt / opening", t.opening or t.prompt or ""),
                  ]
            if t.persona:
                T.append(_fence_block("persona (user-sim)", t.persona))
            yaml_path = task_paths.get(name, EVAL_ROOT / "tasks")
            T.append(f"scenario YAML: {site.link(tpage, yaml_path, yaml_path.name)}")
            T.append("")
        cfgs = runs_index.get(name, {})
        T.append(f"## Runs against this scenario ({sum(len(ts) for c in cfgs.values() for ts in c.values())})")
        T.append("")
        T.append("| config | model | run | score | link |")
        T.append("| --- | --- | --- | --- | --- |")
        for cfg_name, models in sorted(cfgs.items()):
            for model, ts_dirs in sorted(models.items()):
                for ts_dir in ts_dirs:
                    g = _load_json(ts_dir / "grade" / "grade.json") or {}
                    run_rel = f"runs/{_slug(name)}/{_slug(cfg_name)}/{_slug(model)}/{_slug(ts_dir.name)}.md"
                    T.append(f"| {cfg_name} | {model} | {ts_dir.name} "
                             f"| {g.get('score', '—')} "
                             f"| {site.link(tpage, site.root / run_rel, 'run page')} |")
        site.write(f"runs/{_slug(name)}.md", "\n".join(T))


def _method_pages(site: _Site, history: list[dict]) -> None:
    ipage = site.root / "methods.md"
    L = ["# Search methods", ""]
    for method, title, extra in (
            ("baseline", "Baselines (Tier A)", None),
            ("independent", "Method A — independent rewrites", None),
            ("hillclimb", "Method B — hill-climbing (reflect–mutate)", "incumbent"),
            ("qd", "Method C — quality–diversity archive", "archive")):
        recs = [h for h in history if h.get("method") == method]
        L.append(f"- [{title}]({_slug(method)}.md) — {len(recs)} evaluated candidates")
    site.write("methods.md", "\n".join(L))

    for method, title in (("baseline", "Baselines (Tier A)"),
                          ("independent", "Method A — independent rewrites"),
                          ("hillclimb", "Method B — hill-climbing"),
                          ("qd", "Method C — quality–diversity archive")):
        page = site.root / f"{_slug(method)}.md"
        recs = [h for h in history if h.get("method") == method]
        M = [f"# {title}", "", f"{len(recs)} evaluated candidates.", ""]
        if method == "hillclimb":
            inc = _load_json(STATE_DIR / "incumbent.json")
            if inc:
                M.append(f"Final incumbent: **{inc.get('incumbent', {}).get('cand_id')}** "
                         f"(fitness {inc.get('incumbent', {}).get('fitness', 0):.3f}) · "
                         f"terminated: {inc.get('terminated_reason', '—')}")
                M.append("")
        if method == "qd":
            arch = _load_json(STATE_DIR / "archive.json") or {}
            M.append(f"Archive niches occupied: **{len(arch.get('niches', {}))}** "
                     f"(see [archive map](archive.md))")
            M.append("")
        if recs:
            M.append("| iter | candidate | parent | fitness | D1 | D2 | D3 | D4 | D5 | decision | judge calls |")
            M.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
            for h in recs:
                cand_page = site.root / "candidates" / f"{_slug(h['cand_id'])}.md"
                M.append(f"| {h.get('iteration', '—')} "
                         f"| {site.link(page, cand_page, h['cand_id'])} "
                         f"| {h.get('parent') or '—'} | {h.get('tier_a_fitness', 0):.3f} "
                         f"| " + " | ".join(f"{h.get(k, 0):.2f}" for k in DIM_NAMES)
                         + f" | {h.get('decision')} | {h.get('judge_calls_spent')} |")
        else:
            M.append("_No records yet._")
        M.append("")
        site.write(f"{_slug(method)}.md", "\n".join(M))


def _calibration_page(site: _Site, agreement: dict | None) -> None:
    refs_dir = EVAL_ROOT / "calibration" / "references"
    page = site.root / "calibration.md"
    L = ["# Judge calibration (M2)", "",
         "Thresholds: ≥60% exact and ≥90% within-1 per judge×dimension vs gold; "
         "≥55% mean pairwise inter-judge exact.", ""]
    if agreement:
        L.append(f"**Pass: {agreement.get('pass')}** · "
                 f"mean pairwise exact {agreement.get('mean_pairwise_exact', 0):.0%}")
        L.append("")
        L.append("## Per-judge agreement vs gold")
        L.append("")
        L.append("| judge | dimension | exact | within-1 |")
        L.append("| --- | --- | --- | --- |")
        for judge, dims in (agreement.get("per_judge") or {}).items():
            for d, v in dims.items():
                L.append(f"| {judge} | {d} | {v['exact']:.0%} | {v['within1']:.0%} |")
        if agreement.get("failures"):
            L.append("")
            L.append("**Failures:**")
            L.append("")
            L.extend(f"- {f}" for f in agreement["failures"])
    else:
        L.append("_No agreement report yet — run `make calibrate`._")
    L.append("")
    refs = sorted(refs_dir.glob("calib-*.yaml"))
    if refs:
        L.append(f"## References ({len(refs)})")
        L.append("")
        L.append("| ref | seed task | category | archetype | gold mean | judged mean | raw |")
        L.append("| --- | --- | --- | --- | --- | --- | --- |")
        for p in refs:
            ref = yaml.safe_load(p.read_text()) if p.exists() else {}
            run_dir = refs_dir / "_runs" / p.stem
            g = _load_json(run_dir / "grade" / "grade.json") or {}
            gold = ref.get("gold", {}).get("scores", {})
            gmean = sum(gold.values()) / len(gold) if gold else 0
            L.append(f"| {p.stem} | {ref.get('seed_task')} | {ref.get('category')} "
                     f"| {ref.get('archetype')} | {gmean:.2f} | {g.get('score', '—')} "
                     f"| {site.link(page, p, 'yaml')} |")
        L.append("")
        if (refs_dir / "_runs").exists():
            L.append("Calibration judge calls use the same audit log as search "
                     "runs; open " + site.link(page, site.root / "calls.md", "all calls")
                     + " and match `task: calib-*` in a call page's context.")
    site.write("calibration.md", "\n".join(L))


def _final_page(site: _Site, runs_index: dict, history_by_cand: dict,
                transfer: list | None) -> None:
    page = site.root / "final.md"
    # Deliberately use the report's compatibility aggregation, not every
    # grade under final-*: old five-judge and old-prompt artifacts stay
    # browsable on run/candidate pages, but must not contaminate this table.
    hg = report_mod.heldout_grades()
    L = ["# Held-out final (M6, Tier B)", "",
         "10 finalists + QD elites on the frozen 30 single + 8 multi scenarios, "
         "full current judge panel. This set was never run during search.", ""]
    if hg:
        L.append("| config | n runs | score | D1 | D2 | D3 | D4 | D5 |")
        L.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
        for cfg_name in sorted(hg, key=lambda c: -hg[c]["score"]):
            v = hg[cfg_name]
            dims = v["metrics"]
            L.append(f"| {site.link(page, site.root / 'candidates' / f'{_slug(cfg_name)}.md', cfg_name)} "
                     f"| {v['n']} | **{v['score']:.3f}** | "
                     + " | ".join(f"{dims[k]:.2f}" for k in DIM_NAMES) + " |")
        L.append("")
        L.append("_Only runs compatible with the current judge panel and rendered "
                 "prompt are counted. Retired-panel and older-prompt runs remain "
                 "visible on the scenario and candidate pages as audit artifacts._")
    else:
        L.append("_No held-out final runs yet — run `make finaleval`._")
    L.append("")
    site.write("final.md", "\n".join(L))


def _probe_page(site: _Site, transfer: list | None) -> None:
    subjects = load_roster().probe_subjects
    L = ["# Generality probe (M6)", "",
         f"4 finalists × {len(subjects)} alternate subject model(s) "
         f"({', '.join(subjects)}) on the held-out set: does the prompt's "
         "advantage transfer across models?", ""]
    if transfer:
        L.append("| prompt | subject | fitness |")
        L.append("| --- | --- | --- |")
        for d in transfer:
            L.append(f"| {d.get('prompt')} | {d.get('subject')} | {d.get('fitness', 0):.3f} |")
    else:
        L.append("_No transfer matrix yet — run `make probe`._")
    L.append("")
    site.write("probe.md", "\n".join(L))


def _compose_page(site: _Site, runs_index: dict) -> None:
    page = site.root / "compose.md"
    L = ["# Composition check (§11.4)", "",
         "Winner alone vs composed with the live `basic_prompt_filter` role "
         "suffixes, on held-out role-tagged scenarios.", ""]
    # The "alone" leg must come from the same current-panel aggregation as
    # final.md; composed-* runs are fresh and have no retired-panel history.
    hg = report_mod.heldout_grades()
    agg: dict[str, tuple[int, float]] = {
        cfg: (v["n"], v["score"]) for cfg, v in hg.items()}
    for task_name, cfgs in runs_index.items():
        for cfg_name in cfgs:
            if not cfg_name.startswith("composed-"):
                continue
            scores = []
            for model, ts_dirs in cfgs[cfg_name].items():
                for ts_dir in ts_dirs:
                    g = _load_json(ts_dir / "grade" / "grade.json") or {}
                    if g.get("score") is not None:
                        scores.append(g["score"])
            if scores:
                agg[cfg_name] = (len(scores), sum(scores) / len(scores))
    if agg:
        L.append("| config | n | mean score |")
        L.append("| --- | --- | --- |")
        for cfg_name in sorted(agg):
            n, mean = agg[cfg_name]
            L.append(f"| {site.link(page, site.root / 'candidates' / f'{_slug(cfg_name)}.md', cfg_name)} "
                     f"| {n} | {mean:.3f} |")
    dpath = REPO_ROOT / "docs" / "dossier" / "composition.md"
    if dpath.exists():
        L.append("")
        L.append(site.link(page, dpath, "dossier composition note"))
    L.append("")
    site.write("compose.md", "\n".join(L))


def _budget_page(site: _Site, ledger: dict) -> None:
    page = site.root / "budget.md"
    L = ["# Budget ledger", "",
         f"- EVAL (judge completions): **{ledger.get('eval_spent', 0)} / "
         f"{ledger.get('eval_total', 0)}**",
         f"- GEN (all other completions): **{ledger.get('gen_spent', 0)} / "
         f"{ledger.get('gen_total', 0)}**", "",
         "| share | allocated | spent | gen spent | closed |",
         "| --- | --- | --- | --- | --- |"]
    for name, s in sorted((ledger.get("shares") or {}).items()):
        L.append(f"| {name} | {s.get('allocated')} | {s.get('spent')} "
                 f"| {s.get('gen_spent')} | {s.get('closed')} |")
    subs = ledger.get("substitutions") or []
    if subs:
        L += ["", "## Judge substitutions", ""]
        L.extend(f"- `{s['role']}`: {s['original']} → {s['substitute']} ({s['reason']})"
                 for s in subs)
    terms = (ledger.get("phases") or {}).get("terminations") or {}
    if terms:
        L += ["", "## Share terminations", ""]
        L.extend(f"- {k}: {v}" for k, v in sorted(terms.items()))
    L.append("")
    site.write("budget.md", "\n".join(L))


def _corpus_page(site: _Site, tasks: dict, manifest: dict | None, runs_index: dict) -> None:
    page = site.root / "corpus.md"
    L = ["# Scenario corpus (M1)", ""]
    if manifest:
        splits = manifest.get("splits", {})
        L.append(f"corpus_version **{manifest.get('corpus_version')}** · seed {manifest.get('seed')} "
                 f"frozen {manifest.get('created_at')}")
        L.append("")
        for split, names in splits.items():
            L.append(f"- **{split}**: {len(names or [])} scenarios")
        L.append("")
        L.append(site.link(page, EVAL_ROOT / "corpus" / "manifest.yaml", "manifest.yaml"))
        L.append("")
    seeds = [t for t in tasks.values() if getattr(t, "seed", False)]
    L.append(f"{len(tasks)} scenarios total · {len(seeds)} hand-authored seeds "
              f"(spec §7.3) · the rest LLM-expanded + validated (§7.4).")
    L.append("")
    L.append("Full table with per-scenario run counts: [runs.md](runs.md).")
    L.append("")
    site.write("corpus.md", "\n".join(L))


def _archive_page(site: _Site, archive: dict) -> None:
    page = site.root / "archive.md"
    niches = archive.get("niches", {})
    L = ["# QD archive", "",
         f"**{len(niches)} niches occupied** (trait-pair keys).", ""]
    if niches:
        L.append("| niche | elite | fitness |")
        L.append("| --- | --- | --- |")
        for key in sorted(niches, key=lambda k: -niches[k].get("fitness", 0)):
            e = niches[key]
            elite_page = site.root / "candidates" / f"{_slug(e.get('cand_id', 'x'))}.md"
            L.append(f"| `{key}` "
                     f"| {site.link(page, elite_page, e.get('cand_id', '?'))} "
                     f"| {e.get('fitness', 0):.3f} |")
    L.append("")
    site.write("archive.md", "\n".join(L))


def _history_page(site: _Site, history: list[dict]) -> None:
    page = site.root / "history.md"
    L = [f"# Candidate history ({len(history)} evaluations)", "",
         "| ts | method | candidate | parent | fitness | decision | judge calls |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for h in history:
        cand_page = site.root / "candidates" / f"{_slug(h['cand_id'])}.md"
        L.append(f"| {h.get('ts')} | {h.get('method')} "
                 f"| {site.link(page, cand_page, h['cand_id'])} "
                 f"| {h.get('parent') or '—'} | {h.get('tier_a_fitness', 0):.3f} "
                 f"| {h.get('decision')} | {h.get('judge_calls_spent')} |")
    site.write("history.md", "\n".join(L))


def _calls_index_page(site: _Site, calls: _CallIndex) -> None:
    page = site.root / "calls.md"
    L = ["# Every NRP call", "",
         f"**{len(calls.order)} calls** across all stages. Each has a page with "
         "the full request, full response, latency, tokens, and retry history.",
         ""]
    L.append("| role | calls | page |")
    L.append("| --- | --- | --- |")
    for role in ROLE_ORDER + sorted(set(calls.by_role) - set(ROLE_ORDER)):
        ids = calls.by_role.get(role, [])
        if ids:
            L.append(f"| {role} | {len(ids)} "
                     f"| {site.link(page, site.root / 'calls' / _slug(role) / 'index.md', 'browse')} |")
    if calls.failures:
        n_fail_lines = sum(len(v) for v in calls.failures.values())
        L.append("")
        L.append(f"{n_fail_lines} failed attempts were retried; they appear on "
                 "their call's page under 'Retry attempts'.")
    L.append("")
    site.write("calls.md", "\n".join(L))


def _index_page(site: _Site, ledger: dict, history: list[dict], manifest: dict | None,
               agreement: dict | None, runs_index: dict, calls: _CallIndex,
               tasks: dict, transfer, t0: float) -> None:
    page = site.root / "index.md"
    n_runs = sum(len(ts) for cfgs in runs_index.values()
                 for m in cfgs.values() for ts in m.values())
    methods_run = sorted({h.get("method") for h in history} - {None})
    L = ["# Pedagogical prompt search — results site", "",
         "*Every call, run, grade, and candidate is one click deep. Start "
         "anywhere; every page links back up.*", ""]
    L.append(f"built {_iso(time.time())} · {len(calls.order)} calls · {n_runs} runs · "
             f"{len(history)} candidate evaluations · {len(tasks)} scenarios")
    L.append("")
    L.append("## Where to look")
    L.append("")
    L.append("| page | what's there |")
    L.append("| --- | --- |")
    L.append("| [methods.md](methods.md) | the three search methods + baselines, all candidates |")
    L.append("| [final.md](final.md) | held-out Tier B comparison (the headline table) |")
    L.append("| [probe.md](probe.md) | generality: finalists on other subject models |")
    L.append("| [compose.md](compose.md) | role-suffix composition check |")
    L.append("| [calls.md](calls.md) | every NRP call, full request + response |")
    L.append("| [runs.md](runs.md) | every scenario and every run against it |")
    L.append("| [calibration.md](calibration.md) | judge agreement vs gold |")
    L.append("| [archive.md](archive.md) | QD niches and their elites |")
    L.append("| [budget.md](budget.md) | the two ledgers, per share |")
    L.append("| [history.md](history.md) | every candidate evaluation, in order |")
    L.append("")
    rep = REPO_ROOT / "docs" / "report" / "report.md"
    if rep.exists():
        L.append(f"The narrative report (M7) lives at "
                 f"{site.link(page, rep, 'docs/report/report.md')}.")
        L.append("")
    L.append("## Status")
    L.append("")
    L.append("| stage | state |")
    L.append("| --- | --- |")
    L.append(f"| M1 corpus | {'frozen: ' + str(manifest.get('corpus_version')) if manifest else 'pending'} |")
    if agreement:
        cal = "pass" if agreement.get("pass") else (
            f"FAIL ({len(agreement.get('failures', []))} thresholds; "
            "[details](calibration.md))")
    else:
        cal = "pending"
    L.append(f"| M2 calibration | {cal} |")
    L.append(f"| M3 baselines | {'done (' + str(len([h for h in history if h.get('method') == 'baseline'])) + ')' if any(h.get('method') == 'baseline' for h in history) else 'pending'} |")
    L.append(f"| M5 search | {', '.join(methods_run) if methods_run else 'pending'} |")
    hg = report_mod.heldout_grades()
    final_state = ("pending" if not hg else
                   f"started ({len(hg)} configs, "
                   f"{sum(v['n'] for v in hg.values())} held-out runs)")
    L.append(f"| M6 final eval | {final_state} |")
    L.append(f"| M6 probe | {'done' if transfer else 'pending'} |")
    L.append("")
    ev = ledger.get("eval_spent", 0)
    et = ledger.get("eval_total", 0)
    gv = ledger.get("gen_spent", 0)
    gt = ledger.get("gen_total", 0)
    L.append(f"Budget: **{ev:,} / {et:,}** judge calls · **{gv:,} / {gt:,}** other calls "
             f"([details](budget.md)).")
    L.append("")
    L.append("## Reading a page")
    L.append("")
    L.append("- A **run page** shows the scenario, the exact system prompt, the full "
             "transcript, the per-judge scores with cited evidence, and links to the "
             "raw smevals artifacts and every API call the run made.")
    L.append("- A **call page** shows the exact request messages and response, tokens, "
             "latency, and any retry attempts.")
    L.append("- A **candidate page** shows the full prompt text, its lineage, and "
             "every run it was ever in.")
    L.append("")
    site.write("index.md", "\n".join(L))


# ------------------------------------------------------------ verification
_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#\s]+)[^)]*\)")


def _verify(site: _Site) -> int:
    broken = 0
    for page in sorted(site.root.rglob("*.md")):
        try:
            text = page.read_text()
        except Exception:  # noqa: BLE001
            continue
        for target in _LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            t = (page.parent / target).resolve()
            if not t.exists():
                broken += 1
                if len(site.warnings) < 50:
                    site.warnings.append(f"broken link in {page.name}: {target}")
    return broken
