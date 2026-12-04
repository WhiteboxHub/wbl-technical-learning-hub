# Production ML & MLOps (Fraud Detection) — Course Repo

Running example: a **Credit-Card Fraud Detection System** (`fraud_system/`), built end to end from experiment tracking (MLflow) and data/pipeline versioning (DVC) to containerized serving (FastAPI + Docker), CI/CD promotion gates, live PSI/KS drift monitoring, and fault diagnosis.

## Guides
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Steps](instructor-steps.md) — Before/during/after class runbook & co-pilot controls
- [Instructor Guide](docs/instructor-guide.md) — course cadence, module beats, known API facts, troubleshooting
- [Student Guide](docs/student-guide.md) — laptop setup, Fraud API reference, cheat sheet, starter exercise
- [Course Table of Contents](docs/course-toc.md) — 6 topic modules & slide alignment to the 222-page `MLops` deck
- [Candidate Prompts](course/candidate-prompts.md) — copy-paste Tutor, Practice, Coding & Quiz prompts per module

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

## Modules (Topic-Based)
| # | Module | Story Anchor | Module File |
|---|---|---|---|
| 1 | ML Lifecycle, Tracking & Registry (MLflow) | *The lab notebook* | [01-ml-lifecycle-and-mlflow.md](course/modules/01-ml-lifecycle-and-mlflow.md) |
| 2 | Data Versioning, Feature Parity & DVC Pipelines | *The time machine for data* | [02-data-and-pipeline-versioning.md](course/modules/02-data-and-pipeline-versioning.md) |
| 3 | Model Deployment: FastAPI, Validation & Docker | *The restaurant opens* | [03-model-deployment-fastapi-docker.md](course/modules/03-model-deployment-fastapi-docker.md) |
| 4 | Evaluation Gates, CI/CD, Registry Serving & Safe Rollback | *Automated gate & reverse gear* | [04-cicd-registry-serving-and-rollback.md](course/modules/04-cicd-registry-serving-and-rollback.md) |
| 5 | Production Monitoring, Data Drift & Concept Drift | *The lighthouse keeper* | [05-monitoring-and-drift-detection.md](course/modules/05-monitoring-and-drift-detection.md) |
| 6 | Alerting, Retraining Triggers & Fraud System Capstone | *All anchors wired together* | [06-alerting-retraining-and-capstone.md](course/modules/06-alerting-retraining-and-capstone.md) |

## Layout
```
ml-course/
├── fraud_system/        # Production Fraud Detection package (data_gen, features, train, evaluate, monitor, serve)
├── demos/               # 12 <2-min runnable class demos (m01_01..m06_01) with live variation flags
├── tests/               # Automated pytest suite (15 tests across features, serving, drift, faults)
├── postman/             # Postman collection for the Fraud API (Modules 3–5)
├── course/
│   ├── modules/         # 6 beat-by-beat instructor teaching scripts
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
