import runpy
from pathlib import Path

import numpy as np
import pandas as pd

from mrl.data import check_prices, is_clean, load_prices


def _prices(values, dates=None):
    idx = pd.DatetimeIndex(dates) if dates is not None else pd.date_range("2024-01-01", periods=len(values), freq="B")
    return pd.Series(values, index=idx, dtype=float)


def test_clean_series_passes():
    report = check_prices(_prices([100, 101, 100.5, 102]))
    assert is_clean(report)
    assert report["large_jumps"] == {}


def test_problems_are_flagged():
    dates = ["2024-01-01", "2024-01-02", "2024-01-02", "2024-01-20"]
    report = check_prices(_prices([100, np.nan, 101, 150], dates))
    assert report["missing_values"] == 1
    assert report["duplicate_dates"] == 1
    assert "2024-01-20" in report["gaps_over_days"]
    assert not is_clean(report)


def test_large_jump_is_flagged():
    report = check_prices(_prices([100, 101, 130, 131]))
    assert len(report["large_jumps"]) == 1


def test_load_prices_round_trip(tmp_path):
    p = _prices([100, 101, 102])
    p.index.name = "Date"
    f = tmp_path / "test_2024-01-01.csv"
    p.rename("Close").to_csv(f)
    loaded = load_prices(f)
    assert np.allclose(loaded.values, p.values)
    assert loaded.index.equals(p.index)


def test_unsorted_file_is_flagged_by_check_script(tmp_path, monkeypatch, capsys):
    raw = tmp_path / "data" / "raw"
    raw.mkdir(parents=True)
    f = raw / "test_2024-01-05.csv"
    f.write_text("Date,Close\n2024-01-03,101\n2024-01-02,100\n2024-01-04,102\n")

    script = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts" / "check_data.py"))
    monkeypatch.setitem(script["main"].__globals__, "ROOT", tmp_path)
    script["main"]()

    out = capsys.readouterr().out
    assert "PROBLEMS" in out
    assert '"unsorted_dates": true' in out
    assert load_prices(f).index.is_monotonic_increasing
