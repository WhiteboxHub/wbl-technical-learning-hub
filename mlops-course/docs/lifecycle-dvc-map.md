# ML Lifecycle + DVC End-to-End Map

DVC is **not** a standalone side-tool — it is the **reproducibility backbone** connecting every stage of the ML Lifecycle from raw data to production monitoring and retraining.

```
[1. Data Collection] ──(dvc add / dvc push)──▶ [2. Preprocess] ──▶ [3. Features + Train]
        ▲                                                                    │
        │ (Drift triggers new data version + dvc repro)                      ▼
[7. Monitor (monitor.py)] ◀── [6. Serve (api/app.py)] ◀── [5. Evaluate (metrics.json)]
```

## Stage-by-Stage Mapping in `mlops-course`

| ML Lifecycle Stage | What Happens | Repo File(s) | How DVC Connects It |
| :--- | :--- | :--- | :--- |
| **1. Data Collection & Ingestion** | Raw Hyderabad house listings arrive (`V1 Jan`, `V2 Feb`, `V3 Mar Bad`, `Dec Drift`) | `data/raw/houses.csv`, `data/seed/*.csv` | `dvc add data/raw/houses.csv` creates a lightweight `.dvc` pointer tracked by Git; `dvc push` stores the heavy CSV in MinIO/remote. |
| **2. Data Prep & Split** | Cleaning, imputation, deduplication, and `train`/`test` split | `src/preprocess.py`, `params.yaml` (`data.*`) | `preprocess` stage in `dvc.yaml` turns `houses.csv` + `data.*` params into `clean_houses.csv`, `train.csv`, `test.csv`. |
| **3. Feature Engineering** | Shared transforms preventing training/serving skew | `src/features.py` | Listed in `deps:` of `train` and `evaluate` in `dvc.yaml` — any edit to `features.py` automatically invalidates downstream stages in `dvc repro`. |
| **4. Model Training & Tuning** | Ridge regression training + optional MLflow logging | `src/train.py`, `params.yaml` (`train.*`) | `train` stage in `dvc.yaml` watches `train.csv`, `src/features.py`, `train.py`, and `train.*` params to produce `models/model.pkl`. |
| **5. Evaluation & Quality Gate** | Compute `R2`, `MAE`, `RMSE`, `MAPE` | `src/evaluate.py`, `metrics.json` | `evaluate` stage writes `metrics.json`; `dvc metrics diff` compares model quality across commits/experiments before release. |
| **6. Versioning & Rollback** | Bad March data (`houses_mar_bad.csv`) degrades metrics | `scripts/switch-data.sh`, `.dvc` + `dvc.lock` | `git checkout <tag>` + `dvc checkout` rolls back **code + data + model** together in one step. |
| **7. Serving & Drift Monitoring** | Serve `model.pkl` via FastAPI; watch for data/MAPE drift | `api/app.py`, `src/monitor.py`, `drift_report.json` | `monitor` stage in `dvc.yaml` checks drift (`monitor.*` params). When `houses_dec_drift.csv` triggers an alert, the team versions the new data and runs `dvc repro` to close the loop. |

## Try the Full Lifecycle Loop Locally

```bash
bash scripts/lifecycle_walkthrough.sh
```
