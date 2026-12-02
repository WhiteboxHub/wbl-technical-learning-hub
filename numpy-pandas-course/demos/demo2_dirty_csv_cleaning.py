"""Demo 2: Pandas Workbench — Live Cleaning of a Dirty CSV.

Story anchor: Pandas is the workbench with labelled drawers.
Run:
    python demos/demo2_dirty_csv_cleaning.py
Deliberate live variations:
    python demos/demo2_dirty_csv_cleaning.py --raw-only
    python demos/demo2_dirty_csv_cleaning.py --show-bug
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import clean_sales_df


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 2: Live cleaning of a dirty CSV.")
    parser.add_argument("--csv", type=Path, default=COURSE_ROOT / "data" / "raw" / "sales_raw.csv")
    parser.add_argument("--raw-only", action="store_true", help="Show only the messy raw CSV inspection")
    parser.add_argument("--show-bug", action="store_true", help="Demonstrate string-concatenation bug on uncleaned data")
    args = parser.parse_args()

    raw_df = pd.read_csv(args.csv, dtype=str)

    print("=" * 64)
    print("DEMO 2: THE WORKBENCH — LIVE CLEANING OF sales_raw.csv")
    print("=" * 64)
    print(f"\n[1] Raw CSV Shape: {raw_df.shape}")
    print("    Raw dtypes (loaded without cleaning):")
    print(raw_df.dtypes.to_string())
    print("\n    Sample messy rows:")
    print(raw_df.head(5).to_string(index=False))

    if args.show_bug:
        print("\n[!] DELIBERATE BUG: Summing raw string 'quantity' values:")
        sample_sum = raw_df["quantity"].head(3).sum()
        print(f"    raw_df['quantity'].head(3).sum() = {sample_sum!r}  <-- STRING CONCATENATION, NOT MATH!")
        return 0

    if args.raw_only:
        return 0

    clean_df, report = clean_sales_df(raw_df)
    print("\n[2] Cleaning Report:")
    print(f"    Initial rows         : {report['initial_rows']}")
    print(f"    Duplicates removed   : {report['duplicates_removed']}")
    print(f"    Unusable rows dropped: {report['critical_rows_dropped']}")
    print(f"    Final clean rows     : {report['final_rows']}")
    print(f"    Missing counts before: {report['missing_before']}")

    print("\n[3] Clean Workbench Dtypes & Sample:")
    print(clean_df[["order_id", "region", "category", "quantity", "unit_price", "discount_pct", "net_revenue"]].head(6).to_string(index=False))
    print(f"\n    Total Clean Net Revenue: ${clean_df['net_revenue'].sum():,.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
