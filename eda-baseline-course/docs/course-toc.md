# Consolidation + Mini Project: EDA to Baseline Model — Table of Contents

6 modules built around **FinPulse** (1,000-row messy loan default dataset with missing values, outliers, class imbalance, and a target-leakage trap).

| # | Module | Core Concepts | FinPulse Activity | Est. Time |
|---|---|---|---|---|
| 1 | Consolidation & Problem Framing | Business goal → ML target, metric selection (ROC-AUC/F1 vs accuracy), Dummy baseline | Frame loan default & compute Dummy baseline | 45–60 min |
| 2 | EDA, Data Quality & Leakage | Schema, missingness, skewness/outliers, target balance, spotting target leakage | Inspect `finpulse_raw.csv` & catch `post_loan_collections_calls` | 60–75 min |
| 3 | Clean Splits & Preprocessing | Stratified train/val/test split, fit-on-train-only, `ColumnTransformer` + `Pipeline` | Build leak-free imputer + scaler + one-hot pipeline | 60–75 min |
| 4 | Baseline Model & Error Analysis | `LogisticRegression` vs `RandomForestClassifier`, confusion matrix, ROC-AUC, error slicing | Train & compare baselines; inspect false negatives | 60–75 min |
| 5 | Mini-Project Sprint | End-to-end notebook/script: EDA → clean split → baseline → saved artifact | Build & test candidate baseline on FinPulse | 90 min |
| 6 | Exit Gate & Live Demos | 6 injected EDA/baseline bugs (`break.sh`) + 5-point Exit Gate audit | Diagnose live faults & pass Exit Gate | 60–75 min |

