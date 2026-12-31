"""Check every saved price file in data/raw and print a report.

Usage:
    python scripts/check_data.py
"""

import json
from pathlib import Path

from mrl.data import check_prices, is_clean, load_prices

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    files = sorted((ROOT / "data" / "raw").glob("*.csv"))
    if not files:
        raise SystemExit("No CSV files in data/raw. Run scripts/download_data.py first.")
    for f in files:
        report = check_prices(load_prices(f, sort=False))
        status = "OK" if is_clean(report) else "PROBLEMS"
        print(f"\n{f.name}: {status}")
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
