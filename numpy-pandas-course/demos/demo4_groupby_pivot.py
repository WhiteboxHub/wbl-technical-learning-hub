"""Demo 4: Group-by ("Sorting Mail into Labelled Drawers") + Missing-Value Policy.

Run:
    python demos/demo4_groupby_pivot.py
Deliberate live variations:
    python demos/demo4_groupby_pivot.py --policy drop-all
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import clean_sales_df, summarize_sales


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 4: Group-by, pivot_table, and missing value policy.")
    parser.add_argument(
        "--policy",
        choices=["document", "drop-all"],
        default="document",
        help="Compare documented missing-value handling vs blind dropna() (default: document)",
    )
    args = parser.parse_args()

    sales_raw = pd.read_csv(COURSE_ROOT / "data" / "raw" / "sales_raw.csv", dtype=str)
    clean_df, report = clean_sales_df(sales_raw)

    print("=" * 64)
    print("DEMO 4: SORTING MAIL INTO DRAWERS (GROUPBY, PIVOT, MISSINGNESS)")
    print("=" * 64)

    if args.policy == "drop-all":
        print("\n[!] VARIATION: Blind raw_df.dropna() without inspecting WHY values are missing:")
        blind = sales_raw.dropna()
        print(f"    Rows kept: {len(blind)} / {len(sales_raw)} (lost valid sales that just had no promo discount!)")
        return 0

    by_region, pivot = summarize_sales(clean_df)
    print("\n[1] Group-by Region (sorting mail into labelled drawers):")
    print(by_region.to_string(index=False))

    print("\n[2] Pivot Table (Region x Category Net Revenue):")
    print(pivot.to_string())

    print("\n[3] Documented Missing-Value Decisions:")
    for col, decision in report["policy"].items():
        print(f"    - {col:<13}: {decision}")
    print("\nTip: Re-run with --policy drop-all to see why blind dropna() destroys valid data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
