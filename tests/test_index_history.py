import pytest


def test_csv(run_script):
    out = run_script("03_index_history_csv.py", {"/index/discussion": [[0, 1.5], [3600, 2]]})
    assert out.splitlines() == ["time_utc,discussion", "1970-01-01T00:00:00+00:00,1.5", "1970-01-01T01:00:00+00:00,2"]


def test_empty_answer_is_an_error(run_script):
    with pytest.raises(SystemExit, match="no data for index 'typo'"):
        run_script("03_index_history_csv.py", {"/index/typo": []}, "typo")
