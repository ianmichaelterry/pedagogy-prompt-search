# Candidate evaluation driver (spec §3.3, §10.0): writes prompt + config,
# runs the smevals-suite runner/checker scripts per the documented contract,
# parses grades + judge-call logs into the budget ledger.
#
# Local mode (default) executes evals/pedagogy/runners/run-llm and
# evals/pedagogy/checkers/{transcript-lint,llm-judge} via subprocess with the
# smevals env contract, writing the same runs/ layout the CLI would;
# SMEVALS_BIN selects the external `smevals` CLI instead (see DECISIONS.md D1).
from __future__ import annotations

import hashlib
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
TIER_B_COST = 152   # 38 held-out tasks × 4 current-panel judges (D13)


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


def _render_system_prompt(text: str, cfg: SearchCfg, task: Task) -> str:
    """Mirror runners/run-llm's template rendering for run signatures."""
    return (
        text.replace("{{CURRENT_DATE}}", cfg.fixture_date)
        .replace("{{CURRENT_WEEKDAY}}", cfg.fixture_weekday)
        .replace("{{USER_NAME}}", task.persona_name or "friend")
    )


def make_run_spec(cfg: SearchCfg, task: Task, config_name: str, model: str,
                  system_prompt_file: Path, judges: list[str],
                  stage: str | None = None,
                  eval_root: Path = EVAL_ROOT) -> dict:
    """Compatibility signature for one task evaluation.

    A completed grade is reusable only when it was produced for the same
    rendered prompt, subject, and requested judge set. This prevents a panel
    change (D13) or a regenerated baseline from silently reusing stale final
    artifacts merely because the config name is unchanged.
    """
    rendered = _render_system_prompt(Path(system_prompt_file).read_text(), cfg, task)
    rubric = Path(eval_root) / "rubric.yaml"
    user_sim = os.environ.get("NRP_USERSIM_MODEL")
    if not user_sim:
        try:
            user_sim = load_roster().user_sim
        except Exception:  # noqa: BLE001 — signature must still be writable
            user_sim = None
    return {
        "version": 1,
        "task": task.name,
        "config": config_name,
        "model": model,
        "stage": stage,
        "judges": list(dict.fromkeys(judges)),
        "system_prompt_sha256": hashlib.sha256(rendered.encode()).hexdigest(),
        "user_sim": user_sim,
        "fixture_date": cfg.fixture_date,
        "fixture_weekday": cfg.fixture_weekday,
        "rubric_sha256": hashlib.sha256(rubric.read_bytes()).hexdigest()
        if rubric.exists() else None,
    }


def read_run_spec(run_dir: Path) -> dict:
    """Load a run signature, inferring it for pre-signature artifacts.

    Older run dirs have no run_spec.json. Their judge calls carry the full
    requested panel in context.judges, and the runner persisted the rendered
    system prompt, so we can classify them without inventing metadata.
    """
    run_dir = Path(run_dir)
    spec: dict = {}
    p = run_dir / "run_spec.json"
    if p.exists():
        try:
            loaded = json.loads(p.read_text())
            if isinstance(loaded, dict):
                spec.update(loaded)
        except Exception:  # noqa: BLE001 — fall through to inference
            pass
    if not spec.get("system_prompt_sha256"):
        sp = run_dir / "system_prompt.txt"
        if sp.exists():
            spec["system_prompt_sha256"] = hashlib.sha256(sp.read_bytes()).hexdigest()
    if not spec.get("judges"):
        for log_name in (Path("grade") / "judge_calls_full.jsonl",
                         Path("call_log.jsonl")):
            log = run_dir / log_name
            if not log.exists():
                continue
            found = False
            try:
                with log.open() as f:
                    for line in f:
                        if not line.strip():
                            continue
                        rec = json.loads(line)
                        ctx = rec.get("context") or {}
                        requested = ctx.get("judges")
                        if requested:
                            spec["judges"] = [j.strip() for j in str(requested).split(",")
                                              if j.strip()]
                            for key in ("task", "config", "model"):
                                if ctx.get(key):
                                    spec.setdefault(key, ctx[key])
                            found = True
                            break
            except Exception:  # noqa: BLE001 — try the next artifact
                pass
            if found:
                break
    return spec


def run_spec_matches(spec: dict, expected: dict, grade: dict,
                     ignore_judges: bool = False) -> bool:
    """True when an existing graded run is compatible with `expected`.

    `ignore_judges` is for resuming a search method's own incumbent: that
    operation must reuse the candidate's banked Tier A grades even though the
    process-local bucket rotation restarted. Final/probe reuse stays strict.
    """
    for key in ("task", "config", "model"):
        want = expected.get(key)
        got = spec.get(key)
        if want and got and str(got) != str(want):
            return False
    want_prompt = expected.get("system_prompt_sha256")
    if not want_prompt or spec.get("system_prompt_sha256") != want_prompt:
        return False
    if not ignore_judges:
        expected_judges = list(expected.get("judges") or [])
        stored_judges = spec.get("judges")
        if stored_judges is None:
            # Last-resort legacy fallback: the judges that actually scored.
            stored_judges = grade.get("judges") or []
        if set(stored_judges) != set(expected_judges):
            return False
        if len(stored_judges) != len(expected_judges):
            return False
    want_user_sim = expected.get("user_sim")
    got_user_sim = spec.get("user_sim")
    if want_user_sim and got_user_sim and want_user_sim != got_user_sim:
        return False
    return True


def find_reusable_grade(eval_root: Path, task: Task, config_name: str,
                        model: str, expected: dict,
                        ignore_judges: bool = False) -> tuple[Path, dict] | None:
    """Newest grade under this task/config/model compatible with `expected`."""
    run_root = Path(eval_root) / "runs" / task.name / config_name / model
    if not run_root.exists():
        return None
    for run_dir in sorted((p for p in run_root.iterdir() if p.is_dir()),
                          key=lambda p: p.name, reverse=True):
        grade_path = run_dir / "grade" / "grade.json"
        if not (run_dir / "output.txt").exists() or not grade_path.exists():
            continue
        try:
            grade = json.loads(grade_path.read_text())
        except Exception:  # noqa: BLE001 — ignore a torn grade and keep looking
            continue
        if run_spec_matches(read_run_spec(run_dir), expected, grade,
                            ignore_judges=ignore_judges):
            return run_dir, grade
    return None


def find_resumable_run(eval_root: Path, task: Task, config_name: str,
                       model: str, expected: dict) -> Path | None:
    """Newest compatible interrupted run (output, but no completed grade).

    Retrying a task after a runner/checker interruption must continue in the
    same directory; otherwise every retry buys the subject completion again.
    Incompatible old panels/prompts are never resumed.
    """
    run_root = Path(eval_root) / "runs" / task.name / config_name / model
    if not run_root.exists():
        return None
    for run_dir in sorted((p for p in run_root.iterdir() if p.is_dir()),
                          key=lambda p: p.name, reverse=True):
        if not (run_dir / "output.txt").exists():
            continue
        if (run_dir / "grade" / "grade.json").exists():
            continue
        if run_spec_matches(read_run_spec(run_dir), expected, {}):
            return run_dir
    return None


def has_reusable_runs(cfg: SearchCfg, tasks: list[Task], config_name: str,
                      model: str, system_prompt_file: Path,
                      judges: list[str], eval_root: Path = EVAL_ROOT) -> bool:
    """True only if every task has a compatible banked grade."""
    for task in tasks:
        expected = make_run_spec(cfg, task, config_name, model,
                                 system_prompt_file, judges, eval_root=eval_root)
        if find_reusable_grade(eval_root, task, config_name, model, expected) is None:
            return False
    return True


def run_task(cfg: SearchCfg, task: Task, config_name: str, model: str,
             system_prompt_file: Path, judges: list[str],
             eval_root: Path = EVAL_ROOT, use_cli: bool | None = None,
             stage: str | None = None) -> dict | None:
    """Run one task under one config and grade it with the given judge bucket.

    Resumable by compatibility signature (spec §13 as amended by D13): only a
    grade for the same task, subject, rendered prompt, and requested judge
    panel is reused. A panel or prompt change writes a fresh run dir, leaving
    the old artifacts and grades intact for audit/site generation.
    """
    run_root = eval_root / "runs" / task.name / config_name / model
    expected = make_run_spec(cfg, task, config_name, model, system_prompt_file,
                             judges, stage=stage, eval_root=eval_root)
    reusable = find_reusable_grade(eval_root, task, config_name, model, expected)
    if reusable is not None:
        _, grade = reusable
        grade["_reused"] = True
        return grade

    # A retry after the runner completed but the checker/grader was
    # interrupted must reuse the existing output; re-running the runner would
    # buy a second subject completion for the same task (spec §13).
    resumable = find_resumable_run(eval_root, task, config_name, model, expected)
    have_output = resumable is not None
    if resumable is not None:
        run_dir = resumable
        (run_dir / "run_spec.json").write_text(json.dumps(expected, indent=2))
    else:
        ts = datetime.now().strftime("%Y%m%d-%H%M%S")
        run_dir = run_root / ts
        suffix = 0
        while run_dir.exists():
            suffix += 1
            run_dir = run_root / f"{ts}-{suffix}"
        run_dir.mkdir(parents=True, exist_ok=True)
        (run_dir / "run_spec.json").write_text(json.dumps(expected, indent=2))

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
    if not have_output:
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
    reuse_graded: bool = False,
) -> EvalResult:
    """Run a candidate over a set of tasks with one judge bucket and aggregate
    (spec §8.3): fitness = mean Grade score; dims = per-dimension means.
    Tasks run in a thread pool sized to the global concurrency cap — each
    runner/checker subprocess is internally sequential, so at most
    cfg.concurrency NRP completions are in flight at once (DECISIONS.md D6).

    With `budgets` + `share`, judge calls are spent per graded task (from the
    main thread) instead of per sweep: a sweep aborted mid-way has already
    banked its completed grades, and a retried sweep reuses them (§13) without
    double-counting.

    `reuse_graded` is a read-only resume mode: it loads this candidate's
    already-banked grades (prompt/model/task match, any historical Tier A
    bucket) and makes no NRP calls. It is used when a search method resumes
    its persisted incumbent after the process-local bucket rotation reset."""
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
        if reuse_graded:
            expected = make_run_spec(cfg, task, cand_id, model,
                                     system_prompt_file, judges, stage=stage,
                                     eval_root=eval_root)
            found = find_reusable_grade(eval_root, task, cand_id, model,
                                        expected, ignore_judges=True)
            if found is None:
                return None
            grade = found[1]
            grade["_reused"] = True
            return grade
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