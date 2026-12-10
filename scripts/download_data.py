"""Download daily closing prices once and save them as a dated CSV.

Usage:
    python scripts/download_data.py ^GSPC sp500
    python scripts/download_data.py <TICKER> <name> --start 2000-01-01

Saves data/raw/<name>_<YYYY-MM-DD>.csv with columns Date, Close.
Record the source and date in data/README.md every time you run this.
"""

import argparse
from datetime import date
from pathlib import Path

import yfinance as yf

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ticker", help="Yahoo Finance ticker, e.g. ^GSPC")
    parser.add_argument("name", help="short file name, e.g. sp500")
    parser.add_argument("--start", default="2000-01-01")
    args = parser.parse_args()

    data = yf.download(args.ticker, start=args.start, auto_adjust=True, progress=False)
    if data.empty:
        raise SystemExit(f"No data returned for {args.ticker}. Check the ticker.")

    close = data["Close"]
    if hasattr(close, "columns"):  # yfinance can return one column per ticker
        close = close.iloc[:, 0]
    close = close.dropna().rename("Close")
    close.index.name = "Date"

    out = ROOT / "data" / "raw" / f"{args.name}_{date.today().isoformat()}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    close.to_csv(out)

    print(f"Saved {len(close)} rows, {close.index.min().date()} to {close.index.max().date()}")
    print(f"File: {out.relative_to(ROOT)}")
    print("Now add a line to data/README.md: file, ticker, source, download date.")


if __name__ == "__main__":
    main()
