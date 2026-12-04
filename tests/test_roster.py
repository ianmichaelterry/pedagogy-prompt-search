import pytest

from prompt_search.config import load_roster
from prompt_search.roster import ResolvedRoster, RosterError, check_constraints, resolve


class FakeClient:
    def __init__(self, available):
        self._available = set(available)

    def list_models(self):
        return sorted(self._available)


ALL = ["kimi", "qwen3", "gemma", "gpt-oss", "olmo",
       "minimax-m2", "deepseek-v4-flash"]


def test_constraints_hold_on_default_roster():
    r = load_roster()
    check_constraints(r, r.judge_ids())  # no raise


def test_constraint_catches_judge_sharing_subject_family():
    r = load_roster()
    # qwen3 (alibaba) is the subject; judges are the fixed four → fine.
    # A panel containing a qwen-family judge must fail:
    from prompt_search.config import RosterCfg
    bad = RosterCfg()
    bad.__dict__.update(r.__dict__)
    bad.families = dict(r.families)
    bad.families["qwen3-evil"] = "alibaba"
    with pytest.raises(RosterError):
        check_constraints(bad, r.judge_ids() + ["qwen3-evil"])


def test_constraint_catches_small_panel():
    r = load_roster()
    with pytest.raises(RosterError):
        check_constraints(r, r.judge_ids()[:2])


def test_resolve_all_available():
    r = load_roster()
    rr = resolve(r, FakeClient(ALL))
    assert rr.subject == "qwen3"
    assert rr.user_sim == "gpt-oss"
    assert sorted(rr.judges) == sorted(["deepseek-v4-flash", "gpt-oss",
                                        "minimax-m2", "kimi"])
    assert rr.substitutions == []
    assert set(rr.buckets["judge-a"]) == {"deepseek-v4-flash", "gpt-oss", "minimax-m2"}
    assert set(rr.buckets["judge-b"]) == {"gpt-oss", "kimi", "minimax-m2"}
    assert set(rr.buckets["judge-c"]) == {"minimax-m2", "kimi", "deepseek-v4-flash"}


def test_resolve_substitutes_missing_judge():
    r = load_roster()
    rr = resolve(r, FakeClient([m for m in ALL if m != "kimi"]))
    assert "kimi" not in rr.judges
    assert len(rr.judges) == 4
    assert any(s["original"] == "kimi" for s in rr.substitutions)
    # family-disjointness preserved: gpt-oss (openai) is disjoint from qwen3
    assert r.family("gpt-oss") != r.family("qwen3")
    assert "gemma" not in rr.judges
    # buckets still 3 judges each
    for name, members in rr.buckets.items():
        assert len(members) == 3


def test_resolve_aborts_on_missing_subject():
    r = load_roster()
    with pytest.raises(RosterError, match="subject"):
        resolve(r, FakeClient([m for m in ALL if m != "qwen3"]))


def test_resolve_falls_back_user_sim():
    r = load_roster()
    rr = resolve(r, FakeClient([m for m in ALL if m != "gpt-oss"]))
    assert rr.user_sim == "olmo"
    assert any(s["role"] == "user_sim" for s in rr.substitutions)


def test_resolve_never_substitutes_subject_family_judge():
    r = load_roster()
    # drop two judges: substitutes must not share the subject family
    rr = resolve(r, FakeClient([m for m in ALL if m not in ("kimi", "gemma")]))
    for j in rr.judges:
        assert r.family(j) != r.family("qwen3")