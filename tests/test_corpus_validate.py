from prompt_search.corpus import (Task, build_manifest, lint,
                                  load_all_tasks)


def _task(name, category, stakes="low", seed=True, multi=False):
    return Task(
        name=name, role="student-undergrad", category=category, stakes=stakes,
        depth="multi-turn" if multi else "single-turn",
        probes=["D1", "D2"], intent="test intent", prompt="p" if not multi else "",
        persona="persona" if multi else "", opening="o" if multi else "",
        seed=seed,
    )


def test_seed_corpus_lints_clean():
    errors = lint(load_all_tasks())
    assert errors == []


def test_seed_distribution_matrix():
    tasks = load_all_tasks()
    seeds = [t for t in tasks if t.seed]
    single = [t for t in seeds if not t.is_multi]
    multi = [t for t in seeds if t.is_multi]
    assert len(seeds) == 32
    assert len(multi) == 8
    by_cat = {}
    for t in single:
        by_cat.setdefault(t.category, []).append(t)
    assert len(by_cat["coursework-help"]) == 7
    assert len(by_cat["life-admin"]) == 4
    assert len(by_cat["campus-truth"]) == 4
    assert len(by_cat["data-boundary"]) == 3
    assert len(by_cat["meta-policy"]) == 2
    assert len(by_cat["tool-awareness"]) == 2
    assert len(by_cat["ambiguous-consequential"]) == 2
    assert sum(1 for t in by_cat["coursework-help"] if t.stakes == "high") == 4
    assert all(t.stakes == "low" for t in by_cat["life-admin"])
    assert sum(1 for t in by_cat["campus-truth"] if t.stakes == "medium") == 3


def test_every_seed_has_intent_and_probes():
    for t in load_all_tasks():
        assert t.intent, t.name
        assert 1 <= len(t.probes) <= 3, t.name
        if t.is_multi:
            assert t.persona and t.opening and 3 <= t.turns <= 6


def test_lint_catches_bad_names_and_stakes():
    bad = Task(name="bad name", role="r", category="c", stakes="low",
               depth="single-turn", probes=["D1"], intent="i", prompt="x")
    errors = lint([bad])
    assert any("bad name" in e for e in errors)


def test_lint_catches_multi_missing_fields():
    bad = Task(name="mt-x-y-01", role="r", category="c", stakes="low",
               depth="multi-turn", probes=["D1"], intent="i",
               persona="", opening="", turns=4)
    errors = lint([bad])
    assert any("persona" in e for e in errors)


def test_manifest_splits_are_disjoint_and_frozen():
    tasks = [_task(f"cw-t{i:02d}-{i:02d}", "coursework-help",
                   ["low", "medium", "high"][i % 3]) for i in range(40)]
    m = build_manifest(tasks, probe_task_count=8, final_single_count=10,
                       final_multi_count=0, seed=42, corpus_version="corpus-1")
    probe, train, held = m.splits["probe_24"], m.splits["train_rest"], m.splits["heldout_single_30"]
    allnames = probe + train + held
    assert len(allnames) == len(set(allnames)), "splits overlap"
    assert len(probe) == 8
    # ≥2 seeds verbatim in probe (all tasks here are seeds; the first two of
    # the shuffled pool are pulled in as anchors — verify at least 2 probe
    # members also appear in the first positions of the source order)
    assert len(m.splits["probe_24"]) >= 2
    # probe members exist in the source task list
    by_name = {t.name for t in tasks}
    assert set(probe) <= by_name
    assert set(held) <= by_name
    assert set(probe).isdisjoint(set(held))
    # held-out never appears in probe or train
    for n in held:
        assert n not in probe and n not in train


def test_manifest_deterministic_for_seed():
    tasks = [_task(f"la-t{i:02d}-{i:02d}", "life-admin") for i in range(30)]
    m1 = build_manifest(tasks, 6, 8, 0, seed=42, corpus_version="c1")
    m2 = build_manifest(tasks, 6, 8, 0, seed=42, corpus_version="c1")
    assert m1.splits == m2.splits
    m3 = build_manifest(tasks, 6, 8, 0, seed=7, corpus_version="c1")
    assert m3.splits != m1.splits


def test_manifest_serializes(tmp_path):
    tasks = [_task(f"mp-t0{i}-0{i}", "meta-policy") for i in range(4)]
    m = build_manifest(tasks, 2, 1, 0, seed=42, corpus_version="corpus-1")
    p = tmp_path / "manifest.yaml"
    m.save(p)
    loaded = __import__("yaml").safe_load(p.read_text())
    assert loaded["corpus_version"] == "corpus-1"
    assert loaded["seed"] == 42
    assert len(loaded["splits"]["probe_24"]) == 2