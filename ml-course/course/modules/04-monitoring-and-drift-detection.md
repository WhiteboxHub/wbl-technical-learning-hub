# Module 4 (Day 4 — Thursday) — Monitoring + Drift Detection

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF; slide numbers below).
**Story anchor:** *The lighthouse keeper: the model does not announce when the world has moved on, and noisy alarms train teams to mute the channel.*
Time: about 90–120 minutes with demos and questions.

## Objectives
Explain why HTTP `200 OK` hides silent model degradation; instrument the 4 monitoring pillars (inputs, outputs, latency/errors, delayed ground truth); distinguish **Data Drift** from **Concept Drift**; interpret **PSI** and **KS p-values**; record delayed labels via `/v1/feedback`; read `/metrics` in Prometheus; and tune alert thresholds to eliminate alarm fatigue.

## Stack requirements
- Fraud API running on `http://localhost:8000` (`scripts/setup.sh` / `scripts/setup.ps1`).
- Optional Prometheus (`:9090`): `docker compose -f docker-compose.yml -f docker-compose.monitoring.yml up -d`.
- Reset monitoring state before starting: `bash scripts/fix.sh` (or `powershell -File scripts/fix.ps1`).

---

### Beat 4.1 — Why HTTP 200 OK Hides Silent Model Degradation
- **Slides:** 173–179
- **Say:**
  - A web server throws HTTP `500` when code crashes. An ML model smiles, returns **`200 OK`**, and silently loses money when the real world shifts.
  - Monitor **4 layers** together:
    1. **Data Inputs:** missing fields, OOD values, feature distribution shifts.
    2. **Model Outputs:** live predicted fraud rate and confidence distribution.
    3. **Infrastructure:** `p50`/`p95` latency, HTTP error rate, throughput.
    4. **Ground-Truth Performance:** live Recall/F1 once delayed chargeback labels arrive.
  - Common production killers (Slide 178): schema changes, OOD categories, feature pipeline skew, and latency spikes.
- **Demo (run: agent):** reset the monitor, send clean simulated traffic, and inspect all 4 telemetry dimensions on `/v1/monitor/drift` and `/metrics`.
  ```bash
  curl -s -X POST http://localhost:8000/v1/monitor/reset
  curl -s -X POST http://localhost:8000/v1/monitor/simulate -H "Content-Type: application/json" -d '{"n":100,"data_drift":false,"seed":11}'
  curl -s http://localhost:8000/metrics
  ```
  **Point out:** `overall_status: "HEALTHY"`, `error_rate: 0.0`, `latency_p95_ms`, `live_fraud_rate` vs `ref_fraud_rate`, `max_psi`, and Prometheus gauges (`fraud_requests_total`, `fraud_latency_p95_ms`, `fraud_max_psi`).
- **Ask:**
  - Q: If `/v1/predict` has 0% HTTP 500s and 4 ms latency, is the ML model guaranteed to be healthy? — A: No; that only proves the plumbing works, not that predictions match current reality.
  - Q: Name the 4 layers of ML monitoring. — A: Data inputs, model outputs, infrastructure (latency/errors), and ground-truth performance.
- **Done when:** candidates can read all 4 layers in a `/v1/monitor/drift` JSON response.

### Beat 4.2 — Data Drift vs Concept Drift
- **Slides:** 184–186
- **Say:**
  - **Data Drift (Covariate Shift, `P(X)` changes):** inputs look different (e.g., holiday spending spikes, higher `amount`, more `is_international`, farther `distance_from_home_km`), while the underlying fraud rules stay the same.
  - **Concept Drift (`P(Y|X)` changes):** inputs stay inside normal ranges (`max_psi` stays low!), **but what counts as fraud changes**—e.g., attackers switch to small daytime card-present micro-testing on aged accounts.
  - You cannot catch Concept Drift by checking input distributions alone—you need output shifts and delayed ground-truth labels.
- **Demo (run: agent):** compare Data Drift vs Concept Drift side by side via `m04_02_monitoring_readout.py`.
  ```bash
  python demos/m04_02_monitoring_readout.py
  python demos/m04_02_monitoring_readout.py --concept-drift
  ```
  **Point out:** under `--data-drift`, `max_psi` spikes and `drifted_features` lists the shifted columns (`DATA_DRIFT`); under `--concept-drift`, inputs stay calm (`max_psi < 0.25`), yet `CONCEPT_DRIFT` fires because `live_recall` plunges below `0.70`!
- **Ask:**
  - Q: Customer transaction amounts double during a holiday sale, but fraud patterns are unchanged—Data Drift or Concept Drift? — A: Data Drift (`P(X)` changed).
  - Q: Inputs look completely normal (`max_psi` is low), yet missed fraud spikes—Data Drift or Concept Drift? — A: Concept Drift (`P(Y|X)` changed).
- **Done when:** they can classify three scenarios into Data Drift vs Concept Drift.

### Beat 4.3 — Statistical Drift Signals: PSI & KS Test (`monitor.py`)
- **Slides:** 187–191 · NEW slide: "Reading PSI (`<0.15 / 0.15–0.25 / >=0.25`) and KS p-value (`<0.01`)"
- **Say:**
  - Never compare averages alone—two completely different distributions can have the exact same mean!
  - During training (`train.py`), we capture baseline bin edges and a 500-row sample in `artifacts/reference_stats.json`.
  - **PSI (Population Stability Index):** compares live vs training bin proportions (`<0.15` OK, `0.15–0.25` WARN, `>=0.25` DRIFT_ALERT).
  - **KS Test (`scipy.stats.ks_2samp`):** tests whether two samples come from the same distribution; **small p-value (`<0.01`) means drift!** (`monitor.py` checks `psi >= alert` OR `psi >= warn and ks_p < 0.01` to avoid false alarms on tiny shifts.)
- **Demo (run: agent):** stream clean batches followed by drifted batches and watch PSI cross the threshold.
  ```bash
  python demos/m04_01_drift_stream.py
  python demos/m04_01_drift_stream.py --psi-alert 0.50
  ```
  **Point out:** Batches 1–2 stay `HEALTHY`; Batch 3 injects drift and flips to `ALERT` (`DATA_DRIFT detected`); raising `--psi-alert` to `0.50` shows how threshold tuning shifts alarm timing.
- **Ask:**
  - Q: Why is comparing only `mean(amount)` unsafe for drift detection? — A: A bimodal or heavy-tailed shift can keep the same mean while breaking the model.
  - Q: In a two-sample KS test (`alpha = 0.01`), does a `ks_pvalue = 0.0001` mean "no drift" or "drift"? — A: Drift—small p-value rejects the null hypothesis that live and reference come from the same distribution.
- **Done when:** they can read `psi`, `ks_pvalue`, and `status` for each feature in `monitor.py`.

### Beat 4.4 — Monitoring Dashboards, Delayed Ground Truth & Prometheus (`web/index.html`, `:9090`)
- **Slides:** 141, 180, 187, 197, 201–202
- **Say:**
  - In fraud detection, ground truth arrives **days or weeks later** via chargebacks/analyst review. Input drift (PSI) is our early-warning smoke alarm before chargebacks arrive.
  - Once confirmed fraud labels arrive, send them to `POST /v1/feedback` so `DriftMonitor` computes `live_recall` and catches Concept Drift.
  - `GET /v1/monitor/drift` gives a point-in-time snapshot; **Prometheus** scrapes `GET /metrics` every 5 seconds (`monitoring/prometheus.yml`) for time-series dashboards and alert rules (`monitoring/alerts.yml`).
- **Demo (run: instructor):** open `http://localhost:8000` (Fraud Console):
  1. Click **Simulate Clean Batch** → verify badge stays `HEALTHY` and per-feature PSI stays low.
  2. Click **Inject Data Drift** → badge flips to `ALERT`, `DATA_DRIFT` alert banner appears, and `amount`/`distance_from_home_km`/`merchant_risk_score` show `DRIFT_ALERT`.
  3. Click **Reset** → then click **Inject Concept Drift** → `max_psi` stays `< 0.25` while `Recall` drops and `CONCEPT_DRIFT` fires!
  4. Click **Reset** when done.
- **Demo (run: agent):** record a confirmed delayed fraud label via `POST /v1/feedback` and inspect Prometheus metrics.
  ```bash
  curl -s -X POST http://localhost:8000/v1/feedback -H "Content-Type: application/json" \
    -d '{"amount":45,"hour_of_day":13,"merchant_risk_score":0.15,"tx_velocity_24h":2,"distance_from_home_km":4,"is_international":0,"card_present":1,"account_age_days":1200,"actual_is_fraud":1}'
  curl -s http://localhost:8000/metrics
  ```
  *(If Prometheus is up on `:9090`, also query `http://localhost:9090/api/v1/query?query=fraud_max_psi`.)*
  **Point out:** `recorded: true`, `actual_is_fraud: true`, `predicted_fraud: false` (missed daytime micro-fraud!), and `live_recall` updates in real time.
- **Ask:**
  - Q: Why do fraud teams monitor PSI/KS on inputs if they already plan to measure Recall later? — A: Chargeback labels lag by days or weeks; input drift catches trouble immediately.
  - Q: Does Prometheus push metrics from FastAPI, or pull (scrape) them? — A: Pull—Prometheus scrapes `fraud-api:8000/metrics` on an interval (`5s`).
- **Done when:** every candidate has triggered both Data Drift and Concept Drift in the console or via `curl`.

### Beat 4.5 — Alert Thresholds & Useful Alerts Without Alarm Fatigue
- **Slides:** 192–196 · NEW slide: "Actionable alerts = threshold + owner + runbook action"
- **Say:**
  - Fifty Slack alerts per day train engineers to mute the channel.
  - Every alert must map to **a real failure condition, an owner, and a concrete action**:
    - `DATA_DRIFT` (`PSI >= 0.25`) → inspect upstream feature pipeline / schedule retrain.
    - `CONCEPT_DRIFT` (`live_recall < 0.70` with `>= 15` positive labels) → collect recent labeled fraud tactics and retrain/re-tune threshold.
    - `HIGH_LATENCY` (`p95 > 200ms`) → check model load/CPU/worker scaling.
    - `HIGH_ERROR_RATE` (`> 5%` with `>= 10` requests) → check schema mismatch or container health.
- **Demo (run: agent):** compare noisy alerting vs tuned actionable alerts (`m04_03_alert_tuning.py`), and inspect `monitoring/alerts.yml`.
  ```bash
  python demos/m04_03_alert_tuning.py --mode noisy
  python demos/m04_03_alert_tuning.py --mode tuned
  cat monitoring/alerts.yml               # PowerShell: Get-Content monitoring/alerts.yml
  ```
  **Point out:** `49` noisy alerts collapse to `3` actionable alerts with explicit remediation steps; `monitoring/alerts.yml` applies the same discipline (`for: 10s` sustained breaches, clear `severity` and `summary`).
- **Ask:**
  - Q: Why add a `for: 10s` duration or minimum sample count (`>= 10` / `>= 15`) before firing an alert? — A: Prevents transient 1-request noise or tiny sample sizes from paging engineers unnecessarily.
- **Done when:** candidates can rewrite two noisy metric alerts into actionable alerts.

---

## Exercise (candidates, ~30 min)
1. Reset the monitor (`POST /v1/monitor/reset`), then run `POST /v1/monitor/simulate` with `data_drift: true` (`n: 80`). Inspect `GET /v1/monitor/drift` and list which features crossed `psi >= 0.25` and their `ks_pvalue`.
2. Reset again, simulate `concept_drift: true, data_drift: false` (`n: 120`), and explain why `overall_status` is `ALERT` even though `drifted_features` is empty.
3. Run `pytest tests/test_monitoring_drift.py -v` and inspect `tests/test_monitoring_drift.py` to see how both drift types are asserted in CI.
4. Inspect `monitoring/alerts.yml` and `params.yaml` (`monitoring:` section), then run `python demos/m04_01_drift_stream.py --psi-alert 0.50` vs default `0.25` to observe alert sensitivity.
*Stretch:* Open `http://localhost:9090` (with `docker-compose.monitoring.yml` running) and graph `fraud_max_psi` while clicking **Inject Data Drift** and **Reset** in the console (`:8000`).

## Done-check
1. Explain why HTTP `200 OK` does not prove an ML model is healthy.
2. Contrast Data Drift vs Concept Drift with Fraud examples.
3. Interpret PSI thresholds (`0.15`, `0.25`) and KS p-value (`< 0.01`).
4. Explain why delayed labels require `/v1/feedback` alongside input drift checks.
5. Describe how Prometheus scrapes `/metrics` and what makes an alert actionable rather than noise.

## Clean-up
```bash
bash scripts/fix.sh   # or: powershell -File scripts/fix.ps1
```
