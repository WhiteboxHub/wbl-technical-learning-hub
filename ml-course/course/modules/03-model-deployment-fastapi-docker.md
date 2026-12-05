# Module 3 (Day 3 — Wednesday) — Model Deployment: FastAPI + Docker

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF; slide numbers below).
**Story anchor:** *The restaurant opens: the recipe leaves the test kitchen, survives paying customers, and always has a 10-second reverse gear.*
Time: about 90–120 minutes with demos and questions.

## Objectives
Choose between real-time REST, batch, and streaming serving; wrap an ML model in FastAPI with startup `lifespan` loading, `/health`, and `/v1/` endpoint versioning; enforce strict Pydantic input contracts (`200` vs `422`) to prevent silent model corruption; containerize with Docker (`Dockerfile` + `docker compose`); execute fast rollback (`/v1/rollback` + MLflow alias + image tag); and measure `p50`/`p95` latency and throughput.

## Stack requirements
- Docker stack running (`bash scripts/setup.sh` or `powershell -File scripts/setup.ps1`) so `fraud-api` is live on `http://localhost:8000` (or local `uvicorn fraud_system.serve:app --port 8000`).
- Postman collection available at `postman/fraud.postman_collection.json`.

---

### Beat 3.1 — Serving Patterns: Real-Time REST vs Batch vs Streaming
- **Slides:** 150–153
- **Say:**
  - A model sitting in a notebook or `.joblib` file creates zero business value until it is served.
  - **Real-time (Online REST API):** `<100ms` per request when a user or checkout terminal waits for an answer right now (fraud check, search ranking).
  - **Batch (Offline):** scheduled jobs scoring millions of rows overnight when predictions can wait (monthly churn, nightly credit risk).
  - **Streaming:** event-by-event scoring from Kafka/queues for continuous telemetry/clickstreams.
- **Demo (run: agent):** score a single checkout transaction in real time against the live Fraud API.
  ```bash
  curl -si -X POST http://localhost:8000/v1/predict \
    -H "Content-Type: application/json" \
    -d '{"amount":2400,"hour_of_day":1,"merchant_risk_score":0.85,"tx_velocity_24h":6,"distance_from_home_km":410,"is_international":1,"card_present":0,"account_age_days":45}'
  ```
  **Point out:** HTTP `200 OK`, JSON body with `is_fraud`, `fraud_probability`, `threshold`, `risk_band`, `model_version`, and single-digit `latency_ms`—fast enough for a live card swipe.
- **Ask:**
  - Q: Card swiped at a terminal right now—REST API or nightly batch? — A: Real-time REST API; by midnight the fraudulent purchase is already gone.
  - Q: Monthly customer churn scores for 2 million accounts—REST API or batch? — A: Batch; cheaper, simpler, and results don't need millisecond latency.
- **Done when:** candidates can match three business scenarios to REST, batch, or streaming.

### Beat 3.2 — Anatomy of a FastAPI Model Service (`serve.py`), Health Checks & Versioning
- **Slides:** 154–156 · NEW slide: "`lifespan` startup loading, `/health`, `/v1/` versioning"
- **Say:**
  - **Never load `model.joblib` inside `/predict`**—that reads disk on every HTTP call and kills latency. Load the model once at startup (`lifespan` in `fraud_system/serve.py`).
  - Expose `/health` (liveness/readiness for load balancers & Docker healthchecks), `/v1/model-info` (active version, threshold, feature list), and versioned `/v1/predict`.
  - Compare Slide 156's toy snippet (`pickle.load` at import time, no bounds, raw `prediction[0]`) with production-shaped `fraud_system/serve.py`.
- **Demo (run: agent):** inspect `/health` and `/v1/model-info`, plus run the in-process FastAPI demo with low vs high risk flags.
  ```bash
  curl -s http://localhost:8000/health
  curl -s http://localhost:8000/v1/model-info
  python demos/m03_01_fastapi_service.py
  python demos/m03_01_fastapi_service.py --amount 4500 --risk 0.92
  ```
  **Point out:** `/health` confirms `status: ok` and the loaded `model_version`; `/v1/model-info` exposes all 12 engineered feature names and active threshold (`0.35`); raising `--amount` and `--risk` flips `is_fraud` from `false` to `true`.
- **Ask:**
  - Q: Why load `model.joblib` in FastAPI `lifespan` instead of inside the `predict()` route? — A: Loading from disk per request adds huge latency and memory churn; loading once at startup keeps inference in milliseconds.
  - Q: Why prefix the endpoint with `/v1/predict`? — A: Versioning lets you introduce breaking schema changes in `/v2/` later without breaking existing callers.
- **Done when:** they can name the role of `/health`, `/v1/model-info`, and `lifespan`.

### Beat 3.3 — Schemas & Input Validation as a Bouncer (`200` vs `422`)
- **Slides:** 178 · NEW slide: "Why sklearn doesn't validate domain rules—Pydantic does"
- **Say:**
  - `scikit-learn` happily runs matrix multiplication on `amount = -500` or `hour_of_day = 27` or missing ranges—turning bad upstream data into **silent garbage predictions** (`200 OK`).
  - Pydantic `TransactionIn` acts as the bouncer at the door: enforces types (`Literal[0, 1]`) and domain bounds (`amount > 0`, `0 <= hour_of_day <= 23`, `0 <= merchant_risk_score <= 1`).
  - Invalid input returns HTTP **`422 Unprocessable Entity`** with field-level error details instead of corrupting predictions.
- **Demo (run: agent):** send an invalid transaction to the live API and run `m03_03_validation_vs_corrupt.py`.
  ```bash
  curl -si -X POST http://localhost:8000/v1/predict \
    -H "Content-Type: application/json" \
    -d '{"amount":-50,"hour_of_day":27}'
  python demos/m03_03_validation_vs_corrupt.py
  ```
  **Point out:** FastAPI rejects the payload before `engineer_features()` or `predict_proba()` ever runs, returning `422` and naming both offending fields (`amount`, `hour_of_day`).
- **Ask:**
  - Q: Why doesn't scikit-learn catch `amount = -50` or `hour_of_day = 27` on its own? — A: To NumPy/sklearn, `-50` and `27` are just valid floating-point numbers; Pydantic enforces business/domain constraints.
  - Q: What HTTP status code does FastAPI return when `TransactionIn` validation fails? — A: `422`.
- **Done when:** every candidate has triggered both a `200` and a `422` on `/v1/predict`.

### Beat 3.4 — Containerizing with Docker (`Dockerfile` + `docker compose`)
- **Slides:** 157–158, 161–162
- **Say:**
  - A Docker image packages Python 3.11, pinned dependencies (`requirements.txt`), `fraud_system/`, `web/`, and `uvicorn` so dev, staging, and production run identically.
  - Notice `Dockerfile` copies `requirements.txt` and runs `pip install` **before** copying `fraud_system/`—so code edits reuse the cached dependency layer and rebuild in seconds.
  - `docker-compose.yml` wires `mlflow` (`:5000`) + `fraud-api` (`:8000`), bind-mounts `data/` and `artifacts/`, and adds a container `healthcheck`.
- **Demo (run: agent):** inspect `Dockerfile`, check running containers, and hit the live Dockerized service with `m03_02_docker_predict.py`.
  ```bash
  cat Dockerfile                          # PowerShell: Get-Content Dockerfile
  docker compose ps
  python demos/m03_02_docker_predict.py
  python demos/m03_02_docker_predict.py --low-risk
  ```
  **Point out:** `fraud-api` reports `(healthy)` via `curl -sf http://localhost:8000/health`; `m03_02` talks over real TCP/HTTP to the container, showing `HIGH` vs `LOW` risk predictions.
- **Ask:**
  - Q: Why does `Dockerfile` copy and install `requirements.txt` before `COPY fraud_system ./fraud_system`? — A: Docker layer caching—changing Python source code won't force `pip install` to re-download packages.
  - Q: What is one difference between `m03_01` (`TestClient`) and `m03_02` (`httpx` to `:8000`)? — A: `TestClient` runs in-process in Python; `m03_02` exercises the actual Docker container, network port, and `uvicorn` server.
- **Done when:** they can read `Dockerfile` line by line and explain layer caching.

### Beat 3.5 — Fast Rollback: Threshold, Registry Alias & Container Tag
- **Slides:** 159–160, 172, 215–217 · NEW slide: "Three levels of rollback: config/threshold, MLflow alias, container tag"
- **Say:**
  - **Rollback does NOT mean retraining.** When production misbehaves, recover in seconds at one of three levels:
    1. **Config / threshold rollback:** adjust `threshold` or restore the baseline bundle (`POST /v1/rollback`).
    2. **Registry rollback:** move `@production` alias back to the previous validated MLflow version.
    3. **Infra rollback:** redeploy the previous immutable Docker image tag (`fraud-api:v1.0.2`).
- **Demo (run: agent):** simulate a bad threshold push, verify predictions shift, then roll back via `POST /v1/rollback` (or run `m03_04_rollback_and_latency.py`).
  ```bash
  python demos/m03_04_rollback_and_latency.py
  curl -s -X POST http://localhost:8000/v1/rollback -H "Content-Type: application/json" -d '{"threshold":0.95,"restore_baseline":false}'
  curl -s -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'
  curl -s -X POST http://localhost:8000/v1/rollback -H "Content-Type: application/json" -d '{"restore_baseline":true}'
  ```
  **Point out:** raising the threshold to `0.95` flips `is_fraud` on the exact same transaction; calling `{"restore_baseline": true}` snaps `model_version` and `threshold` (`0.35`) back immediately with zero downtime.
- **Ask:**
  - Q: Why is "retrain a new model" the wrong first response during a live deployment incident? — A: Retraining takes minutes or hours and may fail again; rolling back to a known-good version/threshold restores service in seconds.
  - Q: Name two ways to roll back a deployed ML model. — A: Revert the Docker image tag / container deployment, revert the MLflow `@production` alias, or restore a prior threshold/bundle via `/v1/rollback`.
- **Done when:** every candidate has executed a `/v1/rollback` round trip.

### Beat 3.6 — Latency (`p50`/`p95`), Throughput, Interactive Docs & Postman
- **Slides:** 154, 159–160, 172
- **Say:**
  - FastAPI auto-generates an OpenAPI schema from `TransactionIn` / `PredictionOut` and renders Swagger UI at `/docs`.
  - Track `p50` (median) and `p95` (tail) latency plus throughput (req/s), not just averages—averages hide slow worst-case calls that time out checkout terminals.
  - Scale throughput with multiple `uvicorn`/`gunicorn` workers or horizontal container replicas behind a load balancer.
- **Demo (run: instructor):** open `http://localhost:8000/docs`, expand `POST /v1/predict`, click **Try it out**, run a valid transaction and a negative `amount`, and inspect the generated `curl` and `200`/`422` responses. Also open `http://localhost:8000` (Fraud Console) and click **Score Transaction** + **Send Bad Input (422)**.
- **Demo (run: agent):** run the serving tests and smoke checks.
  ```bash
  pytest tests/test_api_serving.py -v
  bash scripts/smoke.sh                   # PowerShell: powershell -File scripts/smoke.ps1
  ```
  **Point out:** automated API tests + 6 live smoke checks verify `/health`, `/v1/model-info`, `200`/`422` `/v1/predict`, `/v1/rollback`, `/v1/monitor/drift`, and `/metrics`.
- **Ask:**
  - Q: Where does Swagger UI (`/docs`) get the valid ranges like `0 <= hour_of_day <= 23`? — A: Directly from the Pydantic `TransactionIn` `Field(...)` constraints.
  - Q: Why monitor `p95` latency instead of only mean latency? — A: Mean latency hides tail spikes where 1 in 20 users experience severe slowness or timeouts.
- **Done when:** every candidate has used `/docs` or the Fraud Console UI to send both a `200` and a `422`.

---

## Exercise (candidates, ~30 min)
1. Using `curl` (or Postman collection `postman/fraud.postman_collection.json` folders `0`, `1`, and `2`), call `GET /health`, `GET /v1/model-info`, `POST /v1/predict` (`200`), and two different invalid payloads (`422`, e.g., `is_international: 2` and `amount: 0`).
2. Test a live rollback via `POST /v1/rollback`: set `threshold: 0.85` (`restore_baseline: false`), score the high-risk transaction, and then restore baseline (`restore_baseline: true`).
3. Add a new validation test in `tests/test_api_serving.py` checking that `merchant_risk_score: 1.5` returns `422`, and run `pytest tests/test_api_serving.py -v`.
*Stretch:* Run `python demos/m03_04_rollback_and_latency.py --requests 50` and inspect `p50`, `p95`, and throughput (`req/s`), plus `docker compose logs --tail 20 fraud-api`.

## Done-check
1. Match REST API, batch, and streaming to three ML use cases.
2. Explain why models load in `lifespan` instead of inside `/predict`.
3. Explain what HTTP `422` means and why sklearn needs Pydantic in front of it.
4. Explain Docker layer caching in `Dockerfile`.
5. Execute a `/v1/rollback` round trip and check `p95` latency.

## Clean-up
```bash
bash scripts/fix.sh   # or: powershell -File scripts/fix.ps1
```
