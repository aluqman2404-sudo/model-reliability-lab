"""Loading saved price files and checking them before use.

Prices are never downloaded inside an analysis. scripts/download_data.py saves
a dated CSV once; everything else loads that file.
"""

from pathlib import Path

import numpy as np
import pandas as pd


def load_prices(path: str | Path, date_col: str = "Date", price_col: str = "Close",
                sort: bool = True) -> pd.Series:
    """Load a saved CSV of daily closing prices as a Series indexed by date.

    sort: put the dates in order. Pass False to keep the order in the file,
    so that check_prices can report out-of-order dates.
    """
    df = pd.read_csv(path, parse_dates=[date_col])
    series = df.set_index(date_col)[price_col].astype(float)
    series.name = Path(path).stem
    return series.sort_index() if sort else series


def check_prices(prices: pd.Series, jump_threshold: float = 0.15, gap_days: int = 5) -> dict:
    """Report problems in a daily price series. Run before every experiment.

    jump_threshold: absolute daily log return above which a day is flagged.
    gap_days: calendar-day gap between observations above which a gap is flagged.
    """
    idx = pd.DatetimeIndex(prices.index)
    clean = prices.dropna()
    log_ret = np.log(clean / clean.shift(1)).dropna()
    gaps = idx.to_series().diff().dt.days

    return {
        "n_obs": int(prices.size),
        "start": idx.min().date().isoformat() if prices.size else None,
        "end": idx.max().date().isoformat() if prices.size else None,
        "missing_values": int(prices.isna().sum()),
        "duplicate_dates": int(idx.duplicated().sum()),
        "unsorted_dates": bool(not idx.is_monotonic_increasing),
        "non_positive_prices": int((clean <= 0).sum()),
        "large_jumps": {d.date().isoformat(): round(float(x), 4)
                        for d, x in log_ret[log_ret.abs() > jump_threshold].items()},
        "gaps_over_days": {d.date().isoformat(): int(g)
                           for d, g in gaps[gaps > gap_days].items()},
    }


def is_clean(report: dict) -> bool:
    """True if a check_prices report has no hard errors (jumps and gaps need a human look)."""
    return (report["missing_values"] == 0 and report["duplicate_dates"] == 0
            and not report["unsorted_dates"] and report["non_positive_prices"] == 0)
