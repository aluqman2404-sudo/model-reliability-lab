# Open questions

The lab's main question, its test case, and other directions to keep open. Beyond the main question, nothing here is committed: questions are added, dropped or narrowed as the foundations work and the literature log show what is interesting and what has already been done.

## Main question

**Can a validation framework establish when a market risk model needs to change, show that a proposed change is beneficial, and recognise when there isn't enough evidence to decide?** The models include both standard statistical ones, such as GARCH, and machine learning ones that can learn from new data. The aim isn't a model that changes itself whenever the market moves. The framework answers accept, reject or not enough evidence, and is judged by its false acceptance rate, false rejection rate and decision delay on simulated data where the truth is known. It is then compared on real data with a model that never changes and one that is recalibrated on a schedule.

## Test case: Shariah versus conventional markets

Do rules fixed on a conventional index still work on a Shariah-compliant one? Screening removes conventional banks and highly leveraged companies, so the two should differ most in a banking crisis like 2008, less in 2020, and possibly in reverse in 2022. These predictions are written down before the test is run. The main question doesn't depend on the result.

## Other directions to keep open

- **A sector deep dive.** Do risk models fail differently by sector (for example banks, technology, energy, real estate), and what about each sector drives it?
- **Regimes.** Does conditioning on a detected market regime restore calibration?
- **Parameter uncertainty.** Do Bayesian intervals stay honest where plug-in GARCH intervals don't?
- **Distribution-free intervals.** Do conformal methods stay calibrated through market shifts?
- **Strategies and portfolios.** Do the same failure patterns appear in long-only strategies and allocation methods?
- **Other markets.** Do the findings hold in Gulf and Southeast Asian markets?

## How a question becomes an experiment

1. Check the literature log: has it been done, and what is left open?
2. Write the question in one sentence, with the result that would answer it.
3. Confirm the data exists.
4. Create `experiments/<name>/` with a README stating all three.
