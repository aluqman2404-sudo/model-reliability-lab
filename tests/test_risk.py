import numpy as np
import pytest
from scipy import stats

from mrl.risk import empirical_var_es, normal_var_es, violations

# 20 returns, sorted; hand-checked VaR and ES below.
TOY = [-4.0, -2.0, -1.5, -1.0, -0.8, -0.5, -0.3, -0.1, 0.0, 0.2,
       0.3, 0.4, 0.6, 0.7, 0.9, 1.1, 1.3, 1.6, 2.0, 2.5]


@pytest.mark.parametrize("alpha, var, es", [
    (0.05, 4.0, 4.0),     # worst observation only
    (0.10, 2.0, 3.0),     # mean of -4 and -2
    (0.25, 0.8, 1.86),    # mean of the worst five
])
def test_empirical_var_es_toy(alpha, var, es):
    v, e = empirical_var_es(TOY, alpha)
    assert v == pytest.approx(var)
    assert e == pytest.approx(es)


def test_empirical_var_matches_normal_quantile_on_large_sample():
    rng = np.random.default_rng(42)
    r = rng.standard_normal(1_000_000)
    v, _ = empirical_var_es(r, alpha=0.05)
    assert v == pytest.approx(-stats.norm.ppf(0.05), abs=0.01)


def test_normal_var_es_standard_normal_closed_form():
    rng = np.random.default_rng(0)
    r = rng.standard_normal(1_000_000)
    v, e = normal_var_es(r, alpha=0.01)
    assert v == pytest.approx(2.326, abs=0.01)
    assert e == pytest.approx(stats.norm.pdf(stats.norm.ppf(0.01)) / 0.01, abs=0.01)


def test_es_is_at_least_var():
    rng = np.random.default_rng(1)
    r = rng.standard_t(df=4, size=50_000)
    for alpha in (0.05, 0.01):
        v, e = empirical_var_es(r, alpha)
        assert e >= v


def test_violations_count_losses_beyond_var():
    r = np.array([-0.03, 0.01, -0.01, -0.05])
    var = np.array([0.02, 0.02, 0.02, 0.04])
    assert violations(r, var).tolist() == [1, 0, 0, 1]


def test_violations_reject_misaligned_inputs():
    with pytest.raises(ValueError):
        violations([0.1, 0.2], [0.1])


def test_alpha_out_of_range_is_rejected():
    with pytest.raises(ValueError):
        empirical_var_es(TOY, alpha=1.5)
