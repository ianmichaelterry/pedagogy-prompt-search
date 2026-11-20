# Candidate evaluation driver (spec §3.3, §10.0): writes prompt + config,
# runs the smevals-suite runner/checker scripts per the documented contract,
# parses grades + judge-call logs into the budget ledger.
#
# Local mode (default) executes evals/pedagogy/runners/run-llm and
# evals/pedagogy/checkers/{transcript-lint,llm-judge} via subprocess with the
# smevals env contract, writing the same runs/ layout the CLI would;
# SMEVALS_BIN selects the external `smevals` CLI instead (see DECISIONS.md D1).
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

from .config import EVAL_ROOT, STATE_DIR, SearchCfg, load_roster
from .corpus import Task
from .nrp import NRPClient

TIER_A_COST = 72    # 24 probe tasks × 3 rotating judges
TIER_B_COST = 190  # 38 held-out tasks × all 5 judges


@dataclass
class EvalResult:
    cand_id: str
    fitness: float
    dims: dict[str, float]           # d1_usefulness .. d5_friction (0..1)
    trait_vector: dict[str, int]
    tags: list[str]
    feedback: list[str]
    per_task: dict[str, dict] = field(default_factory=dict)
    judge_calls: list[dict] = field(default_factory=list)
    n_judge_calls: int = 0


def write_candidate(cand_id: str, prompt_text: str, model: str | None = None,
                     eval_root: Path = EVAL_ROOT) -> tuple[Path, Path]:
    """prompts/candidates/cand-NNNN.md + configs/candidates/cand-NNNN.yaml
    (spec §4.1). One runner handles both depths, so one config per candidate."""
    if model is None:
        from .config import load_roster
        model = load_roster().subject
    prompt_path = eval_root / "prompts" / "candidates" / f"{cand_id}.md"
    prompt_path.parent.mkdir(parents=True, exist_ok=True)
    prompt_path.write_text(prompt_text if prompt_text.endswith("\n") else prompt_text + "\n")
    cfg_path = eval_root / "configs" / "candidates" / f"{cand_id}.yaml"
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    cfg_path.write_text(yaml.safe_dump({
        "name": cand_id,
        "runner": "../../runners/run-llm",
        "model": model,
        "system_prompt_file": f"prompts/candidates/{cand_id}.md",
    }, sort_keys=False))
    return prompt_path, cfg_path


def _base_env() -> dict[str, str]:
    return {k: v for k, v in os.environ.items()
            if not k.startswith("SMEVALS_")}


def _task_env(task: Task, extra: dict[str, str]) -> dict[str, str]:
    env = _base_env()
    env["SMEVALS_TASK"] = task.name
    fields = {
        "NAME": task.name, "ROLE": task.role, "CATEGORY": task.category,
        "STAKES": task.stakes, "DEPTH": task.depth,
        "PROBES": ", ".join(task.probes), "INTENT": task.intent,
    }
    if task.persona_name:
        fields["PERSONA_NAME"] = task.persona_name
    if task.persona:
        fields["PERSONA"] = task.persona
    if task.opening:
        fields["OPENING"] = task.opening
        fields["PROMPT"] = task.opening
        fields["TURNS"] = str(task.turns)
    else:
        fields["PROMPT"] = task.prompt
    for k, v in fields.items():
        env[f"SMEVALS_TASK_{k}"] = v
    # runner contract: SMEVALS_PROMPT is the task's user message
    env["SMEVALS_PROMPT"] = fields["PROMPT"]
    env.update(extra)
    return env


def run_task(cfg: SearchCfg, task: Task, config_name: str, model: str,
             system_prompt_file: Path, judges: list[str],
             eval_root: Path = EVAL_ROOT, use_cli: bool | None = None,
             stage: str | None = None) -> dict | None:
    """Run one task under one config and grade it with the given judge bucket.
    Resumable: a run with a grade.json is skipped (spec §13). Returns the
    grade dict or None if the run already exists."""
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = eval_root / "runs" / task.name / config_name / model
    latest = sorted(run_dir.glob("*/output.txt")) if run_dir.exists() else []
    if latest:
        # idempotent re-run (spec §13): reuse the newest existing output —
        # no new model or judge calls are made, so the ledger doesn't move.
        existing = latest[-1].parent
        grade = existing / "grade" / "grade.json"
        if grade.exists():
            g = json.loads(grade.read_text())
            g["_reused"] = True
            return g
        run_dir = existing
    else:
        run_dir = run_dir / ts
        run_dir.mkdir(parents=True, exist_ok=True)

    use_cli = use_cli if use_cli is not None else bool(os.environ.get("SMEVALS_BIN"))
    env = _task_env(task, {
        "SMEVALS_MODEL": model,
        "SMEVALS_RUN_DIR": str(run_dir),
        "SMEVALS_SYSTEM_PROMPT_FILE": str(system_prompt_file),
    })
    # Every NRP call made by the runner/checker subprocesses appends one
    # metadata line to the global call log (joined to the full-fidelity
    # run-dir records by call_id), carrying this context (DECISIONS.md D7).
    env.setdefault("PROMPT_SEARCH_CALL_LOG", str(STATE_DIR / "calls.jsonl"))
    env["PROMPT_SEARCH_CALL_CONTEXT"] = json.dumps({
        "stage": stage or "eval",
        "task": task.name,
        "config": config_name,
        "model": model,
        "run_dir": str(run_dir),
        "judges": ",".join(judges),
    })
    if use_cli:
        smevals_bin = os.environ["SMEVALS_BIN"]
        cmd = [smevals_bin, "run", "--eval", str(eval_root),
               "--task", task.name, "--config", config_name]
        res = subprocess.run(cmd, env=env, capture_output=True, text=True,
                            cwd=str(run_dir))
        if res.returncode != 0:
            raise RuntimeError(f"smevals run failed for {task.name}/{config_name}: {res.stderr}")
        (run_dir / "output.txt").write_text(res.stdout)
    else:
        runner = eval_root / "runners" / "run-llm"
        res = subprocess.run([sys.executable, str(runner)], env=env,
                             capture_output=True, text=True, cwd=str(run_dir))
        if res.returncode != 0:
            raise RuntimeError(f"runner failed for {task.name}/{config_name}: {res.stderr}")

    # required pre-check: transcript well-formed (spec §7.6.2)
    lint = eval_root / "checkers" / "transcript-lint"
    res = subprocess.run([sys.executable, str(lint)],
                         env={**_base_env(), "SMEVALS_RUN_DIR": str(run_dir)},
                         capture_output=True, text=True, cwd=str(run_dir))
    if res.returncode != 0:
        sys.stderr.write(f"transcript-lint failed for {task.name}/{config_name}: {res.stderr}\n")
        return None

    env["SMEVALS_RUN_DIR"] = str(run_dir)
    env["SMEVALS_CHECK_JUDGES"] = ",".join(judges)
    checker = eval_root / "checkers" / "llm-judge"
    res = subprocess.run([sys.executable, str(checker)], env=env,
                         capture_output=True, text=True, cwd=str(run_dir))
    if res.returncode != 0:
        sys.stderr.write(f"llm-judge failed (<3 judges) for {task.name}/{config_name}\n")
        return None
    return json.loads(res.stdout)


def evaluate_candidate(
    client: NRPClient,
    cfg: SearchCfg,
    cand_id: str,
    tasks: list[Task],
    judges: list[str],
    eval_root: Path = EVAL_ROOT,
    model: str | None = None,
    system_prompt_file: Path | None = None,
    stage: str | None = None,
    budgets=None,
    share: str | None = None,
) -> EvalResult:
    """Run a candidate over a set of tasks with one judge bucket and aggregate
    (spec §8.3): fitness = mean Grade score; dims = per-dimension means.
    Tasks run in a thread pool sized to the global concurrency cap — each
    runner/checker subprocess is internally sequential, so at most
    cfg.concurrency NRP completions are in flight at once (DECISIONS.md D6).

    With `budgets` + `share`, judge calls are spent per graded task (from the
    main thread) instead of per sweep: a sweep aborted mid-way has already
    banked its completed grades, and a retried sweep reuses them (§13) without
    double-counting."""
    roster = load_roster()
    model = model or roster.subject
    if system_prompt_file is None:
        system_prompt_file = eval_root / "prompts" / "candidates" / f"{cand_id}.md"
        if not system_prompt_file.exists():
            p = eval_root / "prompts" / "baselines" / f"{cand_id}.md"
            if p.exists():
                system_prompt_file = p
            else:
                found = list((eval_root / "prompts" / "candidates").glob(f"{cand_id}*.md"))
                if not found:
                    raise FileNotFoundError(f"no prompt file for {cand_id}")
                system_prompt_file = found[0]

    def _spend(grade: dict | None) -> None:
        if budgets is not None and share and grade is not None \
                and not grade.get("_reused"):
            budgets.spend_eval(share, len(grade.get("judges", [])))

    def _one(task: Task) -> dict | None:
        for attempt in (0, 1):  # one retry absorbs a transient task failure
            try:
                g = run_task(cfg, task, cand_id, model, system_prompt_file, judges,
                             eval_root=eval_root, stage=stage)
                if g is not None or attempt:
                    return g
            except Exception:
                if attempt:
                    raise
                time.sleep(10)
        return None

    workers = max(1, min(int(getattr(cfg, "concurrency", 4)), len(tasks)))
    if workers > 1 and len(tasks) > 1:
        from concurrent.futures import ThreadPoolExecutor

        with ThreadPoolExecutor(max_workers=workers) as ex:
            futures = [ex.submit(_one, t) for t in tasks]
            grades: list[dict | None] = []
            first_exc: Exception | None = None
            for fut in futures:
                try:
                    g = fut.result()
                    _spend(g)
                    grades.append(g)
                except Exception as e:  # noqa: BLE001 — re-raised below
                    grades.append(None)
                    if first_exc is None:
                        first_exc = e
        if first_exc is not None:
            # completed (and already-spent) runs are on disk; a retry reuses them
            raise first_exc
    else:
        grades = []
        for t in tasks:
            g = _one(t)
            _spend(g)
            grades.append(g)

    per_task: dict[str, dict] = {}
    dims_acc: dict[str, list[float]] = {}
    feedback: list[str] = []
    tags_counter: dict[str, int] = {}
    n_calls = 0

    for task, grade in zip(tasks, grades):
        if grade is None:
            continue
        per_task[task.name] = grade
        for k, v in grade["metrics"].items():
            dims_acc.setdefault(k, []).append(v)
        feedback.append(grade.get("notes", ""))
        for tag in grade.get("tags", []):
            tags_counter[tag] = tags_counter.get(tag, 0) + 1
        if not grade.get("_reused"):
            n_calls += len(grade.get("judges", []))

    dims = {k: sum(v) / len(v) for k, v in dims_acc.items()} if dims_acc else {}
    fitness = sum(dims.values()) / len(dims) if dims else 0.0

    # trait vector from this candidate's judge calls (spec §8.4)
    judge_calls: list[dict] = []
    for g in per_task.values():
        for j, d in (g.get("details") or {}).items():
            judge_calls.append({"model": j, "traits": d.get("traits", []),
                                "feedback": d.get("feedback", "")})
    trait_vector: dict[str, int] = {}
    for call in judge_calls:
        for label in call["traits"]:
            trait_vector[label] = trait_vector.get(label, 0) + 1

    return EvalResult(
        cand_id=cand_id,
        fitness=round(fitness, 4),
        dims={k: round(v, 4) for k, v in dims.items()},
        trait_vector=trait_vector,
        tags=sorted(tags_counter),
        feedback=[f for f in feedback if f],
        per_task=per_task,
        judge_calls=judge_calls,
        n_judge_calls=n_calls,
    )


def sweep_cost(n_tasks: int, n_judges: int) -> int:
    return n_tasks * n_judges


def probe_tasks(cfg: SearchCfg, eval_root: Path = EVAL_ROOT) -> list[Task]:
    from .corpus import load_all_tasks
    manifest = yaml.safe_load((eval_root / "corpus" / "manifest.yaml").read_text())
    names = set(manifest["splits"]["probe_24"])
    return [t for t in load_all_tasks(eval_root / "tasks") if t.name in names]


def heldout_tasks(cfg: SearchCfg, eval_root: Path = EVAL_ROOT) -> list[Task]:
    from .corpus import load_all_tasks
    manifest = yaml.safe_load((eval_root / "corpus" / "manifest.yaml").read_text())
    names = set(manifest["splits"]["heldout_single_30"]) | set(manifest["splits"]["heldout_multi_8"])
    return [t for t in load_all_tasks(eval_root / "tasks") if t.name in names]


def train_rest_tasks(cfg: SearchCfg, eval_root: Path = EVAL_ROOT) -> list[Task]:
    from .corpus import load_all_tasks
    manifest = yaml.safe_load((eval_root / "corpus" / "manifest.yaml").read_text())
    names = set(manifest["splits"]["train_rest"])
    return [t for t in load_all_tasks(eval_root / "tasks") if t.name in names]