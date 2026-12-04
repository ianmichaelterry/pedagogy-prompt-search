import json

from prompt_search import sitegen


def test_failed_attempt_then_success_is_one_ok_logical_call(tmp_path, monkeypatch):
    state = tmp_path / "state"
    state.mkdir()
    run_dir = tmp_path / "runs" / "task" / "cand-0001" / "qwen3" / "20261203-010101"
    ctx = {"run_dir": str(run_dir), "config": "cand-0001", "task": "task"}
    records = [
        {"call_id": "gen-retry", "role_tag": "gen", "model": "qwen3",
         "ok": False, "attempt": 0, "error": "timeout", "context": ctx},
        {"call_id": "gen-retry", "role_tag": "gen", "model": "qwen3",
         "ok": True, "attempt": 1, "latency": 1.2, "context": ctx},
    ]
    (state / "calls.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in records))
    monkeypatch.setattr(sitegen, "STATE_DIR", state)

    calls = sitegen._CallIndex()
    calls.scan()

    assert len(calls.order) == 1
    assert calls.by_id["gen-retry"]["ok"] is True
    assert calls.by_role["gen"] == ["gen-retry"]
    assert calls.by_config["cand-0001"] == ["gen-retry"]
    assert calls.by_run[str(run_dir.resolve())] == ["gen-retry"]
    assert len(calls.failures["gen-retry"]) == 1
    assert calls.by_id["gen-retry"]["_seq"] == 1