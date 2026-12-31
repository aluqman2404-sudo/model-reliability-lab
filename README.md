# Model Reliability Lab

**When do financial models stop being trustworthy, why do they fail, and can we tell in time?**

The main project is a validation framework that decides whether a market risk model, statistical or machine learning, should change: accept, reject or not enough evidence. Shariah versus conventional markets is its real-data test case.

An open research lab on model risk: building standard financial models, testing them honestly on real data, and finding where and why their forecasts stop being reliable. The direction is allowed to change as the evidence comes in; the current open questions are in [QUESTIONS.md](QUESTIONS.md).

## How the lab works

- **Foundations first.** Core methods (statistics, time series, GARCH, backtesting) are built from scratch in `foundations/` and checked against standard libraries.
- **One shared toolkit.** Reusable code lives in `src/mrl/` with tests, so every experiment uses the same returns, risk measures and scorecard.
- **Experiments are added when they start**, one folder each in `experiments/`, each with its question, method, results and limitations, including what didn't work.
- **Comparable results.** Experiments share a benchmark protocol (`config/benchmark.toml`), so results can be compared across the lab.

## Structure

```
config/        benchmark protocol (windows, refit frequency, tail levels)
data/          dated, versioned price files; see data/README.md
foundations/   from-scratch exercises
experiments/   one folder per experiment, created when it starts
src/mrl/       shared code: returns, risk measures, data checks
tests/         pytest tests for everything in src/
scripts/       data download and checks
paper/         write-ups
outputs/       charts and tables produced by the code
```

## Getting started

Requires Python 3.11 or later.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pytest
```

## Rules this repo follows

- **No look-ahead.** Every forecast uses only data available on that date.
- **Data never changes silently.** Prices are downloaded once, saved as dated files, and loaded from those files.
- **Every statistical function has a test** checked against a known answer or simulated data.
- **Analysis, not trading.** Any strategy tested here is long-only, with no short selling, leverage, derivatives or interest-bearing instruments.

## Progress log

| Date | Week | What changed |
| --- | --- | --- |
| 2026-12-10 | Setup | Repo created: structure, returns and risk functions with tests, data checks, draft benchmark config |
