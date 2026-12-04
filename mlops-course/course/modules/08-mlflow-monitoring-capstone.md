# Module 8 — MLflow, Deployment, Monitoring & Retraining (Capstone)

- **Story Anchor:** *The Lighthouse Keeper & Closed Loop* — Deployment is not the finish line; the lighthouse watches the sea for shifting currents (drift), sounds the alarm, and triggers a fresh build.
- **Slides (`MLOPs(1).pdf`):** pp. 65–66, 77–88, 137, 154–160, 173–221.
- **Time:** ~90 minutes.

## Objectives
By the end, candidates can track experiments in MLflow, serve predictions via FastAPI + Web UI, detect data/concept drift with `src/monitor.py`, and complete a full retraining loop.

---

### Beat 8.1 — MLflow Tracking & Model Registry
- **Say:**
  - DVC tracks *data and pipelines*; **MLflow** tracks *experiments, hyperparameters, metrics, and model lifecycle stages* (`Staging` → `Production` → `Archived`).
  - Together: **Git (Code) + DVC (Data/Pipeline) + MLflow (Model/Metrics) = 100% Reproducibility**.
- **Demo (run: instructor):**
  - With Docker Compose running (`bash scripts/setup.sh --docker`), open `http://localhost:5000` and run `python3 src/train.py` with different `alpha` values in `params.yaml` to compare runs in the MLflow UI.

---

### Beat 8.2 — Serving, Monitoring & Closed-Loop Retraining
- **Say:**
  - Our FastAPI service (`api/app.py`) loads `models/model.pkl` and exposes `POST /predict` and `GET /model-info`.
  - When December market prices shift (`houses_dec_drift.csv`), `src/monitor.py` detects both feature drift and MAPE > 18% (`ALERT_RETRAIN_NEEDED`).
  - Closing the loop: ingest new data → `dvc add` / `dvc repro` → compare metrics → promote if better → redeploy.
- **Demo (run: instructor):**
  ```bash
  python3 src/monitor.py --current data/seed/houses_dec_drift.csv
  bash scripts/switch-data.sh dec
  python3 src/preprocess.py && python3 src/train.py && python3 src/evaluate.py
  python3 src/monitor.py --current data/seed/houses_dec_drift.csv
  ```
  **Point out:** After retraining on December data, MAPE drops back to normal and `status` returns `OK`!

## Capstone Exercise
Execute the full end-to-end MLOps loop on your own:
1. Start from `jan` baseline (`bash scripts/setup.sh --reset`), record `metrics.json` and a prediction for `Gachibowli, 1500 sqft, 3 bed, 5 yrs`.
2. Switch to `dec` drift data, run `src/monitor.py`, and capture the `ALERT_RETRAIN_NEEDED` report.
3. Retrain (`preprocess.py` → `train.py` → `evaluate.py` or `dvc repro`), re-run `src/monitor.py`, and verify `status: OK` and updated prediction in the Web UI.

## Done-Check
- Can you walk a single house-price request from Web UI → FastAPI → `features.py` → `model.pkl` → `monitor.py` → DVC/MLflow retraining?
