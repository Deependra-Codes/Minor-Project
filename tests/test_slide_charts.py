from scripts.slide_charts import main


def test_every_slide_chart_is_drawn_from_a_fresh_run(results_dir, tmp_path):
    main(results_dir, tmp_path)
    names = {"class_mix", "ttl_sweep", "feedback", "recall_gain", "zero_day", "selection", "confusion"}
    names.add("ttl_sweep_compact")  # half-width copy for a slide that also carries a table
    assert {p.stem for p in tmp_path.glob("*.png")} == names
    assert all(p.stat().st_size > 0 for p in tmp_path.glob("*.png"))
