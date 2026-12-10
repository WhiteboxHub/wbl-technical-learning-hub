# Module 2 — EDA, Data Quality & Leakage

Teach-skill content file. Stack: `lab` (`:8000`) + `web` (`:3000`).
Time: about 60–75 minutes.

## Objectives
Inspect schema, missingness, inconsistent categories, outliers, and target-leakage traps before writing any model code.

---

### Beat 2.1 — Schema, Missingness & Dirty Categories
- **Visual:** Workbench UI (`http://localhost:3000`, Card 1: Column Profiles)
- **Say:**
  - Real CSVs have missing values (`NaN`), extreme outliers, and inconsistent strings (`"Full-Time"` vs `"full_time"`).
  - EDA is a **hypothesis-generating** step: every anomaly you find becomes a concrete preprocessing rule.
- **Demo (run: agent):**
  ```bash
  curl -s http://localhost:8000/eda/columns | python3 -m json.tool | head -35
  ```
  **Point out:** `annual_income`, `credit_score`, and `employment_type` have missing values; `annual_income` has huge max outliers; `employment_type` has 5 unique strings because `"full_time"` wasn't normalized.
- **Ask:**
  - Q: Why does `"Full-Time"` vs `"full_time"` hurt a model? — A: `OneHotEncoder` treats them as two separate categories, splitting signal and inflating dimensions.
- **Done when:** candidates spot all 3 data-quality issues in `finpulse_raw.csv`.

### Beat 2.2 — Spotting Target Leakage
- **Visual:** NEW slide: "Correlation > 0.70? Check if it's a time-traveler"
- **Say:**
  - `post_loan_collections_calls` has a huge correlation with `defaulted` because collections only happen *after* a loan defaults.
  - Leaving it in gives ~0.99 ROC-AUC in offline tests and 0% value in production.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  from eda_lab.data_gen import load_raw_dataframe
  from eda_lab.eda import leakage_scan
  print(leakage_scan(load_raw_dataframe()))
  "
  ```
  **Point out:** `leakage_scan()` flags `post_loan_collections_calls` immediately.
- **Ask:**
  - Q: Name another example of target leakage in a real-world dataset. — A: E.g., `hospital_discharge_notes` when predicting ICU admission, or `refund_issued_date` when predicting order return at checkout.
- **Done when:** candidates can define and detect target leakage.

---

## Exercise (15 minutes)
Inspect `finpulse_raw.csv` inside `lab` (`load_raw_dataframe()`) and print: (1) `.isna().sum()`, (2) `employment_type.value_counts(dropna=False)`, and (3) the 99th percentile vs max of `annual_income`.

## Done-check
1. List missingness, outliers, and category casing bugs.
2. Explain how `leakage_scan` catches time-travel features.

