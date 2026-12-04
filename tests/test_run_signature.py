import json

from prompt_search.config import SearchCfg
from prompt_search.corpus import Task
from prompt_search.evaluate import (find_resumable_run, find_reusable_grade,
                                    make_run_spec, read_run_spec,
                                    run_spec_matches)


def _task() -> Task:
    return Task(
        name="cw-example-task-01",
        role="student-undergrad",
        category="coursework",
        stakes="low",
        depth="single-turn",
        probes=["usefulness"],
        intent="test",
        prompt="Explain photosynthesis",
        persona_name="Ada",
    )


def _world(tmp_path, prompt_text="Hello {{USER_NAME}} on {{CURRENT_DATE}}"):
    eval_root = tmp_path / "pedagogy"
    (eval_root / "corpus").mkdir(parents=True)
    (eval_root / "corpus" / "manifest.yaml").write_text("splits: {}\n")
    (eval_root / "rubric.yaml").write_text("dimensions: []\n")
    prompt = tmp_path / "prompt.md"
    prompt.write_text(prompt_text)
    return eval_root, prompt


def test_grade_reuse_requires_same_prompt_and_requested_panel(tmp_path):
    cfg = SearchCfg()
    task = _task()
    eval_root, prompt = _world(tmp_path)
    judges = ["deepseek-v4-flash", "gpt-oss", "minimax-m2", "kimi"]
    expected = make_run_spec(cfg, task, "final-cand-0001", "qwen3",
                             prompt, judges, eval_root=eval_root)

    run_dir = eval_root / "runs" / task.name / "final-cand-0001" / "qwen3" / "20261203-010101"
    (run_dir / "grade").mkdir(parents=True)
    (run_dir / "output.txt").write_text("answer")
    (run_dir / "run_spec.json").write_text(json.dumps(expected))
    grade = {"score": 1.0, "judges": judges}
    (run_dir / "grade" / "grade.json").write_text(json.dumps(grade))

    assert find_reusable_grade(eval_root, task, "final-cand-0001", "qwen3",
                               expected) == (run_dir, grade)

    changed_panel = dict(expected, judges=judges[:3])
    assert find_reusable_grade(eval_root, task, "final-cand-0001", "qwen3",
                               changed_panel) is None

    prompt.write_text("a changed prompt for {{USER_NAME}}")
    changed_prompt = make_run_spec(cfg, task, "final-cand-0001", "qwen3",
                                   prompt, judges, eval_root=eval_root)
    assert find_reusable_grade(eval_root, task, "final-cand-0001", "qwen3",
                               changed_prompt) is None


def test_legacy_run_infers_requested_panel_from_call_context(tmp_path):
    cfg = SearchCfg()
    task = _task()
    eval_root, prompt = _world(tmp_path)
    judges = ["deepseek-v4-flash", "gpt-oss", "minimax-m2", "kimi"]
    expected = make_run_spec(cfg, task, "final-basic-v1.4", "qwen3",
                             prompt, judges, eval_root=eval_root)

    run_dir = eval_root / "runs" / task.name / "final-basic-v1.4" / "qwen3" / "20261201-010101"
    (run_dir / "grade").mkdir(parents=True)
    (run_dir / "output.txt").write_text("answer")
    rendered = "Hello Ada on 2026-11-18"
    (run_dir / "system_prompt.txt").write_text(rendered)
    legacy_grade = {"score": 0.8, "judges": judges}
    (run_dir / "grade" / "grade.json").write_text(json.dumps(legacy_grade))
    call = {"call_id": "judge-old", "context": {
        "task": task.name, "config": "final-basic-v1.4", "model": "qwen3",
        "judges": ",".join(["deepseek-v4-flash", "gemma", "gpt-oss",
                             "minimax-m2", "kimi"]),
    }}
    (run_dir / "grade" / "judge_calls_full.jsonl").write_text(json.dumps(call) + "\n")

    spec = read_run_spec(run_dir)
    assert spec["judges"][-1] == "kimi" and "gemma" in spec["judges"]
    # The old grade's observed judges happen to equal the new four, but its
    # requested panel was the retired five: still not reusable.
    assert run_spec_matches(spec, expected, legacy_grade) is False
    assert find_reusable_grade(eval_root, task, "final-basic-v1.4", "qwen3",
                               expected) is None


def test_interrupted_compatible_run_is_resumed_not_regenerated(tmp_path):
    cfg = SearchCfg()
    task = _task()
    eval_root, prompt = _world(tmp_path)
    judges = ["deepseek-v4-flash", "gpt-oss", "minimax-m2", "kimi"]
    expected = make_run_spec(cfg, task, "final-cand-0001", "qwen3",
                             prompt, judges, eval_root=eval_root)
    run_root = eval_root / "runs" / task.name / "final-cand-0001" / "qwen3"
    interrupted = run_root / "20261203-010101"
    interrupted.mkdir(parents=True)
    (interrupted / "output.txt").write_text("answer")
    (interrupted / "run_spec.json").write_text(json.dumps(expected))

    assert find_resumable_run(eval_root, task, "final-cand-0001", "qwen3",
                              expected) == interrupted

    # Grade means it is complete and belongs in the reusable path instead.
    (interrupted / "grade").mkdir()
    (interrupted / "grade" / "grade.json").write_text(
        json.dumps({"score": 1.0, "judges": judges}))
    assert find_resumable_run(eval_root, task, "final-cand-0001", "qwen3",
                              expected) is None

    # A different prompt is never resumed.
    old = run_root / "20261202-010101"
    old.mkdir()
    (old / "output.txt").write_text("old answer")
    (old / "run_spec.json").write_text(
        json.dumps(dict(expected, system_prompt_sha256="0" * 64)))
    assert find_resumable_run(eval_root, task, "final-cand-0001", "qwen3",
                              expected) is None