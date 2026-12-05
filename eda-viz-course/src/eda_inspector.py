"""EDA Inspector: The Detective's First Walk Through the Crime Scene.

Loads raw retail orders, inspects shape, dtypes, missing values, duplicates,
descriptive statistics, and IQR-based numeric outliers, then writes a JSON
summary report for downstream scripts and the gallery UI.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_CSV = ROOT_DIR / "data" / "raw" / "retail_orders.csv"
REPORT_PATH = ROOT_DIR / "reports" / "eda_summary.json"


def detect_iqr_outliers(series: pd.Series) -> dict[str, Any]:
    """Detect outliers in a numeric Series using the 1.5 * IQR rule."""
    clean = series.dropna()
    q1 = float(np.percentile(clean, 25))
    q3 = float(np.percentile(clean, 75))
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    mask = (clean < lower) | (clean > upper)
    outlier_vals = [round(float(v), 2) for v in clean[mask].tolist()]
    return {
        "q1": round(q1, 2),
        "q3": round(q3, 2),
        "iqr": round(iqr, 2),
        "lower_bound": round(lower, 2),
        "upper_bound": round(upper, 2),
        "outlier_count": int(mask.sum()),
        "outlier_values": outlier_vals[:10],
    }


def inspect_dataset(csv_path: Path = RAW_CSV) -> dict[str, Any]:
    """Run first-pass EDA inspection on retail_orders.csv."""
    df = pd.read_csv(csv_path)

    missing_counts = {col: int(df[col].isna().sum()) for col in df.columns}
    missing_pct = {
        col: round(float(df[col].isna().mean() * 100), 2) for col in df.columns
    }
    duplicate_count = int(df.duplicated().sum())

    numeric_cols = ["quantity", "unit_price", "discount_pct", "delivery_days", "total_amount"]
    numeric_summary: dict[str, dict[str, float]] = {}
    outliers: dict[str, dict[str, Any]] = {}

    for col in numeric_cols:
        s = df[col].dropna()
        numeric_summary[col] = {
            "count": int(s.count()),
            "mean": round(float(s.mean()), 2),
            "median": round(float(s.median()), 2),
            "std": round(float(s.std()), 2),
            "min": round(float(s.min()), 2),
            "max": round(float(s.max()), 2),
        }
        outliers[col] = detect_iqr_outliers(df[col])

    categorical_summary = {
        "category": {str(k): int(v) for k, v in df["category"].value_counts(dropna=False).items()},
        "region": {str(k): int(v) for k, v in df["region"].value_counts(dropna=False).items()},
    }

    return {
        "dataset": csv_path.name,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "duplicate_rows": duplicate_count,
        "missing_counts": missing_counts,
        "missing_pct": missing_pct,
        "numeric_summary": numeric_summary,
        "outliers_iqr": outliers,
        "categorical_summary": categorical_summary,
    }


def main() -> None:
    summary = inspect_dataset()
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("=== EDA INSPECTOR: RETAIL ORDERS ===")
    print(f"Shape: {summary['rows']} rows x {summary['columns']} columns")
    print(f"Duplicate rows: {summary['duplicate_rows']}")
    print("Missing values per column:")
    for col, cnt in summary["missing_counts"].items():
        if cnt > 0:
            print(f"  - {col}: {cnt} ({summary['missing_pct'][col]}%)")
    print("Outliers detected (1.5 * IQR):")
    for col, info in summary["outliers_iqr"].items():
        if info["outlier_count"] > 0:
            print(
                f"  - {col}: {info['outlier_count']} outlier(s), "
                f"bounds=[{info['lower_bound']}, {info['upper_bound']}], "
                f"values={info['outlier_values']}"
            )
    print(f"Saved EDA summary -> {REPORT_PATH}")


if __name__ == "__main__":
    main()
