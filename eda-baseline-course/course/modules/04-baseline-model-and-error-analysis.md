# Module 4 — Baseline Model & Error Analysis

Teach-skill content file. Stack: `lab` (`:8000`) + `web` (`:3000`).
Time: about 60–75 minutes.

## Objectives
Train and compare `LogisticRegression` and `RandomForestClassifier` baselines, read a confusion matrix, and slice errors to plan next iterations.

---

### Beat 4.1 — Comparing `LogisticRegression` vs `RandomForestClassifier`
- **Visual:** Workbench UI (`http://localhost:3000`, Card 2: Baseline Model Trainer)
- **Say:**
  - Start simple (`LogisticRegression(class_weight="balanced")`) as your interpretable baseline, then compare against a tree ensemble (`RandomForestClassifier`).
  - `class_weight="balanced"` penalizes mistakes on the minority default class more heavily.
- **Demo (run: agent):**
  ```bash
  curl -s -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
    -d '{"model_kind":"logreg","include_leakage":false,"stratify":true,"save":true}' | python3 -m json.tool
  curl -s -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
    -d '{"model_kind":"rf","include_leakage":false,"stratify":true,"save":false}' | python3 -m json.tool
  ```
  **Point out:** Both models beat Dummy (`0.50` ROC-AUC) cleanly (`>= 0.72`). Compare `precision`, `recall`, `f1`, and `confusion_matrix`.
- **Ask:**
  - Q: In loan default risk, which is costlier: a False Positive (denying a good borrower) or a False Negative (approving a defaulter)? — A: Usually a False Negative (losing principal), so Recall on defaults matters alongside Precision.
- **Done when:** candidates can read TP/FP/TN/FN from `confusion_matrix`.

### Beat 4.2 — Live Prediction & Error Analysis
- **Visual:** Workbench UI (`http://localhost:3000`, Card 3: Live Risk Predictor)
- **Say:**
  - Test edge cases in the UI (e.g., `credit_score=500, dti_ratio=0.60, Unemployed` vs `credit_score=780, dti_ratio=0.15, Full-Time`) to sanity-check model behavior.
- **Demo (run: instructor):** Test both profiles in Card 3 on `http://localhost:3000`.
  **Point out:** Risk probability moves monotonically in the expected direction—an essential sanity check before any complex tuning.
- **Ask:**
  - Q: If `RandomForest` scores `0.99` on train and `0.73` on test, what is happening? — A: Overfitting; cap `max_depth` or increase `min_samples_leaf`.
- **Done when:** candidates can compare two baselines and sanity-check predictions.

---

## Exercise (15 minutes)
Compare `dummy`, `logreg`, and `rf` in Card 2 on `http://localhost:3000` and record a 3-row table of `ROC-AUC`, `F1`, and `Recall`.

## Done-check
1. Interpret `confusion_matrix` and `ROC-AUC`.
2. Explain `class_weight="balanced"`.

