import random

import pytest

from prompt_search.archive import Archive, EliteRecord


def trait_vec(d: dict) -> dict:
    return d


def test_niche_key_top_labels_excluding_universal():
    a = Archive()
    a.note_candidate({"rubric_surfacing": 5, "answer_forward": 3, "over_hedging": 1})
    a.note_candidate({"rubric_surfacing": 4, "gatekeeping": 2})
    universal = a.universal_labels()
    # rubric_surfacing appears in 2/2 candidates → universal at >80%? 2 > 0.8*2 → yes
    assert "rubric_surfacing" in universal
    key = Archive.niche_key({"rubric_surfacing": 5, "answer_forward": 3}, universal)
    assert key == ("answer_forward",)


def test_niche_key_ties_lexicographic():
    key = Archive.niche_key({"b": 2, "a": 2, "c": 5}, set())
    assert key == ("c", "a")


def test_niche_key_respects_max_traits():
    key = Archive.niche_key({"a": 3, "b": 2, "c": 1}, set(), max_traits=2)
    assert len(key) == 2


def test_insert_and_elite_replacement():
    a = Archive()
    a.note_candidate({"x": 2, "y": 1})
    r1 = EliteRecord("cand-0001", "p1", 0.50, {"x": 2, "y": 1})
    assert a.insert(r1, set()) == "inserted"
    r2 = EliteRecord("cand-0002", "p2", 0.40, {"x": 2, "y": 1})
    assert a.insert(r2, set()) == "rejected"
    r3 = EliteRecord("cand-0003", "p3", 0.60, {"x": 2, "y": 1})
    assert a.insert(r3, set()) == "elite_replaced"
    assert a.niches["x|y"].cand_id == "cand-0003"


def test_insert_ties_keep_incumbent():
    a = Archive()
    a.note_candidate({"x": 1})
    a.insert(EliteRecord("c1", "p", 0.5, {"x": 1}), set())
    assert a.insert(EliteRecord("c2", "p", 0.5, {"x": 1}), set()) == "rejected"


def test_occupancy_map_symmetric():
    a = Archive()
    a.note_candidate({"x": 1, "y": 1})
    a.note_candidate({"x": 1, "z": 1})
    a.insert(EliteRecord("c1", "p", 0.4, {"x": 1, "y": 1}), set())
    a.insert(EliteRecord("c2", "p", 0.5, {"x": 1, "z": 1}), set())
    grid = a.occupancy_map()
    labels = a.occupancy_labels()
    assert labels == ["x", "y", "z"]
    i, j = labels.index("x"), labels.index("y")
    assert grid[i][j].cand_id == "c1"
    assert grid[j][i] is None  # lower triangle empty


def test_empty_niche_candidates():
    a = Archive()
    a.note_candidate({"x": 1, "y": 1})
    a.note_candidate({"x": 1, "z": 1})
    a.insert(EliteRecord("c1", "p", 0.4, {"x": 1, "y": 1}), set())
    pairs = a.empty_niche_candidates()
    assert ("x", "z") in pairs
    assert ("x", "y") not in pairs


def test_select_parent_niche_targets_empty_with_prob():
    a = Archive()
    a.note_candidate({"x": 1, "y": 1})
    a.insert(EliteRecord("c1", "p", 0.4, {"x": 1, "y": 1}), set())
    a.note_candidate({"x": 1, "z": 1})
    rng = random.Random(0)
    targeted = sum(
        1 for _ in range(200)
        if a.select_parent_niche(rng, 0.3) is not None
        and a.key_of_niche(a.select_parent_niche(rng, 0.3)) not in a.niches
    )
    # probabilistic: with prob 0.3 empty-niche targeting must happen sometimes
    assert targeted > 0


def test_archive_persistence_roundtrip(tmp_path):
    a = Archive()
    a.note_candidate({"x": 1, "y": 1})
    a.insert(EliteRecord("c1", "p", 0.4, {"x": 1, "y": 1}, ["note"]), set())
    p = tmp_path / "archive.json"
    a.save(p)
    b = Archive.load(p)
    assert b.niches["x|y"].cand_id == "c1"
    assert b.observed_traits["x"] == 1


def test_trait_aggregation_from_judge_calls():
    a = Archive()
    calls = [
        {"model": "glm-5", "traits": ["rubric_surfacing", "answer_forward"]},
        {"model": "kimi", "traits": ["rubric_surfacing"]},
        {"model": "gemma", "traits": ["over_hedging"]},
    ]
    vec = Archive.aggregate_traits(calls)
    assert vec == {"rubric_surfacing": 2, "answer_forward": 1, "over_hedging": 1}


def test_majority_traits_needs_two_judges():
    calls = [
        {"model": "a", "traits": ["x", "shared"]},
        {"model": "b", "traits": ["shared"]},
        {"model": "c", "traits": ["y"]},
    ]
    assert Archive.majority_traits(calls) == ["shared"]


def test_elite_record_feedback_default():
    r = EliteRecord("c", "p", 0.1, {})
    assert r.feedback == []