# Production ML & MLOps — Table of Contents

5 daily topic modules (**Monday–Friday**, 27 beats total). Running example: **Credit-Card Fraud Detection System** (`fraud_system/`).
Environment: Docker Compose (`mlflow` + `fraud-api` + optional `prometheus`) or local Python `.venv`.
Slide numbers refer to `MLops` (222-page PDF deck). **Have** = covered in deck · **New** = teach from `Say` points + live demo (`NEW slide`).

> Note: There are no invented numeric pass thresholds anywhere in this program. Every gate is a demonstrable outcome.

| Day | Module | Main Topic | Story Anchor | Existing Slides | New Slides (est.) |
|---|---|---|---|---|---|
| **Mon** | **1** | ML Lifecycle + MLflow Experiment Tracking | *The lab notebook* | `1–22`, `58–71`, `77–88`, `102–106`, `116–127`, `140`, `146–149` | `0` |
| **Tue** | **2** | DVC + Data and Pipeline Versioning | *The time machine for data* | `30`, `35–36`, `44–48`, `53`, `56–57`, `102`, `105`, `178`, `218–219` | `~5` (DVC CLI & `dvc.yaml`) |
| **Wed** | **3** | Model Deployment: FastAPI + Docker | *The restaurant opens + reverse gear* | `150–162`, `172`, `178`, `215–217` | `~3` (`lifespan`, Pydantic `422`, 3-level rollback) |
| **Thu** | **4** | Monitoring + Drift Detection | *The lighthouse keeper* | `141`, `173–196`, `197`, `201–202` | `~2` (PSI/KS thresholds & alert runbooks) |
| **Fri** | **5** | Worked Template Build — MLOps Fraud Detection System | *All anchors wired together* | `16`, `21–22`, `120–127`, `165–171`, `177`, `197–221` | `~2` (7-hop trace & PM exit outcomes) |

---

## Day 1 (Monday) — ML Lifecycle + MLflow Experiment Tracking
1. **Beat 1.1:** Why MLOps & the 6-stage ML lifecycle (10% model / 90% MLOps, accuracy paradox on 0.2% fraud).
2. **Beat 1.2:** Why untracked experiments become archaeology (`m01_01_unreproducible.py`, 4 reproducibility pillars).
3. **Beat 1.3:** Parameterized training (`params.yaml`) & Precision/Recall/F1 threshold trade-offs (`m01_02_mlflow_tracking.py`).
4. **Beat 1.4:** MLflow Tracking & comparing runs (`mlflow.log_param/metric/artifact`, `git_sha` & `data_sha256` tags).
5. **Beat 1.5:** MLflow Model Registry (`Staging` → `Production` → `Archived`, `@staging`/`@production` aliases, `m01_03_registry_promotion.py`).

## Day 2 (Tuesday) — DVC + Data and Pipeline Versioning
1. **Beat 2.1:** Why Git alone cannot version large data (`.dvc` pointers vs `.gitignore`).
2. **Beat 2.2:** DVC remotes, `.dvc` files, `checkout` and `pull` (`m02_01_dvc_version_rollback.py`, byte-for-byte rollback).
3. **Beat 2.3:** Declarative pipelines (`dvc.yaml`, `dvc.lock`, `dvc repro` incremental caching, `m02_02_dvc_pipeline_repro.py`).
4. **Beat 2.4:** Silent data edits & Git + DVC + MLflow lineage (`m02_03_silent_edit_lineage.py`).
5. **Beat 2.5:** Feature engineering parity (`fraud_system/features.py` preventing training-serving skew).

## Day 3 (Wednesday) — Model Deployment: FastAPI + Docker
1. **Beat 3.1:** Serving patterns: Real-time REST vs Batch vs Streaming (`curl` live `/v1/predict`).
2. **Beat 3.2:** FastAPI model service (`lifespan` startup loading, `/health`, `/v1/model-info`, `/v1/` versioning, `m03_01`).
3. **Beat 3.3:** Schemas & input validation as a bouncer (`TransactionIn` returning `422` vs silent sklearn corruption, `m03_03`).
4. **Beat 3.4:** Containerizing with Docker (`Dockerfile` layer caching, `docker compose`, `m03_02_docker_predict.py`).
5. **Beat 3.5:** Fast rollback at three levels: threshold/baseline (`/v1/rollback`), MLflow alias, container image tag (`m03_04`).
6. **Beat 3.6:** Latency (`p50`/`p95`), throughput, Swagger `/docs`, Postman (`postman/fraud.postman_collection.json`), & `pytest`.

## Day 4 (Thursday) — Monitoring + Drift Detection
1. **Beat 4.1:** Why HTTP `200 OK` hides silent model degradation; 4 monitoring layers (`inputs`, `outputs`, `infra`, `ground truth`).
2. **Beat 4.2:** Data Drift (`P(X)` shift) vs Concept Drift (`P(Y|X)` shift) (`m04_02_monitoring_readout.py`).
3. **Beat 4.3:** Statistical drift signals: PSI (`<0.15 / 0.15–0.25 / >=0.25`) & 2-sample KS (`p < 0.01`) (`m04_01_drift_stream.py`).
4. **Beat 4.4:** Monitoring dashboards, delayed ground-truth feedback (`POST /v1/feedback`), Fraud Console UI, & Prometheus (`/metrics`, `:9090`).
5. **Beat 4.5:** Alert thresholds & useful alerts without alarm fatigue (`m04_03_alert_tuning.py`, `monitoring/alerts.yml`).

## Day 5 (Friday) — Worked Template Build: MLOps Fraud Detection System
1. **Beat 5.1:** Worked system architecture & end-to-end transaction trace (`data_gen` → `features.py` → `train.py` → `evaluate.py` → `serve.py` → `monitor.py`).
2. **Beat 5.2:** Automated evaluation gates & ML CI/CD (`fraud_system/evaluate.py`, `course/examples/ml-course-ci.yml`, `m05_01_fraud_end_to_end.py`).
3. **Beat 5.3:** Closed feedback loop & retraining triggers (Scheduled, Metric, Data) + safe re-registration.
4. **Beat 5.4:** Break It, Diagnose It (`scripts/break.*`: `data-drift`, `concept-drift`, `bad-schema`, `latency-spike`, `bad-threshold`).
5. **Beat 5.5:** PM End-of-Week Outcome (4 demonstrable checks) & Capstone extension project.

## Module Files & Prompts
- [Module 1 (Mon): ML Lifecycle & MLflow](../course/modules/01-ml-lifecycle-and-mlflow.md)
- [Module 2 (Tue): DVC & Data/Pipeline Versioning](../course/modules/02-data-and-pipeline-versioning.md)
- [Module 3 (Wed): Model Deployment: FastAPI + Docker](../course/modules/03-model-deployment-fastapi-docker.md)
- [Module 4 (Thu): Monitoring + Drift Detection](../course/modules/04-monitoring-and-drift-detection.md)
- [Module 5 (Fri): Worked Template Build: Fraud Detection System](../course/modules/05-fraud-detection-system-build.md)
- [Segregated Daily Prompts (Instructor & Candidate)](../course/candidate-prompts.md)
