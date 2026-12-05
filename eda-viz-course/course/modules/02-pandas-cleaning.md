# Module 02: Pandas Inspection & Data Cleaning

> **Story:** A detective never writes a report before walking the crime scene. In Pandas, `.info()`, `.isna().sum()`, and `.duplicated().sum()` are your flashlight, magnifying glass, and fingerprint kit.

## What You Learn (Data Analysis Guide: Pandas Basics & Cleaning)

1. **`Series` & `DataFrame`:** A `DataFrame` is a labeled table; each column is a `Series`.
2. **First-Pass Inspection:** `df.shape`, `df.dtypes`, `df.head()`, `df.describe()`.
3. **Spotting Messy Data:**
   - **Duplicates:** `df.duplicated().sum()` and `df.drop_duplicates()`.
   - **Missing Values (`NaN`):** `df.isna().sum()`. Decide whether to **drop** or **impute** (`fillna()`).
   - **Outliers:** Flag extreme values with boolean columns (`is_amount_outlier`) instead of silently deleting evidence.

## In This Repo: Walking `retail_orders.csv`

When you run `src/eda_inspector.py` and `src/clean_and_group.py`:
- **Raw rows:** `243` rows (`3` exact duplicates).
- **Missing values:** Present in `region`, `unit_price`, and `delivery_days`.
- **Imputation strategy in `clean_retail_orders()`:**
  - `unit_price` & `delivery_days` → filled with **median** (resistant to outliers).
  - `region` → filled with **mode** (most frequent category).
  - `total_amount` → recomputed from `quantity * unit_price * (1 - discount_pct / 100)` if missing.
- **Outliers flagged:** `total_amount = 95000.0` and `delivery_days = 29.0` are marked in `is_any_outlier = True` inside `data/processed/clean_orders.csv`.

## Try This Now

```bash
python3 src/clean_and_group.py
```

Open `reports/group_summary.json` and inspect the `"audit"` block.

## Done-Check

- Why did we impute `unit_price` with the **median** instead of the **mean**?
- Why is flagging `is_any_outlier = True` better than running `df = df[df["total_amount"] < 5000]` without logging it?
