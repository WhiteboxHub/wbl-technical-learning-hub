# Stack backlog

**Status: every component is built and verified.**

| ID | Component | Needed by | What is built |
|---|---|---|---|
| **DATA** | Messy FinPulse CSV generator | M1–M6 | `lab/eda_lab/data_gen.py`: 1,000-row loan default dataset with missing values, outliers, casing typos, class imbalance (~22%), and `post_loan_collections_calls` leakage trap. |
| **EDA** | EDA & leakage scanner | M2, M5 | `lab/eda_lab/eda.py`: schema summary, missingness report, outlier detection, target balance, correlation-based leakage alert. |
| **PIPE** | Leak-free sklearn Pipeline | M3, M4, M5 | `lab/eda_lab/pipeline.py`: stratified split, `ColumnTransformer` (median/most_frequent imputer + `StandardScaler` + `OneHotEncoder`), `Dummy` / `LogisticRegression` / `RandomForest`, ROC-AUC/F1/confusion matrix. |
| **GATE** | 5-point Exit Gate auditor | M6 | `lab/eda_lab/exit_gate.py`: verifies no leakage, stratified split, beats dummy, ROC-AUC >= 0.72, reproducible artifact. |
| **API** | FastAPI Workbench API | M1–M6 | `lab/eda_lab/server.py`: `/health`, `/eda/summary`, `/eda/columns`, `/baseline/train`, `/baseline/predict`, `/exit-gate/check`. |
| **WEB** | FinPulse Workbench UI | M1–M6 | `web/index.html`: interactive EDA inspector, model comparison, live risk predictor, and Exit Gate runner on `:3000`. |
| **FAULTS** | Fault injector | M6 | `scripts/break.sh` & `scripts/fix.sh`: 6 classic EDA/baseline bugs. |

