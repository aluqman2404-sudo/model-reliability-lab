# Data

Prices are downloaded once with `scripts/download_data.py`, saved in `raw/` as `<name>_<download date>.csv`, and loaded from those files. Nothing in an analysis downloads data.

Run `python scripts/check_data.py` before every experiment.

Where possible, daily history should start before 2007, so the sample covers 2008, 2020 and 2022. If a series is shorter, record the limitation in the notes column.

## Download log

| File | Ticker | Source | Downloaded | Rows | First date | Last date | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
