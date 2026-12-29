OVERVIEW = {"salad_social_index": {"value": 53.6, "label": "Active", "yesterday": 54.1, "week_ago": 56.1},
            "fear_greed": {"value": 15, "label": "Extreme Fear"},
            "top_trending": [{"symbol": "BTC", "discussion": 100.0, "chg_24h": -0.2199999988}]}


def test_overview(run_script):
    out = run_script("01_overview.py", {"/overview": OVERVIEW})
    assert "Social Index 53.6 Active (yesterday 54.1, week ago 56.1)" in out
    assert "BTC 100.0 -0.22" in out
