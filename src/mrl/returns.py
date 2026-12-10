"""Return calculations.

The project uses log returns everywhere unless a function says otherwise,
so results from different experiments stay comparable.
"""

import numpy as np
import pandas as pd


def log_returns(prices: pd.Series) -> pd.Series:
    """Daily log returns, ln(P_t / P_{t-1}). The first date is dropped."""
    prices = _validate(prices)
    return np.log(prices / prices.shift(1)).dropna()


def simple_returns(prices: pd.Series) -> pd.Series:
    """Daily simple returns, P_t / P_{t-1} - 1. The first date is dropped."""
    prices = _validate(prices)
    return (prices / prices.shift(1) - 1.0).dropna()


def _validate(prices: pd.Series) -> pd.Series:
    if not isinstance(prices, pd.Series):
        raise TypeError("prices must be a pandas Series indexed by date")
    if prices.isna().any():
        raise ValueError("prices contain missing values; clean them before computing returns")
    if (prices <= 0).any():
        raise ValueError("prices must be strictly positive")
    if not prices.index.is_monotonic_increasing:
        raise ValueError("prices must be sorted by date, oldest first")
    return prices.astype(float)
