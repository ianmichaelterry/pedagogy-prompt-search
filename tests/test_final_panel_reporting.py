import json

from prompt_search import report
from prompt_search.config import SearchCfg
from prompt_search.corpus import Task
from prompt_search.evaluate import make_run_spec


def test_report_excludes_retired_panel_and_old_prompt_runs(tmp_path, monkeypatch):
    eval_root = tmp_path / "pedagogy"
    (eval_root / "tasks").mkdir(parents=True)
    (eval_root / "rubric.yaml").write_text("dimensions: []\n")
    prompt_dir = eval_root / "prompts" / "candidates"
    prompt_dir.mkdir(parents=True)
    prompt = prompt_dir / "final-cand-0001.md"
    prompt.write_text("Hello {{USER_NAME}}")

    task = Task(name="cw-example-task-01", role="student-undergrad",
                category="coursework", stakes="low", depth="single-turn",
                probes=["usefulness"], intent="test",
                prompt="Explain photosynthesis", persona_name="Ada")
    monkeypatch.setattr(report, "EVAL_ROOT", eval_root)
    monkeypatch.setattr("prompt_search.corpus.load_all_tasks", lambda _p: [task])

    cfg = SearchCfg()
    task_dir = eval_root / "runs" / task.name / "final-cand-0001" / "qwen3"

    old = task_dir / "20261201-010101"
    (old / "grade").mkdir(parents=True)
    old_spec = make_run_spec(cfg, task, "final-cand-0001", "qwen3", prompt,
                             ["deepseek-v4-flash", "gemma", "gpt-oss",
                              "minimax-m2", "kimi"], eval_root=eval_root)
    (old / "run_spec.json").write_text(json.dumps(old_spec))
    (old / "grade" / "grade.json").write_text(json.dumps({
        "score": 0.1, "metrics": {}, "judges": old_spec["judges"]}))

    current = task_dir / "20261203-010101"
    (current / "grade").mkdir(parents=True)
    cur_spec = make_run_spec(cfg, task, "final-cand-0001", "qwen3", prompt,
                             ["deepseek-v4-flash", "gpt-oss",
                              "minimax-m2", "kimi"], eval_root=eval_root)
    (current / "run_spec.json").write_text(json.dumps(cur_spec))
    (current / "grade" / "grade.json").write_text(json.dumps({
        "score": 1.0, "metrics": {}, "judges": cur_spec["judges"]}))

    assert report.heldout_grades() == {
        "final-cand-0001": {"score": 1.0, "n": 1,
                            "metrics": {k: 0 for k in report.DIM_NAMES}}
    }