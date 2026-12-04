import json
import random

from prompt_search.budget import Budgets
from prompt_search.config import load_search
from prompt_search.evaluate import EvalResult
from prompt_search.methods import independent
from prompt_search.methods.base import SearchContext
from prompt_search.nrp import NRPClient


def test_resume_uses_newest_unfinished_candidate(tmp_path, monkeypatch):
    """A restart must finish the in-flight candidate, not mint a new id."""
    prompts = tmp_path / "prompts" / "candidates"
    prompts.mkdir(parents=True)
    for n in (1, 2, 3):
        (prompts / f"cand-{n:04d}.md").write_text(f"prompt {n}\n")

    monkeypatch.setattr(independent, "EVAL_ROOT", tmp_path)
    history = tmp_path / "history.jsonl"
    history.write_text(json.dumps({
        "cand_id": "cand-0001", "method": "independent",
        "decision": "evaluated",
    }) + "\n")

    cfg = load_search()
    cfg.methods.candidates_target = 2  # one already evaluated → one to resume
    budgets = Budgets(eval_total=100, gen_total=100)
    budgets.allocate("method-a", 100)
    ctx = SearchContext(
        cfg=cfg,
        client=NRPClient(base_url="http://127.0.0.1:1", api_key="test"),
        budgets=budgets,
        rng=random.Random(42),
        history_path=history,
        counter=3,
    )
    ctx.save_state = lambda: None

    def fail_generate(*args, **kwargs):
        raise AssertionError("resume regenerated a candidate instead of reusing it")

    seen = []

    def fake_run_tier_a(ctx, cand_id, share):
        seen.append((cand_id, ctx.bucket_ix))
        return EvalResult(
            cand_id=cand_id, fitness=0.5, dims={"d1_usefulness": 0.5},
            trait_vector={}, tags=[], feedback=[], per_task={},
            judge_calls=[], n_judge_calls=0,
        )

    monkeypatch.setattr(independent, "generate_one", fail_generate)
    monkeypatch.setattr(independent, "run_tier_a", fake_run_tier_a)

    records = independent.run(ctx, "method-a")

    assert [r["cand_id"] for r in records] == ["cand-0003"]
    assert seen == [("cand-0003", 2)]  # candidate 3 → judge-c
    assert not (prompts / "cand-0004.md").exists()
    assert budgets.get_share("method-a").closed