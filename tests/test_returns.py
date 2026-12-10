import numpy as np
import pandas as pd
import pytest

from mrl.returns import log_returns, simple_returns


def _prices(values):
    return pd.Series(values, index=pd.date_range("2024-01-01", periods=len(values), freq="B"))


def test_simple_returns_known_values():
    r = simple_returns(_prices([100.0, 110.0, 99.0]))
    assert np.allclose(r.values, [0.10, -0.10])


def test_log_returns_known_values():
    r = log_returns(_prices([100.0, 110.0, 99.0]))
    assert np.allclose(r.values, [np.log(1.1), np.log(0.9)])


def test_log_returns_sum_to_total_log_change():
    p = _prices([100.0, 103.0, 97.0, 120.0])
    assert np.isclose(log_returns(p).sum(), np.log(120.0 / 100.0))


def test_first_date_is_dropped():
    p = _prices([100.0, 101.0, 102.0])
    assert list(log_returns(p).index) == list(p.index[1:])


@pytest.mark.parametrize("bad", [
    [100.0, np.nan, 102.0],   # missing value
    [100.0, 0.0, 102.0],      # non-positive price
])
def test_bad_prices_are_rejected(bad):
    with pytest.raises(ValueError):
        log_returns(_prices(bad))


def test_unsorted_dates_are_rejected():
    p = _prices([100.0, 101.0, 102.0]).iloc[::-1]
    with pytest.raises(ValueError):
        log_returns(p)
