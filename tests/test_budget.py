import json

import pytest

from prompt_search.budget import BudgetExhausted, Budgets


def test_enforce_allows_full_sweep():
    b = Budgets(eval_total=21000, gen_total=4000)
    b.allocate("method-a", 5500)
    b.enforce("method-a", 72)  # no raise
    assert b.get_share("method-a").closed is False


def test_enforce_terminates_on_exhaustion():
    b = Budgets(eval_total=21000, gen_total=4000)
    b.allocate("method-b", 5500)
    b.spend_eval("method-b", 5460)
    with pytest.raises(BudgetExhausted):
        b.enforce("method-b", 72)
    assert b.get_share("method-b").closed is True


def test_spend_over_budget_raises():
    b = Budgets(eval_total=100, gen_total=50)
    b.allocate("x", 10)
    b.spend_eval("x", 10)
    with pytest.raises(BudgetExhausted):
        b.spend_eval("x", 1)


def test_persistence_roundtrip(tmp_path):
    b = Budgets(eval_total=21000, gen_total=4000)
    b.allocate("method-c", 5500)
    b.spend_eval("method-c", 144)
    b.spend_gen("method-c", 3)
    b.record_substitution("judge", "kimi", "gpt-oss", "missing from /v1/models")
    p = tmp_path / "ledger.json"
    b.save(p)
    b2 = Budgets.load(p)
    assert b2.eval_total == 21000
    assert b2.shares["method-c"].spent == 144
    assert b2.shares["method-c"].gen_spent == 3
    assert b2.substitutions[0]["substitute"] == "gpt-oss"


def test_ledger_load_missing_is_zeroed():
    b = Budgets.load("/nonexistent/ledger.json")
    assert b.eval_total == 0


def test_reconcile_never_undercounts():
    b = Budgets(eval_total=1000, gen_total=100)
    b.allocate("qd", 100)
    b.spend_eval("qd", 50)
    b.reconcile("qd", counted_eval=60, counted_gen=2)  # walks of runs/ found more
    assert b.get_share("qd").spent == 60
    b.reconcile("qd", counted_eval=40, counted_gen=0)  # never undercount
    assert b.get_share("qd").spent == 60


def test_close_records_termination_reason():
    b = Budgets(eval_total=10, gen_total=10)
    b.close("method-a", "completed 60 candidates")
    assert b.get_share("method-a").closed
    assert b.phases["terminations"]["method-a"] == "completed 60 candidates"


def test_to_dict_json_serializable():
    b = Budgets(eval_total=21, gen_total=4)
    d = b.to_dict()
    json.dumps(d)  # no raise
    assert d["eval_spent"] == 0