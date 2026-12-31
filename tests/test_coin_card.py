import pytest

COIN = {"symbol": "BTC", "name": "Bitcoin", "rank": 1, "mentions_24h": 10, "idx": {"discussion": 100.0}}


def test_card_marks_missing_indices(run_script):
    out = run_script("02_coin_card.py", {"/coins/bitcoin": COIN})
    assert "discussion 100.0" in out
    assert "fear no data" in out


def test_unknown_asset_exits_with_the_reason(run_script):
    with pytest.raises(SystemExit, match="HTTP 404 coin not found"):
        run_script("02_coin_card.py", {"/coins/nope": {"detail": "coin not found"}}, "nope", status=404)
