# Module 6 — Alerting, Retraining Triggers & Fraud System Capstone

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF; slide numbers below).
**Story anchor:** *The lab notebook, the time machine, the restaurant, and the lighthouse — wired into one Fraud Detection system.*
Time: about 90–120 minutes with live fault diagnosis and wrap-up.

## Objectives
Tune alerts to eliminate alarm fatigue; define defensible retraining triggers and safe re-registration loops; trace a single `POST /v1/predict` request end to end across every MLOps layer; and diagnose five live injected faults from observable evidence.

## Stack requirements
- Fraud API + MLflow running (`scripts/setup.sh` / `scripts/setup.ps1`), plus clean baseline via `bash scripts/fix.sh` (or `powershell -File scripts/fix.ps1`).
- Optional Prometheus (`:9090`) via `docker compose -f docker-compose.yml -f docker-compose.monitoring.yml up -d`.

---

### Beat 6.1 — Alerting Without Alarm Fatigue
- **Slides:** 192–196 · NEW slide: "Actionable alerts = threshold + owner + runbook action"
- **Say:**
  - Fifty Slack alerts per day train engineers to mute the channel.
  - Every alert must map to **a real failure condition, an owner, and a concrete action**:
    - `DATA_DRIFT` (`PSI >= 0.25`) → inspect upstream feature pipeline / schedule retrain.
    - `CONCEPT_DRIFT` (`live_recall < 0.70`) → collect recent labeled fraud tactics and retrain/re-tune threshold.
    - `HIGH_LATENCY` (`p95 > 200ms`) → check model load/CPU/worker scaling.
    - `HIGH_ERROR_RATE` (`> 5%`) → check schema mismatch or container health.
- **Demo (run: agent):** compare noisy alerting vs tuned actionable alerts (`m06_01_alert_tuning.py`), and inspect `monitoring/alerts.yml`.
  ```bash
  python demos/m06_01_alert_tuning.py --mode noisy
  python demos/m06_01_alert_tuning.py --mode tuned
  cat monitoring/alerts.yml
  ```
  **Point out:** `49` noisy alerts collapse to `3` actionable alerts with explicit remediation steps; `monitoring/alerts.yml` applies the same discipline (`for: 10s` sustained breaches, clear `severity` and `summary`).
- **Ask:**
  - Q: Why add a `for: 10s` duration or minimum sample count (`>= 10` / `>= 15`) before firing an alert? — A: Prevents transient 1-request noise or tiny sample sizes from paging engineers unnecessarily.
- **Done when:** candidates can rewrite two noisy metric alerts into actionable alerts.

### Beat 6.2 — Closed Feedback Loop, Retraining Triggers & Safe Re-Registration
- **Slides:** 197–221 (focus on 198, 206, 210–216, 220–221)
- **Say:**
  - Three defensible retraining triggers (Slide 210):
    1. **Scheduled:** e.g., every 7 or 30 days on fresh data.
    2. **Metric-based:** `live_recall < 0.70`, `F1` drops, or `p95 > 200ms`.
    3. **Data-based:** `PSI >= 0.25` sustained across production traffic.
  - **Closed loop:** Monitor → Alert → Collect & version new data (DVC) → Retrain & log (MLflow) → Compare against Production (`evaluate.py`) → Staging check → Promote or Rollback.
  - Never auto-promote a retrained model blindly—only promote if it beats or meets the production gate!
- **Demo (run: agent):** run the full `dvc.yaml` pipeline end to end on `v1` data to verify every stage from data generation to evaluation report.
  ```bash
  python -m fraud_system.data_gen --version v1 --out data/transactions.csv
  python -m fraud_system.train --data data/transactions.csv --params params.yaml --register --promote Production
  python -m fraud_system.evaluate --metrics artifacts/metrics.json --params params.yaml --out artifacts/eval_report.json
  ```
  **Point out:** one command chain generates versioned data, fits the shared `features.py` pipeline, logs `git_sha` + `data_sha256` + `reference_stats.json` to MLflow, registers `fraud-detector`, and evaluates the promotion gate.
- **Ask:**
  - Q: Name the three types of retraining triggers. — A: Scheduled, metric-based, and data-drift-based.
  - Q: After retraining on drifted data, should you deploy straight to Production? — A: No; pass the evaluation gate (`evaluate.py` / F1 comparison), validate in Staging, and keep rollback ready.
- **Done when:** they can draw the closed feedback loop from alert back to Staging promotion.

### Beat 6.3 — Trace One Fraud Request End to End
- **Slides:** 16, 177, 218–219 · NEW slide: "One transaction trace: Client → Pydantic → `features.py` → Model → `DriftMonitor` → Prometheus"
- **Say:**
  - Walk a single `POST /v1/predict` through every layer of our Fraud Detection system and name which MLOps concept owns each hop:
    1. **Data & Pipeline Lineage (M2):** `data_gen` + `dvc.yaml` created `v1` dataset (`data_sha256`).
    2. **Experiment & Registry (M1, M4):** `train.py` + `evaluate.py` logged metrics to MLflow and verified the gate.
    3. **Container & Startup (M3):** Docker (`Dockerfile`) + FastAPI `lifespan` loaded `model.joblib` and `reference_stats.json` once.
    4. **API Contract (M3):** Pydantic `TransactionIn` validates types/bounds (`422` vs `200`).
    5. **Feature Parity (M2):** `engineer_features()` transforms 8 raw fields into 12 features identically to training.
    6. **Inference & Threshold (M1, M4):** `StandardScaler` + `LogisticRegression` outputs `prob` vs `threshold` (`0.35`, reversible via `/v1/rollback`).
    7. **Monitoring & Metrics (M5, M6):** `DriftMonitor.record_prediction()` updates PSI/KS/latency sliding windows and `/metrics` for Prometheus.
- **Demo (run: agent):** send one request and inspect `/v1/model-info`, `/v1/monitor/drift`, and `/metrics` right after.
  ```bash
  curl -s -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" \
    -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'
  curl -s http://localhost:8000/v1/monitor/drift | python -c "import sys,json; d=json.load(sys.stdin); print('reqs:', d['total_requests'], 'p95_ms:', d['latency_p95_ms'], 'status:', d['overall_status'])"
  ```
  **Point out:** every single prediction increments `total_requests`, updates `latency_p95_ms`, feeds the per-feature PSI/KS window, and carries `model_version` back to the caller.
- **Ask:**
  - Q: Which two modules import `fraud_system/features.py`, and why? — A: `train.py` and `serve.py`, to guarantee zero training-serving feature skew.
- **Done when:** candidates can narrate all 7 hops without notes.

### Beat 6.4 — Break It, Diagnose It (Live Fault Lab)
- **Slides:** none (live troubleshooting lab)
- **Say:** the instructor injects one fault at a time using `scripts/break.sh <fault>` (or `break.ps1`). Give the room **only the symptoms/evidence first** (`/health`, `/v1/predict`, `/v1/monitor/drift`, `/metrics`) and let them diagnose the failing layer before running `scripts/fix.*`.
- **Demo (run: agent):** inject one fault at a time, inspect evidence, let the room diagnose, then run `scripts/fix.sh`.
  ```bash
  # 1. data-drift -> evidence: /health 200, /v1/predict 200, /v1/monitor/drift ALERT with DATA_DRIFT & max_psi >= 0.25
  bash scripts/break.sh data-drift
  curl -s http://localhost:8000/v1/monitor/drift | python -c "import sys,json; d=json.load(sys.stdin); print(d['overall_status'], d['max_psi'], d['alerts'])"

  # 2. concept-drift -> evidence: max_psi < 0.25 (calm inputs!), yet ALERT with CONCEPT_DRIFT (live_recall < 0.70)
  bash scripts/fix.sh && bash scripts/break.sh concept-drift
  curl -s http://localhost:8000/v1/monitor/drift | python -c "import sys,json; d=json.load(sys.stdin); print(d['overall_status'], 'psi:', d['max_psi'], 'recall:', d['live_recall'], d['alerts'])"

  # 3. bad-schema -> evidence: /health returns 503 degraded; POST /v1/predict returns 500 schema mismatch; error_rate rises
  bash scripts/fix.sh && bash scripts/break.sh bad-schema
  curl -si http://localhost:8000/health | head -1
  curl -si -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}' | head -6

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

### Beat 6.5 — Final Exit Gate & Capstone Project
- **Slides:** 221 · NEW slide: "Exit Gate: 4 demonstrable outcomes"
- **Say:**
  - There are **no invented numeric pass thresholds**—readiness is proven by four live, working outcomes on the candidate's own machine:
    1. **Tracked MLflow experiment + registered model** (`fraud-detector` with params, metrics, artifacts, `git_sha`, `data_sha256`).
    2. **DVC-versioned dataset + reproducible pipeline** (`dvc repro` / byte-exact rollback).
    3. **Model served in Docker behind FastAPI** (`/health` `200`, valid `/v1/predict` `200`, invalid `/v1/predict` `422`, `/v1/rollback`).
    4. **Monitoring detecting live drift** (`HEALTHY -> ALERT` on injected drift, plus clean reset).
- **Done when:** every candidate knows the 4 Exit Gate outcomes and rubric.

---

## Exercise / Capstone Project (candidates, ~40 min)
Extend the **Fraud Detection System** end to end with one new feature or operational safeguard:
1. Add a new engineered feature (e.g., `is_high_velocity` = `tx_velocity_24h >= 5`) in `fraud_system/features.py` (preserving training-serving parity).
2. Re-run the DVC pipeline (`dvc repro`) and log a comparison run in MLflow (`fraud_system/train.py --register --promote Staging`).
3. Verify `evaluate.py`, `pytest tests/ -v`, and `POST /v1/predict` (`200` and `422`) against the container.
4. Inject `data-drift` (`scripts/break.sh data-drift`), inspect `/v1/monitor/drift`, restore with `scripts/fix.sh`, and write a short 1-page trace of a `/v1/predict` request.

## Rubric
- Training-serving feature parity maintained (`features.py` shared, no skew)
- Reproducible DVC pipeline + MLflow lineage (`git_sha`, `data_sha256`)
- Correct FastAPI status codes (`200`, `422`, `500`, `503`) and passing `pytest`
- Accurate diagnosis of data drift vs concept drift vs operational faults
- Clear end-to-end request trace

## Done-check (Closed-Book Self-Test)
1. Name the four things reproducibility requires.
2. DVC vs MLflow—who owns what?
3. Why validate inputs at the serving API?
4. Data drift vs concept drift—give one fraud example of each.
5. What makes an alert useful rather than noise?
6. Diagnose a fault when `/health` is `200`, `/v1/predict` is `200`, `max_psi` is `0.04`, and missed fraud spikes.

## Clean-up
```bash
bash scripts/fix.sh   # or: powershell -File scripts/fix.ps1
```
