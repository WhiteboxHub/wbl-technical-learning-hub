# Student Guide — Production ML & MLOps

Clone this repository and use it every day (**Monday–Friday**) to learn, run experiments, deploy the Fraud Detection API, monitor drift, and practice with AI coaching prompts.

---

## 1. What you will learn (Monday–Friday)
| Day | Module | Main Topic | Files & Demos You Will Practice |
|---|---|---|---|
| **Mon** | **1** | ML Lifecycle + MLflow Experiment Tracking | `fraud_system/train.py`, `params.yaml`, `demos/m01_*` |
| **Tue** | **2** | DVC + Data and Pipeline Versioning | `dvc.yaml`, `dvc.lock`, `fraud_system/features.py`, `demos/m02_*` |
| **Wed** | **3** | **Model Deployment: FastAPI + Docker** | `fraud_system/serve.py`, `Dockerfile`, `docker-compose.yml`, `postman/`, `demos/m03_*` |
| **Thu** | **4** | **Monitoring + Drift Detection** | `fraud_system/monitor.py`, `web/index.html`, `monitoring/`, `demos/m04_*` |
| **Fri** | **5** | **Worked Template Build — MLOps Fraud Detection System** | `fraud_system/evaluate.py`, `course/examples/ml-course-ci.yml`, `scripts/break.*`, `demos/m05_01` |

---

## 2. Clone & get your laptop ready (before class)
You need:
- **Docker Desktop** (recommended, https://www.docker.com/products/docker-desktop/) **or** **Python 3.10+** & **Git**
- A terminal with `curl` (macOS/Linux have it; on Windows use PowerShell or Git Bash)
- A modern browser (Chrome, Edge, or Firefox) · Optional: Postman

Then:
1. Clone the repository and open the `ml-course/` folder in a **new AI session** so setup/practice skills load. Say **"set up my environment"**, **or** run one of the setup commands directly:
   - **Windows PowerShell (Docker):** `powershell -File scripts/setup.ps1`
   - **Windows PowerShell (Local Python):** `powershell -File scripts/setup.ps1 -Local` then `.\.venv\Scripts\Activate.ps1`
   - **macOS / Linux / Git Bash (Docker):** `bash scripts/setup.sh`
   - **macOS / Linux (Local Python):** `bash scripts/setup.sh --local` then `. .venv/bin/activate`
2. Verify the stack is healthy and score your first transaction:
   ```bash
   curl -i http://localhost:8000/health
   curl -i -X POST http://localhost:8000/v1/predict \
     -H "Content-Type: application/json" \
     -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'
   ```
3. Open **http://localhost:8000** (Fraud Console), **http://localhost:8000/docs** (Swagger UI), and **http://localhost:5000** (MLflow UI if using Docker).
4. Run the test suite: `pytest tests/ -v`.

---

## 3. Fraud API quick reference
Base URL: `http://localhost:8000`

| Method | Path | What it does |
|---|---|---|
| `GET` | `/` | Fraud Console UI (live scoring, drift buttons, PSI/KS table) |
| `GET` | `/health` | Liveness + active `model_version` (`503` when `bad-schema` is injected) |
| `GET` | `/v1/model-info` | Active `model_version`, `threshold`, `params`, `metrics`, 12 `features` |
| `POST` | `/v1/predict` | Score a transaction (`200` JSON or `422` Pydantic validation error) |
| `POST` | `/v1/feedback` | Score a transaction + attach delayed `actual_is_fraud` (`0` or `1`) |
| `POST` | `/v1/rollback` | Change `threshold` or restore baseline (`{"restore_baseline": true}`) |
| `GET` | `/v1/monitor/drift` | Live PSI, KS p-value, `latency_p95_ms`, `live_recall`, `alerts` |
| `POST` | `/v1/monitor/simulate` | Generate clean, `data_drift`, or `concept_drift` batches |
| `POST` | `/v1/monitor/reset` | Clear the 300-sample monitoring window |
| `GET` | `/metrics` | Prometheus metrics (`fraud_requests_total`, `fraud_max_psi`, etc.) |

---

## 4. Cheat sheet (Deployment, Monitoring & Drift)

**Transaction input contract (`TransactionIn`)**
- `amount > 0` (`<= 1,000,000`) · `hour_of_day` (`0..23`) · `merchant_risk_score` (`0.0..1.0`)
- `tx_velocity_24h` (`1..500`) · `distance_from_home_km` (`0..25,000`)
- `is_international` (`0` or `1`) · `card_present` (`0` or `1`) · `account_age_days` (`1..40,000`)

**Drift & Alert thresholds (`params.yaml` / `monitor.py`)**
- **PSI:** `< 0.15` OK · `0.15–0.25` WARN · `>= 0.25` DRIFT_ALERT
- **KS test:** `ks_pvalue < 0.01` with `PSI >= 0.15` → DRIFT_ALERT
- **Concept drift:** `live_recall < 0.70` (with `>= 15` positive labeled samples)
- **Infra alerts:** `latency_p95_ms > 200ms` · `error_rate > 5%`

**Data Drift vs Concept Drift**
- **Data Drift:** inputs `P(X)` shift (e.g., holiday amounts spike), fraud rule stays the same → caught immediately by **PSI / KS**.
- **Concept Drift:** inputs look normal (`max_psi` stays low), but fraud behavior `P(Y|X)` changes → caught by **delayed labels / `/v1/feedback` recall drop**.

**Commands you will use**
```bash
# Score & test validation (Day 3)
curl -i -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":-50,"hour_of_day":27}'
python demos/m03_04_rollback_and_latency.py

# Check drift & reset (Day 4)
curl -s http://localhost:8000/v1/monitor/drift | python -m json.tool
bash scripts/fix.sh      # or: powershell -File scripts/fix.ps1

# Reproduce DVC pipeline, gate & tests (Days 2 & 5)
dvc repro
python -m fraud_system.evaluate --metrics artifacts/metrics.json --params params.yaml --out artifacts/eval_report.json
pytest tests/ -v
```

---

## 5. Starter Exercise (Day 3 Deployment & Day 4 Monitoring)
1. **Deployment (Day 3):** Call `GET /health` and `POST /v1/predict` with a valid transaction (`200`) and an invalid transaction (`422`), then run a threshold rollback round trip via `POST /v1/rollback` (`0.85` → `restore_baseline: true`).
2. **Data Drift (Day 4):** Call `POST /v1/monitor/simulate` with `{"n": 100, "data_drift": true, "seed": 202}` and read `GET /v1/monitor/drift` to name which features triggered `DRIFT_ALERT`.
3. **Concept Drift (Day 4):** Call `POST /v1/monitor/reset`, simulate `{"n": 120, "data_drift": false, "concept_drift": true, "seed": 303}`, and verify why `overall_status` is `ALERT` even when `max_psi < 0.25`.
4. **Reset:** Restore a clean state with `scripts/fix.sh` (or `scripts/fix.ps1`).

---

## 6. Practice Prompts After Class (Select Your Module First)
Inside `ml-course/`, say **"practice"**, **"quiz me"**, **"help with the exercise"**, or **"review my code"** — the AI coach will ask **which Day/Module (1–5)** you want to work on first, or you can copy a day-specific prompt from [Daily Prompts](../course/candidate-prompts.md).

## 7. Troubleshooting
| Problem | What to do |
|---|---|
| `curl: (7) Failed to connect` | Stack isn't running—run `scripts/setup.sh` or `scripts/setup.ps1` |
| Port `5000` busy on macOS | Disable AirPlay Receiver in System Settings |
| Windows `python3` opens Store | Use `python`, `py -3`, or `.\.venv\Scripts\python.exe` |
| `pytest` not found after `-Local` setup | Run `.\.venv\Scripts\Activate.ps1` (Windows) or `. .venv/bin/activate` (macOS/Linux) |
| Old alerts stuck in console | `bash scripts/fix.sh` or `powershell -File scripts/fix.ps1` |
