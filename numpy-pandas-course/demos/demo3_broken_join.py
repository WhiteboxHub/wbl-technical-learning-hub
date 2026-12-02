"""Demo 3: Two-Table Join Gone Wrong -> Diagnosed -> Fixed.

Run:
    python demos/demo3_broken_join.py
Deliberate live variations:
    python demos/demo3_broken_join.py --strict
    python demos/demo3_broken_join.py --fix-only
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import check_key_uniqueness, clean_sales_df, safe_merge_customers


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 3: Many-to-many join trap and fix.")
    parser.add_argument("--strict", action="store_true", help="Show validate='many_to_one' catching the bug loudly")
    parser.add_argument("--fix-only", action="store_true", help="Skip broken merge and show only the fixed output")
    args = parser.parse_args()

    sales_raw = pd.read_csv(COURSE_ROOT / "data" / "raw" / "sales_raw.csv", dtype=str)
    sales_clean, _ = clean_sales_df(sales_raw)
    customers_acq = pd.read_csv(COURSE_ROOT / "data" / "raw" / "customers_acquired.csv")

    baseline_rows = len(sales_clean)
    baseline_rev = sales_clean["net_revenue"].sum()

    print("=" * 64)
    print("DEMO 3: JOIN GONE WRONG — THE ROW-EXPLOSION TRAP")
    print("=" * 64)
    print(f"\nBaseline Clean Sales -> rows: {baseline_rows} | total revenue: ${baseline_rev:,.2f}")
    print(f"Acquired Customers   -> rows: {len(customers_acq)} | unique customer_ids: {customers_acq['customer_id'].nunique()}")

    if not args.fix_only:
        if args.strict:
            print("\n[!] Running strict merge (validate='many_to_one') without deduplicating:")
            try:
                _ = sales_clean.merge(customers_acq, on="customer_id", how="left", validate="many_to_one")
            except pd.errors.MergeError as exc:
                print(f"    Caught MergeError: {exc}")
                return 0

        naive_merged = sales_clean.merge(customers_acq, on="customer_id", how="left")
        inflated_rev = naive_merged["net_revenue"].sum()
        print("\n[1] NAIVE MERGE (BUGGY):")
        print(f"    Rows after merge     : {len(naive_merged)}  (grew by +{len(naive_merged) - baseline_rows}!)")
        print(f"    Revenue after merge  : ${inflated_rev:,.2f}  (FAKE +${inflated_rev - baseline_rev:,.2f}!)")

        dups = check_key_uniqueness(customers_acq, "customer_id")
        print("\n[2] DIAGNOSIS — Duplicate keys in customers_acquired.csv:")
        print(dups[["customer_id", "customer_name", "legacy_system", "updated_at"]].to_string(index=False))

    fixed_merged = safe_merge_customers(sales_clean, customers_acq, deduplicate_customers=True)
    fixed_rev = fixed_merged["net_revenue"].sum()
    print("\n[3] FIXED MERGE (deduplicated latest record + validate='many_to_one'):")
    print(f"    Rows after merge     : {len(fixed_merged)}  (matches baseline {baseline_rows})")
    print(f"    Revenue after merge  : ${fixed_rev:,.2f}  (matches baseline ${baseline_rev:,.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
