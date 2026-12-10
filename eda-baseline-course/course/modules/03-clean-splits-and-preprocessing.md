# Module 3 — Clean Splits & Preprocessing

Teach-skill content file. Stack: `lab` (`:8000`).
Time: about 60–75 minutes.

## Objectives
Perform a stratified train/test split before any fitting, and wrap imputation, scaling, and encoding inside `ColumnTransformer` + `Pipeline`.

---

### Beat 3.1 — Split First, Fit on Train Only
- **Visual:** NEW slide: "Never `fit()` an imputer or scaler on the full dataset"
- **Say:**
  - If you compute median income or `StandardScaler` mean on all 1,000 rows, test-set statistics leak into training (**data leakage**).
  - Use `train_test_split(..., stratify=y, random_state=42)` so both train and test preserve the ~22% default rate.
- **Demo (run: agent):**
  ```bash
  scripts/break.sh data-leakage
  ```
  **Point out:** The mean computed on all data is pulled way off by the shifted test rows; fitting on `X_train` keeps the scaler honest.
- **Ask:**
  - Q: Why pass `stratify=y` on imbalanced classification? — A: Guarantees the minority class proportion is identical in train and test splits.
- **Done when:** candidates explain why splitting happens *before* preprocessing.

### Beat 3.2 — `ColumnTransformer` + `Pipeline`
- **Visual:** NEW slide: "Numeric (`SimpleImputer` + `StandardScaler`) | Categorical (`SimpleImputer` + `OneHotEncoder`)"
- **Say:**
  - `Pipeline` ensures `.fit(X_train)` only touches training data and `.predict(X_test)` applies the exact same transformations to unseen rows.
  - `handle_unknown="ignore"` prevents crashes if production sees a rare unseen category.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  from eda_lab.pipeline import build_preprocessor
  print(build_preprocessor())
  "
  ```
  **Point out:** Numeric and categorical columns are routed cleanly without manual DataFrame stitching.
- **Ask:**
  - Q: What happens if you forget `SimpleImputer` in `ColumnTransformer` and pass `finpulse_raw.csv` to `LogisticRegression`? — A: `ValueError: Input X contains NaN`.
- **Done when:** candidates can describe each step of `ColumnTransformer`.

---

## Exercise (15 minutes)
Run `scripts/break.sh missing-imputer` to see the `NaN` crash, then inspect `eda_lab/pipeline.py` and explain why `SimpleImputer(strategy="median")` is better than `"mean"` for `annual_income`.

## Done-check
1. Explain `stratify=y` and `random_state`.
2. Explain why `Pipeline` prevents preprocessing leakage.

