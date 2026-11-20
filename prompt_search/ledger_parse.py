# Ledger parsing (spec §3.4): walk runs/ → judge_calls.jsonl aggregation →
# ledger update. The runs/ artifacts are the source of truth for judge-call
# counts; the ledger reconciles against them after every smevals invocation.
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CallCounts:
    eval_calls: int = 0     # judge completions (successful scoring calls)
    gen_calls: int = 0      # subject/user-sim/other completions (from run logs)
    per_model: Counter = Counter()
    per_role: Counter = Counter()

    def __post_init__(self) -> None:
        if not isinstance(self.per_model, Counter):
            self.per_model = Counter(self.per_model)
        if not isinstance(self.per_role, Counter):
            self.per_role = Counter(self.per_role)

    def __add__(self, other: "CallCounts") -> "CallCounts":
        return CallCounts(
            self.eval_calls + other.eval_calls,
            self.gen_calls + other.gen_calls,
            self.per_model + other.per_model,
            self.per_role + other.per_role,
        )


def parse_grade_workspace(grade_dir: Path) -> CallCounts:
    """One grade dir (…/grades/<grader>/…): judge_calls.jsonl holds one line
    per judge call: {model, role_tag, latency, tokens, scores_hash}."""
    counts = CallCounts()
    jc = grade_dir / "judge_calls.jsonl"
    if not jc.exists():
        return counts
    for line in jc.read_text().splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get("ok") is False:
            continue  # failed attempts are surfaced by the site, not counted
        counts.eval_calls += 1
        counts.per_model[rec.get("model", "?")] += 1
        counts.per_role[rec.get("role_tag", "judge")] += 1
    return counts


def parse_run_dir(run_dir: Path) -> CallCounts:
    """One run dir (…/runs/<task>/<config>/<model>/<ts>/): count the model
    completions recorded in call_log entries (request.json/response.json)."""
    counts = CallCounts()
    log = run_dir / "call_log.jsonl"
    if log.exists():
        for line in log.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec.get("ok") is False:
                continue  # failed attempts are surfaced by the site, not counted
            counts.gen_calls += 1
            counts.per_model[rec.get("model", "?")] += 1
            counts.per_role[rec.get("role_tag", "subject")] += 1
    return counts


def walk_runs(runs_dir: Path) -> CallCounts:
    """Aggregate all judge_calls.jsonl under grades/ and call logs under runs/
    for a config (or a whole runs tree)."""
    total = CallCounts()
    if not runs_dir.exists():
        return total
    for jc in sorted(runs_dir.rglob("judge_calls.jsonl")):
        total = total + parse_grade_workspace(jc.parent)
    for log in sorted(runs_dir.rglob("call_log.jsonl")):
        total = total + parse_run_dir(log.parent)
    return total


def judge_calls_for_candidate(runs_dir: Path, cand_id: str) -> list[dict]:
    """All judge-call records (incl. traits + feedback) for one candidate,
    used by archive trait aggregation and hill-climb reflection."""
    out: list[dict] = []
    if not runs_dir.exists():
        return out
    for jc in sorted(runs_dir.rglob("judge_calls.jsonl")):
        if cand_id not in str(jc):
            continue
        for line in jc.read_text().splitlines():
            if not line.strip():
                continue
            out.append(json.loads(line))
    return out


def grades_for_candidate(runs_dir: Path, cand_id: str) -> list[dict]:
    """All grade records for one candidate (grade.json files)."""
    out: list[dict] = []
    if not runs_dir.exists():
        return out
    for g in sorted(runs_dir.rglob("grade.json")):
        if cand_id in str(g):
            try:
                out.append(json.loads(g.read_text()))
            except Exception:
                continue
    return out