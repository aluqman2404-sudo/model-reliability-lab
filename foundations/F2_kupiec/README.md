# F2: The Kupiec test (21–27 Dec)

**Learn:** the bootstrap, multiple testing, and the likelihood-ratio test for unconditional coverage.

**Do:** derive the Kupiec test on paper, write `kupiec_test(violations, alpha)` in `src/mrl/backtest.py` with tests, and check it by Monte Carlo: simulate violations at the true rate and count how often it rejects.

**Done when:** under the null it rejects about 5% of the time at the 5% level, and its power rises as the true rate moves away from alpha.
