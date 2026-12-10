"""Exploratory Data Analysis (EDA) helpers for FinPulse."""

from __future__ import annotations

from typing import Any

import pandas as pd

from .data_gen import TARGET_COLUMN


def normalize_categories(df: pd.DataFrame) -> pd.DataFrame:
    """Clean inconsistent categorical casing/underscores (e.g. 'full_time' -> 'Full-Time')."""
    out = df.copy()
    if "employment_type" in out.columns:
        mapping = {"full_time": "Full-Time", "part_time": "Part-Time"}
        out["employment_type"] = out["employment_type"].replace(mapping)
    return out


def missing_report(df: pd.DataFrame) -> dict[str, dict[str, Any]]:
    """Return missing count and percentage per column."""
    n = max(len(df), 1)
    report = {}
    for col in df.columns:
        cnt = int(df[col].isna().sum())
        if cnt > 0:
            report[col] = {"missing_count": cnt, "missing_pct": round(100.0 * cnt / n, 2)}
    return report


def leakage_scan(df: pd.DataFrame, threshold: float = 0.65) -> list[dict[str, Any]]:
    """Flag numeric columns whose absolute correlation with target exceeds threshold."""
    if TARGET_COLUMN not in df.columns:
        return []
    num_df = df.select_dtypes(include="number")
    corrs = num_df.corr(numeric_only=True)[TARGET_COLUMN].drop(labels=[TARGET_COLUMN], errors="ignore")
    suspects = []
    for col, val in corrs.items():
        if pd.notna(val) and abs(float(val)) >= threshold:
            suspects.append({"column": str(col), "abs_corr": round(abs(float(val)), 4)})
    return sorted(suspects, key=lambda r: r["abs_corr"], reverse=True)


def summarize_dataset(df: pd.DataFrame) -> dict[str, Any]:
    """Produce a concise EDA summary for the API and Workbench UI."""
    vc = df[TARGET_COLUMN].value_counts(normalize=True).to_dict() if TARGET_COLUMN in df.columns else {}
    return {
        "rows": int(len(df)),
        "columns": int(df.shape[1]),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing": missing_report(df),
        "target_balance": {str(k): round(float(v), 4) for k, v in vc.items()},
        "leakage_suspects": leakage_scan(df),
    }


def column_profiles(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Return per-column profile stats (dtype, nulls, min/max or top category)."""
    profiles = []
    for col in df.columns:
        s = df[col]
        item: dict[str, Any] = {
            "column": str(col),
            "dtype": str(s.dtype),
            "missing": int(s.isna().sum()),
            "unique": int(s.nunique(dropna=True)),
        }
        if pd.api.types.is_numeric_dtype(s):
            item["min"] = None if s.dropna().empty else round(float(s.min()), 3)
            item["median"] = None if s.dropna().empty else round(float(s.median()), 3)
            item["max"] = None if s.dropna().empty else round(float(s.max()), 3)
        else:
            top = s.dropna().mode()
            item["top"] = None if top.empty else str(top.iloc[0])
        profiles.append(item)
    return profiles

