"""Risk measures.

Convention: returns are signed (a loss is negative); VaR and ES are reported
as positive loss magnitudes at tail probability alpha (alpha=0.01 is the 99% VaR).
"""

import numpy as np
from scipy import stats


def empirical_var_es(returns, alpha: float = 0.05) -> tuple[float, float]:
    """Historical (empirical) VaR and expected shortfall at tail probability alpha."""
    r = _clean(returns)
    _check_alpha(alpha)
    q = np.quantile(r, alpha, method="lower")
    tail = r[r <= q]
    return float(-q), float(-tail.mean())


def normal_var_es(returns, alpha: float = 0.05) -> tuple[float, float]:
    """VaR and ES assuming returns are normal, with mean and sd estimated from the data."""
    r = _clean(returns)
    _check_alpha(alpha)
    mu, sigma = r.mean(), r.std(ddof=1)
    z = stats.norm.ppf(alpha)
    var = -(mu + sigma * z)
    es = -(mu - sigma * stats.norm.pdf(z) / alpha)
    return float(var), float(es)


def violations(returns, var_forecasts) -> np.ndarray:
    """1 on days the loss exceeded the VaR forecast for that day, else 0.

    var_forecasts must be aligned with returns: the forecast for day t,
    made with information up to day t-1.
    """
    r = np.asarray(returns, dtype=float)
    v = np.asarray(var_forecasts, dtype=float)
    if r.shape != v.shape:
        raise ValueError("returns and var_forecasts must have the same length")
    return (r < -v).astype(int)


def _clean(returns) -> np.ndarray:
    r = np.asarray(returns, dtype=float)
    r = r[~np.isnan(r)]
    if r.size == 0:
        raise ValueError("no returns to work with")
    return r


def _check_alpha(alpha: float) -> None:
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between 0 and 1")
