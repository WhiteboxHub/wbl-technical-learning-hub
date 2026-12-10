# Student Guide

Consolidation + Mini Project: EDA to Baseline Model & Exit Gate. You will take a messy loan-risk dataset (**FinPulse**) from raw CSV to a verified, leak-free baseline model and pass the 5-point Exit Gate.

## 1. Laptop Setup
1. Install **Docker Desktop** and **Claude Code**.
2. Open `eda-baseline-course/` in a **new Claude Code session** and say **`"set up my environment"`**.
3. Open http://localhost:3000 (FinPulse Workbench) and http://localhost:8000/docs (Swagger UI).

## 2. EDA-to-Baseline Cheat Sheet
1. **Frame & Baseline First:** Pick the right metric for imbalanced data (`ROC-AUC`, `F1`, `PR-AUC`—never accuracy alone) and record a `DummyClassifier` score.
2. **EDA Checklist:** Shape, dtypes, missingness %, duplicates, outliers, target balance, and **leakage scan** (any feature unavailable at prediction time or suspiciously correlated with the target).
3. **Leak-Free Split:** `train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)` **before** any imputation, scaling, or encoding.
4. **Preprocessing Pipeline:** Wrap `SimpleImputer` + `StandardScaler` + `OneHotEncoder(handle_unknown="ignore")` inside `ColumnTransformer` + `Pipeline`.
5. **Exit Gate (5 Checks):**
   - Zero target-leakage columns used
   - Stratified train/test split with fixed `random_state`
   - Preprocessing fit on `X_train` only (no leakage)
   - Beats `DummyClassifier` on `ROC-AUC` and `F1`
   - Reproducible & saved artifact (`baseline.joblib`)

## 3. Self-Paced Learning
In Claude Code inside `eda-baseline-course/`, say:
- **`"learn module 1"`** — step-by-step guided walkthrough
- **`"quiz me"`** — practice questions
- **`"help with the exercise"`** — hints before answers
- **`"check my progress"`** — Exit Gate readiness check

