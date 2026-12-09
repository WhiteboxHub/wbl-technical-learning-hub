# Hands-On Local Coding Exercises (Candidate Lab)

All three coding tasks run **100% locally** inside `classical-ml-course/` — no external platform needed.

## Workflow
1. Open an exercise file below and complete every `# TODO` block without modifying function signatures.
2. Run the file directly to test your implementation against self-checks:
   ```bash
   python exercises/ex01_split_and_leakage.py
   python exercises/ex02_regression_demand.py
   python exercises/ex03_classification_metrics.py
   ```
3. Using the **Coding Agent** (`course/candidate-prompts.md`)? Ask for hints first — only check `exercises/solutions/` after genuine attempts.

## Exercise Map
| File | Topic Covered | Skills Practiced |
|---|---|---|
| `ex01_split_and_leakage.py` | Topic 1 & 5 | `StratifiedKFold`, `train_test_split(..., stratify=y)`, anti-leakage `Pipeline` |
| `ex02_regression_demand.py` | Topic 2 | Chronological split, `DummyRegressor` baseline, `Ridge` & `Lasso` on Demand Forecasting, MAE / RMSE / $R^2$ |
| `ex03_classification_metrics.py` | Topic 3 & 4 | Logistic Regression & Decision Tree probabilities, Precision / Recall / F1 / PR-AUC, cost-optimal threshold |
