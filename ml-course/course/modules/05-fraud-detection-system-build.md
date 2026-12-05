# Module 5 (Day 5 — Friday) — Worked Template Build: MLOps Fraud Detection System

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF; slide numbers below).
**Story anchor:** *The lab notebook, the time machine, the restaurant, and the lighthouse — wired into one end-to-end Fraud Detection system.*
Time: about 90–120 minutes with worked build walkthrough, live fault diagnosis, and end-of-week verification.

## Objectives
Trace and execute the complete **MLOps Fraud Detection System** end to end — DVC data/pipeline versioning, shared feature engineering (`features.py`), Logistic Regression training & MLflow tracking/registry, automated evaluation gates & CI/CD (`evaluate.py` + `ml-course-ci.yml`), FastAPI + Docker serving, monitoring & drift detection, retraining triggers, and live fault diagnosis — culminating in the **PM End-of-Week Outcome**.

## Stack requirements
- Fraud API + MLflow running (`scripts/setup.sh` / `scripts/setup.ps1`), plus clean baseline via `bash scripts/fix.sh` (or `powershell -File scripts/fix.ps1`).
- Optional Prometheus (`:9090`) via `docker compose -f docker-compose.yml -f docker-compose.monitoring.yml up -d`.

---

### Beat 5.1 — Worked System Architecture & End-to-End Request Trace
- **Slides:** 16, 177, 218–219 · NEW slide: "One transaction trace: Client → Pydantic → `features.py` → Model → `DriftMonitor` → Prometheus"
- **Say:**
  - Today we wire every component from Monday–Thursday into one working **Fraud Detection System**:
    1. **Data & Pipeline Lineage (Day 2):** `data_gen.py` + `dvc.yaml` produces versioned `transactions.csv` (`data_sha256`).
    2. **Feature Parity (Day 2):** `engineer_features()` in `fraud_system/features.py` transforms 8 raw fields into 12 features identically in training and serving.
    3. **Model & Registry (Day 1):** `train.py` fits `StandardScaler` + `LogisticRegression`, logs params/metrics/`reference_stats.json` to MLflow, and registers `fraud-detector`.
    4. **Evaluation Gate & CI/CD (Day 5):** `evaluate.py` gates promotion (`PROMOTE` / `HOLD`) inside `ml-course-ci.yml`.
    5. **Serving & Rollback (Day 3):** Docker + FastAPI `lifespan` serves `/v1/predict` (`200`/`422`), `/health`, and `/v1/rollback`.
    6. **Monitoring & Drift (Day 4):** `DriftMonitor` tracks PSI/KS, latency, errors, `/v1/feedback` recall, and `/metrics` for Prometheus.
- **Demo (run: agent):** send one request and inspect `/v1/model-info` and `/v1/monitor/drift` right after.
  ```bash
  curl -s -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" \
    -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'
  curl -s http://localhost:8000/v1/monitor/drift | python -c "import sys,json; d=json.load(sys.stdin); print('reqs:', d['total_requests'], 'p95_ms:', d['latency_p95_ms'], 'status:', d['overall_status'])"
  ```
  **Point out:** every single prediction increments `total_requests`, updates `latency_p95_ms`, feeds the per-feature PSI/KS window, and carries `model_version` back to the caller.
- **Ask:**
  - Q: Which two modules import `fraud_system/features.py`, and why? — A: `train.py` and `serve.py`, to guarantee zero training-serving feature skew.
- **Done when:** candidates can narrate all 6 layers from `data_gen` to Prometheus without notes.

### Beat 5.2 — Evaluation Gates & ML CI/CD (`evaluate.py` + `ml-course-ci.yml`)
- **Slides:** 21–22, 120–127, 140, 148, 165–171, 213–214
- **Say:**
  - Before deploying a retrained model, run an automated gate that returns exit code `0` (`PROMOTE`) or `1` (`HOLD`) so bad models block CI/CD automatically.
  - **Real-world lesson:** `fraud_system/evaluate.py` checks `recall >= min_recall_gate` (`0.70`), while Slide 213 highlights comparing `new_f1 > prod_f1` so a model can't "cheat" Recall by flagging 90% of legitimate users!
  - **ML CI/CD (`course/examples/ml-course-ci.yml`):** installs deps → runs `dvc repro` (`data_gen` → `train` → `evaluate`) → runs `pytest tests/ -v` → builds the Docker image.
- **Demo (run: agent):** run the worked end-to-end pipeline script (`m05_01_fraud_end_to_end.py`), inspect `ml-course-ci.yml`, and test a failing evaluation gate.
  ```bash
  python demos/m05_01_fraud_end_to_end.py
  cat course/examples/ml-course-ci.yml    # PowerShell: Get-Content course/examples/ml-course-ci.yml
  python -c "import pathlib, tempfile; p = pathlib.Path(tempfile.gettempdir()) / 'strict.yaml'; p.write_text('monitoring:\n  min_recall_gate: 1.01\n'); print(p)"
  ```
  Then test failing gate cleanly with `python -m fraud_system.evaluate` (or `pytest tests/test_features_and_data.py -v` which asserts `returncode == 1` and `"HOLD"`).
  **Point out:** notice `metrics.json` shows `recall: 1.0`, `precision: 0.0876`, `f1: 0.161` (`class_weight: balanced` at `threshold: 0.35`). The single-metric recall gate says `PROMOTE` (`exit=0`), whereas a strict gate returns `HOLD` (`exit=1`)—stopping CI/CD before deployment.
- **Ask:**
  - Q: Name two checks in an ML CI pipeline (`ml-course-ci.yml`) that don't exist in a normal web-app CI pipeline. — A: Reproducing the data/training pipeline (`dvc repro`) and enforcing model metric gates (`evaluate.py`).
  - Q: What risk does a Recall-only gate create? — A: A model or low threshold that flags nearly everything as fraud scores 100% Recall while flooding users with false positives (low Precision/F1).
- **Done when:** candidates can trace `ml-course-ci.yml` and explain how `evaluate.py` blocks bad promotions.

### Beat 5.3 — Closed Feedback Loop & Retraining Triggers
- **Slides:** 197–221 (focus on 198, 206, 210–216, 220–221)
- **Say:**
  - Three defensible retraining triggers (Slide 210):
    1. **Scheduled:** e.g., every 7 or 30 days on fresh data.
    2. **Metric-based:** `live_recall < 0.70`, `F1` drops, or `p95 > 200ms`.
    3. **Data-based:** `PSI >= 0.25` sustained across production traffic.
  - **Closed loop:** Monitor → Alert → Collect & version new data (DVC) → Retrain & log (MLflow) → Compare against Production (`evaluate.py`) → Staging check → Promote or Rollback.
  - Never auto-promote a retrained model blindly—only promote if it passes the evaluation gate and Staging checks!
- **Demo (run: agent):** run the full `dvc.yaml` pipeline + MLflow registration on `v1` data.
  ```bash
  python -m fraud_system.data_gen --version v1 --out data/transactions.csv
  python -m fraud_system.train --data data/transactions.csv --params params.yaml --register --promote Production
  python -m fraud_system.evaluate --metrics artifacts/metrics.json --params params.yaml --out artifacts/eval_report.json
  ```
  **Point out:** one command chain generates versioned data, fits the shared `features.py` pipeline, logs `git_sha` + `data_sha256` + `reference_stats.json` to MLflow, registers `fraud-detector`, and writes `eval_report.json`.
- **Ask:**
  - Q: Name the three types of retraining triggers. — A: Scheduled, metric-based, and data-drift-based.
  - Q: After retraining on drifted data, should you deploy straight to Production? — A: No; pass the evaluation gate (`evaluate.py`), validate in Staging, and keep rollback ready.
- **Done when:** they can draw the closed feedback loop from alert back to Staging promotion.

### Beat 5.4 — Break It, Diagnose It (5-Fault Live Lab)
- **Slides:** none (live troubleshooting lab)
- **Say:** the instructor injects one fault at a time using `scripts/break.sh <fault>` (or `scripts/break.ps1 -Fault <fault>`). Give the room **only the symptoms/evidence first** (`/health`, `/v1/predict`, `/v1/monitor/drift`, `/metrics`) and let them diagnose the failing layer before running `scripts/fix.*`.
- **Demo (run: agent):** inject one fault at a time, inspect evidence, let the room diagnose, then run `scripts/fix.sh` (or `fix.ps1`).
  ```bash
  # 1. data-drift -> evidence: /health 200, /v1/predict 200, /v1/monitor/drift ALERT with DATA_DRIFT & max_psi >= 0.25
  bash scripts/break.sh data-drift
  curl -s http://localhost:8000/v1/monitor/drift | python -c "import sys,json; d=json.load(sys.stdin); print(d['overall_status'], d['max_psi'], d['alerts'])"

  # 2. concept-drift -> evidence: max_psi < 0.25 (calm inputs!), yet ALERT with CONCEPT_DRIFT (live_recall < 0.70)
  bash scripts/fix.sh && bash scripts/break.sh concept-drift
  curl -s http://localhost:8000/v1/monitor/drift | python -c "import sys,json; d=json.load(sys.stdin); print(d['overall_status'], 'psi:', d['max_psi'], 'recall:', d['live_recall'], d['alerts'])"

  # 3. bad-schema -> evidence: /health returns 503 degraded; POST /v1/predict returns 500 schema mismatch; error_rate rises
  bash scripts/fix.sh && bash scripts/break.sh bad-schema
  curl -si http://localhost:8000/health
  curl -si -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'

  # 4. latency-spike -> evidence: /health 200, /v1/predict 200, yet latency_ms >= 250ms & HIGH_LATENCY p95 > 200ms alert
  bash scripts/fix.sh && bash scripts/break.sh latency-spike
  curl -s -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'

  # 5. bad-threshold -> evidence: /health 200, /v1/predict 200, but threshold=0.99 flags risky tx as LOW / not fraud!
  bash scripts/fix.sh && bash scripts/break.sh bad-threshold
  curl -s -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'

  bash scripts/fix.sh
  ```
  **Point out (instructor answers, hold until asked):**
  - `data-drift`: input distribution shifted (`P(X)`), caught by PSI/KS before labels arrive.
  - `concept-drift`: input distribution calm (`P(Y|X)` shifted), caught only via ground-truth recall.
  - `bad-schema`: upstream feature mismatch breaks inference (`503`/`500`, `HIGH_ERROR_RATE`).
  - `latency-spike`: HTTP `200`, but SLA breached (`p95 > 200ms`, `HIGH_LATENCY`).
  - `bad-threshold`: silent business failure—model returns `200`, `threshold=0.99` misses fraud completely (fixed by threshold/config rollback!).
- **Ask:**
  - Q: Which fault breaks silently with HTTP `200 OK`, normal `max_psi`, and normal latency? — A: `bad-threshold` (and `concept-drift` until delayed labels arrive).
- **Done when:** the room diagnoses at least 4 of the 5 faults from evidence before running `scripts/fix.*`.

### Beat 5.5 — PM End-of-Week Outcome & Capstone Extension
- **Slides:** 221 · NEW slide: "PM End-of-Week Outcome: 4 demonstrable checks"
- **Say:**
  - Every candidate proves readiness through four live, working outcomes on their own cloned repo:
    1. **Tracked MLflow experiment + registered model** (`fraud-detector` with params, metrics, artifacts, `git_sha`, `data_sha256`).
    2. **DVC-versioned dataset + reproducible pipeline** (`dvc repro` / byte-exact rollback).
    3. **Model served through FastAPI inside Docker** (`/health` `200`, valid `/v1/predict` `200`, invalid `/v1/predict` `422`, `/v1/rollback`).
    4. **Monitoring detecting injected drift** (`HEALTHY -> ALERT` on injected drift, plus clean reset).
- **Done when:** every candidate has verified all 4 end-of-week outcomes.

---

## Exercise / Capstone Project (candidates, ~45 min)
Extend the **Fraud Detection System** end to end and verify all 4 PM End-of-Week Outcomes:
1. **Feature engineering (Day 2 parity):** Add a new engineered feature (e.g., `is_high_velocity` = `tx_velocity_24h >= 5`) in `fraud_system/features.py` (updating `ENGINEERED_FEATURES`).
2. **DVC + MLflow + Gate (Days 1, 2, 5):** Re-run the pipeline (`dvc repro`), log & register a comparison run (`python -m fraud_system.train --data data/transactions.csv --params params.yaml --register --promote Staging`), and verify `evaluate.py` returns `PROMOTE`.
3. **FastAPI + Docker (Day 3):** Rebuild/restart (`docker compose up --build -d` or local `uvicorn`), run `pytest tests/ -v`, verify `POST /v1/predict` (`200` and `422`), and confirm `/v1/model-info` lists your new feature.
4. **Monitoring + Fault Lab (Days 4 & 5):** Inject `data-drift` (`scripts/break.sh data-drift` or `break.ps1 data-drift`), inspect `/v1/monitor/drift`, restore with `scripts/fix.*`, and write a 1-page request trace from `data_gen` to Prometheus.

## Rubric
- Training-serving feature parity maintained (`features.py` shared, no skew)
- Reproducible DVC pipeline + MLflow lineage (`git_sha`, `data_sha256`)
- Passing `evaluate.py` gate, FastAPI status codes (`200`, `422`, `500`, `503`), and `pytest tests/ -v`
- Accurate diagnosis of data drift vs concept drift vs operational faults
- All 4 PM End-of-Week Outcomes demonstrated live

## Done-check (Closed-Book Self-Test)
1. Name the four things reproducibility requires.
2. DVC vs MLflow—who owns what?
3. Why validate inputs at the serving API, and how do you roll back quickly?
4. Data drift vs concept drift—give one fraud example of each.
5. What makes an alert useful rather than noise?
6. Diagnose a fault when `/health` is `200`, `/v1/predict` is `200`, `max_psi` is `0.04`, and missed fraud spikes.

## Clean-up
```bash
bash scripts/fix.sh   # or: powershell -File scripts/fix.ps1
```
