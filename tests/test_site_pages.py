import json

from prompt_search import sitegen


def test_final_page_counts_only_current_panel_aggregation(tmp_path, monkeypatch):
    page = sitegen._Site(tmp_path)
    hg = {
        "final-cand-0001": {
            "score": 0.9, "n": 38,
            "metrics": {k: 0.9 for k in sitegen.DIM_NAMES},
        },
        "final-basic-v1.4": {
            "score": 0.8, "n": 38,
            "metrics": {k: 0.8 for k in sitegen.DIM_NAMES},
        },
    }
    monkeypatch.setattr(sitegen.report_mod, "heldout_grades", lambda: hg)

    sitegen._final_page(page, {}, {}, None)

    text = (tmp_path / "final.md").read_text()
    assert "final-cand-0001" in text
    assert "final-basic-v1.4" in text
    assert "**0.900**" in text
    assert "only runs compatible" in text.lower()


def test_run_page_does_not_link_to_gitignored_raw_tree(tmp_path):
    run_dir = (tmp_path / "runs" / "task-a" / "cand-0001" / "qwen3"
               / "20261203-010101")
    (run_dir / "grade").mkdir(parents=True)
    (run_dir / "output.txt").write_text("the answer")
    (run_dir / "system_prompt.txt").write_text("the prompt")
    (run_dir / "grade" / "grade.json").write_text(json.dumps({"score": 1.0}))
    (run_dir / "grade" / "grade.yaml").write_text("score: 1.0\n")

    page = sitegen._Site(tmp_path / "site")
    sitegen._run_page(page, run_dir, None, "cand-0001", "qwen3",
                      sitegen._CallIndex(), sitegen._FullRecords(), {}, {})

    text = (tmp_path / "site" / "runs" / "task-a" / "cand-0001" / "qwen3"
            / "20261203-010101.md").read_text()
    assert "evals/pedagogy/runs" not in text
    assert "raw artifact · grade/grade.json" in text
    assert "the answer" in text
