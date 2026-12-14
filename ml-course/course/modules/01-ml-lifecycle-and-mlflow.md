# Module 1 (Day 1 — Monday) — ML Lifecycle + MLflow Experiment Tracking

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF; slide numbers below).
**Story anchor:** *The lab notebook: a scientist who cannot reproduce a past result has an anecdote, not engineering.*
Time: about 90–120 minutes with demos and questions.

## Objectives
By the end, candidates can explain the 6-stage ML lifecycle, avoid the accuracy paradox on imbalanced fraud data, log params/metrics/artifacts/lineage in MLflow, compare runs side by side, and register/promote a model version.

## Stack requirements
- Local `.venv` (`bash scripts/setup.sh --local` / `powershell -File scripts/setup.ps1 -Local`) OR Docker stack (`MLflow UI` at `http://localhost:5000` and `Fraud API` at `http://localhost:8000`).
- **Tracking URI note:** When Docker MLflow is running on `:5000`, set `export MLFLOW_TRACKING_URI=http://localhost:5000` (PowerShell: `$env:MLFLOW_TRACKING_URI="http://localhost:5000"`) so local demo scripts log directly into the `:5000` UI instead of file-store `./mlruns`.

---

### Beat 1.1 — Why MLOps & the End-to-End ML Lifecycle
- **Slides:** 1–22 (focus on 3, 4, 8, 9, 13, 16, 21–22)
- **Say:**
  - Building the model is 10% of the work; MLOps is the 90% that gets it into production and keeps it healthy: **Data → Train → Evaluate → Register → Deploy → Monitor → Retrain**.
  - Traditional ML fails from silent model staleness, data drift, manual handoffs, untracked experiments, and environment mismatch ("works in my notebook").
  - DevOps versions code and monitors uptime; MLOps versions **code + data + models + environment** and monitors **predictions and drift**.
- **Demo (run: agent):** show what the finished system looks like up front (`fraud_system/train.py` artifacts + running API health).
  ```bash
  curl -s http://localhost:8000/health
  cat artifacts/eval_report.json          # PowerShell: Get-Content artifacts/eval_report.json
  ```
  **Point out:** the live model already carries a traceable `version` (`v1-<data_sha256>-C1.0`) and passed an automated promotion gate before reaching `/health`.
- **Ask:**
  - Q: Why is a model with 99.8% accuracy often useless for credit-card fraud? — A: If only 0.2% of transactions are fraud, predicting "legit" for everything scores 99.8% accuracy and catches zero fraud.
  - Q: Name three things MLOps adds beyond standard DevOps. — A: Data versioning, model registry/versioning, and data/model drift monitoring (plus continuous retraining).
- **Done when:** candidates can sketch the 6 lifecycle stages for Fraud Detection.

### Beat 1.2 — Why Untracked Experiments Become Archaeology
- **Slides:** 4, 8, 67–68, 116
- **Say:**
  - Changing hyperparameters (`C`, `threshold`) or train/test split seeds in a notebook overwrites memory—last week's best score becomes impossible to rebuild.
  - Reproducibility requires four pillars together: **Code + Data + Parameters + Environment**. Missing any one breaks reruns.
- **Demo (run: agent):** run the same untracked script twice without fixed seeds, then compare with `--fix-seed 42`.
  ```bash
  python demos/m01_01_unreproducible.py
  python demos/m01_01_unreproducible.py --fix-seed 42
  ```
  **Point out:** without a fixed seed, Run A and Run B silently produce different recall and F1; even with `--fix-seed 42`, nothing recorded what `C`, threshold, or dataset produced the numbers.
- **Ask:**
  - Q: A model scored best last week, but today's rerun gives a different score. What was missing? — A: Tracking: parameters, random seed, code commit, data version, and environment were not recorded together.
  - Q: Is setting `random_state=42` enough for reproducibility? — A: No; you still need the exact dataset snapshot, code version, hyperparameters, and library versions.
- **Done when:** they can name the four pillars of reproducibility.

### Beat 1.3 — Parameterized Training & Fraud Metrics
- **Slides:** 62, 69–71, 120, 126–127, 140
- **Say:**
  - Hyperparameters and thresholds belong in config (`params.yaml`) and CLI overrides, never hardcoded inside scripts.
  - **Parameters** = knobs turned *before* training (`C`, `threshold`, `class_weight`); **Metrics** = grades measured *after* training (`precision`, `recall`, `f1`, `roc_auc`, `pr_auc`).
  - Lowering the decision threshold raises Recall (catches more fraud) at the cost of Precision (more false alarms).
- **Demo (run: agent):** inspect `params.yaml` and compare two tracked Fraud runs at different `C` and `threshold`.
  ```bash
  cat params.yaml                         # PowerShell: Get-Content params.yaml
  python demos/m01_02_mlflow_tracking.py
  python demos/m01_02_mlflow_tracking.py --threshold 0.60
  ```
  **Point out:** `m01_02` logs both `C=0.1` and `C=2.0` against the exact same `data_sha256`; raising `--threshold` from `0.35` to `0.60` drops Recall and shifts Precision/F1 cleanly.
- **Ask:**
  - Q: Parameters vs metrics—how do you tell them apart? — A: Parameters are inputs/knobs chosen before training; metrics are evaluation outcomes computed after.
  - Q: In fraud detection, what happens if we raise the probability threshold from `0.35` to `0.85`? — A: Precision tends to rise (fewer false alarms) while Recall drops (more missed fraud).
- **Done when:** they can explain the Precision/Recall threshold trade-off.

### Beat 1.4 — MLflow Tracking & Comparing Runs
- **Slides:** 65–66, 77–83, 102–105, 117, 146–147
- **Say:**
  - An MLflow **Run** is one page in the lab notebook: `mlflow.log_params()`, `mlflow.log_metrics()`, `mlflow.log_artifacts()`, `mlflow.sklearn.log_model()`, plus tags (`git_sha`, `data_sha256`).
  - MLflow saves `MLmodel` (format spec), `conda.yaml`/`requirements.txt` (environment), serialized model weights, params, and metrics together.
  - **MLflow does not replace Git:** it records the `git_sha` tag pointing back to the exact commit.
- **Demo (run: instructor):** open MLflow UI (`http://localhost:5000`), click experiment `fraud-detection-mlops`, select two runs, and click **Compare** to view parallel coordinates and param/metric diffs. Inspect `Artifacts -> reports/` and `Artifacts -> model/MLmodel`.
- **Demo (run: agent):** inspect the exact lineage tags written by `fraud_system/train.py`.
  ```bash
  cat artifacts/metrics.json              # PowerShell: Get-Content artifacts/metrics.json
  ```
  **Point out:** `git_sha`, `data_sha256`, `n_features`, `n_train`, and `n_test` are captured automatically alongside `precision`, `recall`, `f1`, `roc_auc`, and `pr_auc`.
- **Ask:**
  - Q: Does MLflow replace Git for source code? — A: No; MLflow logs the `git_sha` tag and artifacts, while Git owns source-code history.
  - Q: Why does MLflow store `conda.yaml` / `requirements.txt` inside the `model/` artifact folder? — A: So anyone loading the model later knows the exact library versions needed to run it.
- **Done when:** every candidate has compared two runs in the MLflow UI or `metrics.json`.

### Beat 1.5 — The MLflow Model Registry (Stages, Aliases & Lineage)
- **Slides:** 84–88, 118, 148–149
- **Say:**
  - Tracking is every messy draft in the lab notebook; the **Model Registry** is the signed trophy shelf for approved versions (`v1`, `v2`).
  - Models move through lifecycle stages (`Staging` → `Production` → `Archived`) or modern aliases (`@staging`, `@production`, `@challenger`, `@champion`).
  - Every registered version links back to its exact `run_id`, parameters, metrics, and dataset hash.
- **Demo (run: agent):** register and promote a model version, then test holding at `Staging`.
  ```bash
  python demos/m01_03_registry_promotion.py --stage Staging
  python demos/m01_03_registry_promotion.py --stage Production
  ```
  **Point out:** `fraud_system/train.py` sets both the alias (`@staging`/`@production`) and stage transition (`Staging`/`Production`), archiving prior Production versions automatically.
- **Demo (run: instructor):** in MLflow UI (`http://localhost:5000`) click **Models -> `fraud-detector`**, show version numbers, aliases, and click through `Source Run` back to the training metrics.
- **Ask:**
  - Q: What does the Model Registry add over a shared folder of `model_final_v2.pkl` files? — A: Monotonic versioning, stage/alias governance (`Staging` vs `Production`), and auditable lineage back to the exact `run_id`, code, and data.
  - Q: Why promote to `Staging` before `Production`? — A: To run integration, latency, and validation checks in a production-like environment before exposing users to a bad model.
- **Done when:** they can trace a registered `fraud-detector` version back to its `run_id` and `data_sha256`.

---

## Exercise (candidates, ~20 min)
1. Run two tracked training runs with different regularization (`--C 0.2` and `--C 5.0`) and a custom threshold (`--threshold 0.50`) using `python -m fraud_system.train --data data/transactions.csv --params params.yaml --C ... --threshold ...`.
2. Open the MLflow UI (`http://localhost:5000`) or inspect `artifacts/metrics.json` and compare `precision`, `recall`, and `f1` between the two runs.
3. Register the better run (`--register --promote Staging`) and write down its `run_id`, `version`, `git_sha`, and `data_sha256`.
*Stretch:* Inspect `fraud_system/train.py` and explain how `_try_log_mlflow` handles both MLflow aliases and legacy stage transitions.

## Done-check
1. Explain the 6 stages of the ML lifecycle for Fraud Detection.
2. Explain why 99.8% accuracy is misleading on imbalanced fraud data.
3. Distinguish parameters from metrics, and Tracking from Registry.
4. Name the 4 pillars required for reproducibility.
5. Trace a registered model version back to its run and dataset hash.

## Clean-up
Restore baseline artifacts if `params.yaml` or custom threshold runs overwrote `artifacts/`:
```bash
python -m fraud_system.train --data data/transactions.csv --params params.yaml
```
