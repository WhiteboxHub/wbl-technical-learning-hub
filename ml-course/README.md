# Production ML & MLOps (Fraud Detection) — Course Repo

Clone-and-practice repository for learning **Production ML & MLOps** day by day (**Monday–Friday**), built around one running **Credit-Card Fraud Detection System** (`fraud_system/`).

## Guides
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Steps](instructor-steps.md) — Before/during/after class runbook & co-pilot controls
- [Instructor Guide](docs/instructor-guide.md) — daily cadence, beat map, known API facts, troubleshooting
- [Student Guide](docs/student-guide.md) — laptop setup, Fraud API reference, cheat sheet, daily practice
- [Course Table of Contents](docs/course-toc.md) — 5 daily modules & slide alignment to the 222-page `MLops` deck
- [Daily Prompts (Instructor & Candidate)](course/candidate-prompts.md) — universal module-picker prompts + Day 1–5 segregated Tutor, Practice, Coding & Quiz prompts

## Daily Schedule & Codebase Map (Clone & Practice)

| Day | Module | Main Topic | Key Files & Demos to Study / Practice | Module File |
|---|---|---|---|---|
| **Mon** | **Module 1** | ML Lifecycle + MLflow Experiment Tracking | `fraud_system/train.py`, `params.yaml`, `demos/m01_01..03` | [01-ml-lifecycle-and-mlflow.md](course/modules/01-ml-lifecycle-and-mlflow.md) |
| **Tue** | **Module 2** | DVC + Data and Pipeline Versioning | `dvc.yaml`, `dvc.lock`, `fraud_system/data_gen.py`, `fraud_system/features.py`, `demos/m02_01..03` | [02-data-and-pipeline-versioning.md](course/modules/02-data-and-pipeline-versioning.md) |
| **Wed** | **Module 3** | **Model Deployment — FastAPI + Docker** | `fraud_system/serve.py`, `Dockerfile`, `docker-compose.yml`, `postman/`, `demos/m03_01..04` | [03-model-deployment-fastapi-docker.md](course/modules/03-model-deployment-fastapi-docker.md) |
| **Thu** | **Module 4** | **Monitoring + Drift Detection** | `fraud_system/monitor.py`, `web/index.html`, `monitoring/`, `demos/m04_01..03` | [04-monitoring-and-drift-detection.md](course/modules/04-monitoring-and-drift-detection.md) |
| **Fri** | **Module 5** | **Worked Template Build — MLOps Fraud Detection System** | `fraud_system/evaluate.py`, `course/examples/ml-course-ci.yml`, `scripts/break.*`, `demos/m05_01` | [05-fraud-detection-system-build.md](course/modules/05-fraud-detection-system-build.md) |

> **Using AI Prompts:** Say **`"start class"`** (instructor) or **`"practice"`** (candidate) — the assistant will ask **which module (Day 1–5)** you are working on so each day stays focused on that day's topic.

## Start the Stack

### Option A: Docker Compose (MLflow UI `:5000` + Fraud API `:8000`)
```bash
# macOS / Linux / Git Bash:
bash scripts/setup.sh

# Windows PowerShell:
powershell -File scripts/setup.ps1
```

### Option B: Local Python `.venv` (no Docker)
```bash
# macOS / Linux / Git Bash:
bash scripts/setup.sh --local

# Windows PowerShell:
powershell -File scripts/setup.ps1 -Local
```

Optional Prometheus monitoring (`:9090`):
```bash
docker compose -f docker-compose.yml -f docker-compose.monitoring.yml up -d
```

- **Fraud Console & Dashboard:** http://localhost:8000
- **Swagger UI:** http://localhost:8000/docs
- **MLflow Tracking & Registry UI:** http://localhost:5000
- **Prometheus (optional):** http://localhost:9090

Run the test suite: `pytest tests/ -v`
Reset faults & monitoring window: `bash scripts/fix.sh` (or `powershell -File scripts/fix.ps1`)
Stop Docker stack: `bash scripts/setup.sh --stop` (or `powershell -File scripts/setup.ps1 -Stop`)

## Endpoints (`fraud_system/serve.py`)
| Method | Path | Notes |
|---|---|---|
| `GET` | `/` | Fraud Detection & Live Drift Console (`web/index.html`) |
| `GET` | `/health` | Liveness + active `model_version` (`503` under `bad-schema`) |
| `GET` | `/v1/model-info` | Active `model_version`, `threshold`, `params`, `metrics`, `features` |
| `POST` | `/v1/predict` | Validated real-time fraud scoring (`200` or `422`) |
| `POST` | `/v1/feedback` | Score + attach delayed ground-truth `actual_is_fraud` for live recall |
| `POST` | `/v1/rollback` | Update `threshold` or restore baseline bundle (`restore_baseline: true`) |
| `GET` | `/v1/monitor/drift` | Live PSI, KS p-value, p50/p95 latency, error rate, recall, alerts |
| `POST` | `/v1/monitor/simulate` | Simulate clean, `data_drift`, or `concept_drift` traffic |
| `POST` | `/v1/monitor/reset` | Clear monitoring sliding window |
| `GET` | `/metrics` | Prometheus text metrics (`fraud_requests_total`, `fraud_max_psi`, etc.) |

## Layout
```
ml-course/
├── fraud_system/        # Production Fraud Detection package (data_gen, features, train, evaluate, monitor, serve)
├── demos/               # Runnable per-day class demos (m01_01..m05_01) with live CLI flags
├── tests/               # Automated pytest suite (features, serving, drift, demos, faults)
├── postman/             # Postman collection for the Fraud API (Day 3 & Day 4)
├── course/
│   ├── modules/         # 5 beat-by-beat daily module scripts (Monday–Friday)
│   ├── examples/        # Reference CI workflow example (ml-course-ci.yml, not active in repo)
│   └── candidate-prompts.md
├── docs/                # Instructor guide, student guide, quickstart, course-toc
├── scripts/             # Cross-platform setup, smoke, break, fix (.sh + .ps1)
├── web/                 # Fraud Detection & Live Drift browser console
├── monitoring/          # Prometheus scrape & alert rules config
├── .claude/skills/      # setup-ml-class, teach-ml-class (instructors); setup-candidate, practice-ml (candidates)
├── dvc.yaml / params.yaml / dvc.lock
└── Dockerfile / docker-compose.yml / docker-compose.monitoring.yml
```
