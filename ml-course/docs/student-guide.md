# Student Guide — Production ML & MLOps

You will learn end-to-end MLOps by building, serving, monitoring, and debugging a **Credit-Card Fraud Detection System** locally on your own laptop.

---

## 1. What you will learn
| # | Module | You will be able to… |
|---|---|---|
| 1 | ML Lifecycle & MLflow | Track params/metrics/artifacts, avoid the accuracy trap, register & promote models |
| 2 | Data Versioning & DVC | Version datasets with `.dvc`, roll back byte-for-byte, run `dvc repro`, enforce feature parity |
| 3 | Model Deployment: FastAPI & Docker | Serve validated predictions (`200` / `422`), containerize with Docker, measure `p95` latency |
| 4 | Evaluation Gates, CI/CD & Rollback | Gate promotions with `evaluate.py`, trace CI/CD, execute fast `/v1/rollback` |
| 5 | Monitoring & Drift Detection | Distinguish Data Drift vs Concept Drift, read PSI/KS, record delayed labels, scrape `/metrics` |
| 6 | Alerting, Retraining & Capstone | Tune actionable alerts, trace a request across all 7 layers, diagnose 5 live system faults |

---

## 2. Get your laptop ready (before class)
You need:
- **Docker Desktop** (recommended, https://www.docker.com/products/docker-desktop/) **or** **Python 3.10+** & **Git**
- A terminal with `curl` (macOS/Linux have it; on Windows use PowerShell or Git Bash)
- A modern browser (Chrome, Edge, or Firefox) · Optional: Postman

Then:
1. Open the `ml-course/` folder in a **new AI session** so setup/practice skills load, and say **"set up my environment"**, **or** run one of the setup commands directly:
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
# Score & test validation
curl -i -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":-50,"hour_of_day":27}'

# Check drift & reset
curl -s http://localhost:8000/v1/monitor/drift | python -m json.tool
bash scripts/fix.sh      # or: powershell -File scripts/fix.ps1

# Reproduce DVC pipeline & run tests
dvc repro
pytest tests/ -v
```

---

## 5. Starter Exercise (Modules 3 & 5)
1. Call `GET /health` and `POST /v1/predict` with a valid transaction (`200`) and an invalid transaction (`422`).
2. Call `POST /v1/monitor/simulate` with `{"n": 100, "data_drift": true, "seed": 202}` and read `GET /v1/monitor/drift` to name which features triggered `DRIFT_ALERT`.
3. Call `POST /v1/monitor/reset`, simulate `{"n": 120, "data_drift": false, "concept_drift": true, "seed": 303}`, and verify why `overall_status` is `ALERT` even when `max_psi < 0.25`.
4. Reset back to clean state with `scripts/fix.sh` (or `scripts/fix.ps1`).

---

## 6. Troubleshooting & Practice After Class
| Problem | What to do |
|---|---|
| `curl: (7) Failed to connect` | Stack isn't running—run `scripts/setup.sh` or `scripts/setup.ps1` |
| Port `5000` busy on macOS | Disable AirPlay Receiver in System Settings |
| Windows `python3` opens Store | Use `python`, `py -3`, or `.\.venv\Scripts\python.exe` |
| `pytest` not found after `-Local` setup | Run `.\.venv\Scripts\Activate.ps1` (Windows) or `. .venv/bin/activate` (macOS/Linux) |
| Old alerts stuck in console | `bash scripts/fix.sh` or `powershell -File scripts/fix.ps1` |

After class, inside `ml-course/`, say **"quiz me"**, **"help with the exercise"**, **"review my code"**, or **"check my progress on module 3"** (or copy prompts from [Candidate Prompts](../course/candidate-prompts.md)).
