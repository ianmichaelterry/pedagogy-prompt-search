from prompt_search.archive import Archive


CALLS = [
    {"model": "deepseek-v4-flash", "traits": ["rubric_surfacing", "answer_forward"]},
    {"model": "glm-5", "traits": ["rubric_surfacing", "over_hedging"]},
    {"model": "minimax-m2", "traits": ["answer_forward"]},
    {"model": "kimi", "traits": ["gatekeeping"]},
    {"model": "gemma", "traits": ["rubric_surfacing"]},
]


def test_aggregate_traits_counts_across_all_judge_calls():
    vec = Archive.aggregate_traits(CALLS)
    assert vec["rubric_surfacing"] == 3
    assert vec["answer_forward"] == 2
    assert vec["over_hedging"] == 1
    assert vec["gatekeeping"] == 1


def test_majority_tags_are_presence_only():
    # tags = labels emitted by >=2 judges in ONE run
    per_run = [CALLS[:3]]  # judges deepseek, glm, minimax
    merged = [c for run in per_run for c in run]
    tags = Archive.majority_traits(merged)
    assert "rubric_surfacing" in tags  # two judges emitted it
    assert "answer_forward" in tags
    assert "over_hedging" not in tags  # one judge only


def test_universal_label_exclusion_from_niche():
    a = Archive()
    # 4 candidates; "responsive" in all 4 (>80% → universal), "unique_trait"
    # in only 3 of 4 (75% → not universal)
    vecs = [{"responsive": 9, "unique_trait": 1},
            {"responsive": 8, "unique_trait": 1},
            {"responsive": 7, "unique_trait": 1},
            {"responsive": 6, "other": 1}]
    for v in vecs:
        a.note_candidate(v)
    universal = a.universal_labels()
    assert "responsive" in universal
    assert "unique_trait" not in universal
    key = Archive.niche_key({"responsive": 9, "unique_trait": 1, "other": 1}, universal)
    assert "responsive" not in key


def test_universal_threshold_strictly_greater():
    a = Archive()
    a.note_candidate({"x": 1})
    # 1/1 = 100% > 80% → universal
    assert "x" in a.universal_labels()


def test_trait_pair_niche_formation():
    a = Archive()
    a.note_candidate({"p": 5, "q": 3})
    a.note_candidate({"p": 5, "r": 3})
    key = Archive.key_of_niche(Archive.niche_key({"p": 5, "q": 3}, set()))
    assert key == "p|q"
    assert a.niche_of_key("p|q") == frozenset({"p", "q"})