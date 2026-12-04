# MLOps — ML Lifecycle, DVC Pipeline & Versioning — Table of Contents

8 modules built around one running example: **Hyderabad House-Price Prediction**.
Slides refer to `MLOPs(1).pdf`.

| # | Module | Story Anchor | `MLOPs(1).pdf` Slides |
|---|---|---|---|
| 1 | The ML Lifecycle | The Car Factory & Maintenance | pp. 1–3, 16, 23–30, 150 |
| 2 | Why MLOps? | The Lab Notebook vs The Factory | pp. 4–15, 17–22 |
| 3 | Versioning: Code vs Data vs Model | Three Filing Cabinets | pp. 67–68, 102–106, 218–219 |
| 4 | Git Basics for ML | The Time-Travelling Workshop | pp. 22, 105, 218 |
| 5 | DVC Fundamentals | The Luggage Tag (Hash Pointer) | pp. 30, 56–57, 218–219 |
| 6 | DVC Remote Storage & Rollback | The Cloud Warehouse & Time Machine | pp. 29, 56, 104, 217–219 |
| 7 | DVC Pipelines (`dvc.yaml`) | The Automated Assembly Line | pp. 57, 60–62, 106 |
| 8 | MLflow, Deployment, Monitoring & Retraining | The Lighthouse Keeper & Closed Loop | pp. 65–66, 77–88, 137, 154–160, 173–221 |

## Learning Order
1. **ML Lifecycle** — How an ML model is built, deployed, and maintained.
2. **MLOps** — Why production ML needs operational discipline beyond notebooks.
3. **Versioning** — Why code, data, and models each need their own version history.
4. **Git Basics** — Tracking Python code and YAML configs.
5. **DVC Fundamentals** — Versioning large datasets without bloating Git.
6. **DVC Remote** — Storing/sharing data in S3/MinIO and rolling back V3 → V2.
7. **DVC Pipeline** — Automating `preprocess → train → evaluate` with `dvc.yaml` and `dvc repro`.
8. **MLflow & Closed Loop** — Tracking experiments, serving via FastAPI, detecting drift, and retraining.
