ROWS = [{"key": "discussion", "name": "Discussion Index", "category": "social"},
        {"key": "funding_stress", "name": "Funding stress", "category": "derivatives"}]


def test_filter(run_script):
    out = run_script("08_list_indices.py", {"/indices": ROWS}, "funding")
    assert "funding_stress" in out and "discussion" not in out
    assert out.strip().endswith("1 indices")
