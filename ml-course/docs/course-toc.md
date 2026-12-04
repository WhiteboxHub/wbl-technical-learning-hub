# Production ML & MLOps — Table of Contents

6 topic modules (32 beats total). Running example: **Credit-Card Fraud Detection System** (`fraud_system/`).
Environment: Docker Compose (`mlflow` + `fraud-api` + optional `prometheus`) or local Python `.venv`.
Slide numbers refer to `MLops` (222-page PDF deck). **Have** = covered in deck · **New** = teach from `Say` points + live demo (`NEW slide`).

> Note: There are no invented numeric pass thresholds anywhere in this program. Every gate is a demonstrable outcome.

| # | Module | Story Anchor | Existing Slides | New Slides (est.) |
|---|---|---|---|---|
| 1 | ML Lifecycle, Tracking & Registry (MLflow) | *The lab notebook* | `1–22`, `58–71`, `77–88`, `102–106`, `116–127`, `140`, `146–149` | `0` |
| 2 | Data Versioning, Feature Parity & DVC Pipelines | *The time machine for data* | `30`, `35–36`, `44–48`, `53`, `56–57`, `102`, `105`, `178`, `218–219` | `~5` (DVC CLI & `dvc.yaml`) |
| 3 | Model Deployment: FastAPI, Validation & Docker | *The restaurant opens* | `150–162`, `172`, `178` | `~2` (`lifespan`, Pydantic `422`) |
| 4 | Evaluation Gates, CI/CD, Registry Serving & Safe Rollback | *Automated gate & reverse gear* | `21–22`, `86–88`, `120–127`, `140`, `148`, `159–160`, `165–172`, `213–217` | `~1` (3-level rollback) |
| 5 | Production Monitoring, Data Drift & Concept Drift | *The lighthouse keeper* | `141`, `173–191`, `197`, `201–202` | `~1` (PSI & KS thresholds) |
| 6 | Alerting, Retraining Triggers & Fraud System Capstone | *All anchors wired together* | `16`, `177`, `192–221` | `~3` (alert runbooks, trace, exit gate) |

---

## 1. ML Lifecycle, Experiment Tracking & Model Registry
1. **Beat 1.1:** Why MLOps & the 6-stage ML lifecycle (10% model / 90% MLOps, accuracy paradox on 0.2% fraud).
2. **Beat 1.2:** Why untracked experiments become archaeology (`m01_01_unreproducible.py`, 4 reproducibility pillars).
3. **Beat 1.3:** Parameterized training (`params.yaml`) & Precision/Recall/F1 threshold trade-offs (`m01_02_mlflow_tracking.py`).
4. **Beat 1.4:** MLflow Tracking & comparing runs (`mlflow.log_param/metric/artifact`, `git_sha` & `data_sha256` tags).
5. **Beat 1.5:** MLflow Model Registry (`Staging` → `Production` → `Archived`, `@staging`/`@production` aliases, `m01_03_registry_promotion.py`).

## 2. Data Versioning, Feature Parity & DVC Pipelines
1. **Beat 2.1:** Why Git alone cannot version large data (`.dvc` pointers vs `.gitignore`).
2. **Beat 2.2:** DVC remotes, `.dvc` files, `checkout` and `pull` (`m02_01_dvc_version_rollback.py`, byte-for-byte rollback).
3. **Beat 2.3:** Declarative pipelines (`dvc.yaml`, `dvc.lock`, `dvc repro` incremental caching, `m02_02_dvc_pipeline_repro.py`).
4. **Beat 2.4:** Silent data edits & Git + DVC + MLflow lineage (`m02_03_silent_edit_lineage.py`).
5. **Beat 2.5:** Feature engineering parity (`fraud_system/features.py` preventing training-serving skew).

## 3. Model Deployment: FastAPI, Validation & Docker
1. **Beat 3.1:** Serving patterns: Real-time REST vs Batch vs Streaming (`curl` live `/v1/predict`).
2. **Beat 3.2:** FastAPI model service (`lifespan` startup loading, `/health`, `/v1/model-info`, `/v1/` versioning, `m03_01`).
3. **Beat 3.3:** Schema validation as a bouncer (`TransactionIn` returning `422` vs silent sklearn corruption, `m03_03`).
4. **Beat 3.4:** Containerizing with Docker (`Dockerfile` layer caching, `docker compose`, `m03_02_docker_predict.py`).
5. **Beat 3.5:** Swagger `/docs`, Postman (`postman/fraud.postman_collection.json`), `p50`/`p95` latency & `pytest`.

## 4. Evaluation Gates, CI/CD, Registry Serving & Safe Rollback
1. **Beat 4.1:** Automated promotion gates (`fraud_system/evaluate.py` exit `0`/`1`, Recall-only risk vs F1).
2. **Beat 4.2:** ML CI/CD pipeline (`../.github/workflows/ml-course-ci.yml` + `dvc repro` + `pytest` + Docker build).
3. **Beat 4.3:** Staging-first promotion & MLflow serving (`@staging` vs `@production`).
4. **Beat 4.4:** Fast rollback at three levels: threshold/baseline (`/v1/rollback`), MLflow alias, container image tag.

## 5. Production Monitoring, Data Drift & Concept Drift
1. **Beat 5.1:** Why HTTP `200 OK` hides silent ML rot; 4 monitoring layers (`inputs`, `outputs`, `infra`, `ground truth`).
2. **Beat 5.2:** Data Drift (`P(X)` shift) vs Concept Drift (`P(Y|X)` shift) (`m05_02_monitoring_readout.py`).
3. **Beat 5.3:** Statistical drift signals: PSI (`<0.15 / 0.15–0.25 / >=0.25`) & 2-sample KS (`p < 0.01`) (`m05_01_drift_stream.py`).
4. **Beat 5.4:** Delayed ground-truth feedback (`POST /v1/feedback`) & Fraud Console UI (`http://localhost:8000`).
5. **Beat 5.5:** Prometheus time-series scraping (`GET /metrics`, `:9090`).

## 6. Alerting, Retraining Triggers & Fraud System Capstone
1. **Beat 6.1:** Alerting without alarm fatigue (`m06_01_alert_tuning.py`, `monitoring/alerts.yml`).
2. **Beat 6.2:** Closed feedback loop, retraining triggers (Scheduled, Metric, Data) & safe re-registration.
3. **Beat 6.3:** End-to-end transaction trace (`POST /v1/predict` across all 7 layers).
4. **Beat 6.4:** Break It, Diagnose It (`scripts/break.*`: `data-drift`, `concept-drift`, `bad-schema`, `latency-spike`, `bad-threshold`).
5. **Beat 6.5:** Final Exit Gate (4 demonstrable outcomes) & Capstone extension project.

## Module Files & Guides
- [Module 1: ML Lifecycle & MLflow](../course/modules/01-ml-lifecycle-and-mlflow.md)
- [Module 2: Data Versioning, Feature Parity & DVC](../course/modules/02-data-and-pipeline-versioning.md)
- [Module 3: Model Deployment: FastAPI & Docker](../course/modules/03-model-deployment-fastapi-docker.md)
- [Module 4: Evaluation Gates, CI/CD & Rollback](../course/modules/04-cicd-registry-serving-and-rollback.md)
- [Module 5: Monitoring & Drift Detection](../course/modules/05-monitoring-and-drift-detection.md)
- [Module 6: Alerting, Retraining & Capstone](../course/modules/06-alerting-retraining-and-capstone.md)
- [Candidate Practice Prompts](../course/candidate-prompts.md)
