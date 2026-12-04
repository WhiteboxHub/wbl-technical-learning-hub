# Instructor Guide — Production ML & MLOps

**In a hurry? See the [Class-day quick start](class-day-quickstart.md).**

**Status:** All 6 topic modules are scripted beat by beat, and every demo runs on the current stack. Setup (`setup-ml-class`), the beat-by-beat teach engine (`teach-ml-class`), and the candidate practice coach (`practice-ml`) are ready.

---

## 1. How the course works
- **You teach; the agent co-pilots.** It keeps the plan, runs CLI/Python demos, holds the answer key, and tracks progress. You present the slides from `MLops` (222-page PDF) and talk to the room.
- **One running example throughout:** a **Credit-Card Fraud Detection System** (`fraud_system/`) served at `http://localhost:8000` with MLflow on `:5000` and optional Prometheus on `:9090`.
- **Structure:** 6 topic modules, each split into short *beats* (slides to show, `Say` talking points, live `run: agent` / `run: instructor` demos with `Point out` notes, `Ask` Q&As, `Done when` gates, plus an Exercise, Done-check, and Clean-up).

| # | Module | Story Anchor | Live Demos | Start / Requirement |
|---|---|---|---|---|
| 1 | ML Lifecycle, Tracking & Registry (MLflow) | *The lab notebook* | all | `scripts/setup.sh` (or `setup.ps1`) |
| 2 | Data Versioning, Feature Parity & DVC | *The time machine for data* | all | `scripts/setup.sh --local` or Docker (`dvc` installed) |
| 3 | Model Deployment: FastAPI, Validation & Docker | *The restaurant opens* | all | `scripts/setup.sh` (Docker `:8000`) |
| 4 | Evaluation Gates, CI/CD & Safe Rollback | *Gate & reverse gear* | all | `scripts/setup.sh` + `scripts/fix.sh` |
| 5 | Production Monitoring, Data & Concept Drift | *The lighthouse keeper* | all | `scripts/fix.sh` (+ optional `docker-compose.monitoring.yml`) |
| 6 | Alerting, Retraining & Fraud Capstone | *All anchors wired together* | all 5 faults | `scripts/fix.sh`, then `scripts/break.sh <fault>` |

---

## 2. Before your first class (one time)
1. Install **Docker Desktop** (or **Python 3.10+** + **Git** for `--local` mode). Optional: Postman.
2. Open `ml-course/` in a **new AI session** so `.claude/skills/` load at session start.
3. Say **"set up the class"** (`setup-ml-class`). It checks prerequisites, starts MLflow (`:5000`) and Fraud API (`:8000`), and runs `scripts/smoke.*`.
4. Open the `MLops` (222-page PDF) deck on your presenting screen.
5. Check Module 2 (`NEW slide` DVC commands) and Module 4 (`NEW slide` rollback levels) where the agent teaches from `Say` talking points and live demos.

---

## 3. Running a class
Say **"teach module 3"** (or name a topic like *"teach deployment"* or *"teach drift detection"*).

The agent will:
1. Check stack health (`http://localhost:8000/health`) and offer to resume `.class/progress.md` if present.
2. Show objectives, story anchor, number of beats, estimated time, and slide gaps.
3. Ask **"Is your screen shared?"** Answers stay hidden until you type `answer`.
4. Walk each beat: *Show slide(s)* → `Say` points → `Demo` (`agent` or `instructor`) → `Ask` questions → wait for you.

**Your controls:** `next` / `back` · `repeat` · `skip` · `answer [n]` · `more` · `status` · `take over` · `jump N.M` · `break <fault>` · `fix` · `end`.

---

## 4. Module overview & demo map

| Module | Beats | Focus | Key Demos (`demos/` + live HTTP) |
|---|---|---|---|
| **1. ML Lifecycle & MLflow** | `1.1–1.5` | Lifecycle, accuracy paradox, tracking, registry | `m01_01`, `m01_02`, `m01_03`, MLflow UI `:5000` |
| **2. Data & Pipeline Versioning** | `2.1–2.5` | `.dvc` rollback, `dvc.yaml`/`dvc repro`, `data_sha256`, `features.py` | `m02_01`, `m02_02`, `m02_03`, `dvc repro` |
| **3. FastAPI + Docker Deployment** | `3.1–3.5` | Serving patterns, `lifespan`, Pydantic `200`/`422`, Dockerfile, Swagger | `curl` `:8000`, `m03_01..03`, `/docs`, Postman, `pytest` |
| **4. CI/CD, Registry & Rollback** | `4.1–4.4` | `evaluate.py` gates, `ml-course-ci.yml`, Staging, `/v1/rollback` | `evaluate.py` pass/fail, `POST /v1/rollback` |
| **5. Monitoring & Drift Detection** | `5.1–5.5` | 4 layers, Data vs Concept drift, PSI/KS, `/v1/feedback`, Prometheus | `m05_01`, `m05_02`, Console `:8000`, `/metrics`, `:9090` |
| **6. Alerting & Fraud Capstone** | `6.1–6.5` | Alert tuning, retraining loop, 7-hop trace, 5-fault lab, Exit Gate | `m06_01`, `scripts/break.*` (5 faults), `scripts/fix.*` |

---

## 5. Known facts about the Fraud API & Model (so nothing surprises you)
- **Baseline metrics quirk:** `params.yaml` uses `class_weight: balanced` + `threshold: 0.35`, which produces `recall: 1.0`, `precision: 0.0876`, `f1: 0.161` on the small synthetic dataset—intentionally illustrating high-recall / low-precision fraud thresholding (Module 1 Beat 1.3 & Module 4 Beat 4.1).
- **MLflow local vs Docker store:** Docker MLflow (`:5000`) uses SQLite (`mlruns/mlflow.db`), while local Python scripts default to file-store `./mlruns/` unless `MLFLOW_TRACKING_URI=http://localhost:5000` is set in the shell.
- **Serving & Rollback scope:** `fraud-api` loads `artifacts/model.joblib` at startup (`lifespan`), and `/v1/rollback` restores the in-memory startup baseline bundle or overrides `threshold` in memory (restarts reset in-memory state).
- **Delayed labels & Concept Drift:** `CONCEPT_DRIFT` requires `>= 15` positive labeled rows (`actual=1`) in the 300-sample window—supplied either by `POST /v1/monitor/simulate` (`concept_drift: true`) or live `POST /v1/feedback` calls.
- **Bad schema vs Pydantic 422:** Invalid client inputs return `422` (Pydantic), whereas `scripts/break.sh bad-schema` simulates an *internal* feature/schema mismatch (`503` on `/health`, `500` on `/v1/predict`, incrementing `total_errors`).

---

## 6. Troubleshooting
| Symptom | Fix |
|---|---|
| Port `5000` busy on macOS | Disable **AirPlay Receiver** in System Settings, or map `5001:5000` in `docker-compose.yml` |
| Windows `python3` opens Microsoft Store | Use `python`, `py -3`, or `.\.venv\Scripts\python.exe` |
| `dvc` command not found | Activate `.venv` or prefix with `python -m dvc` |
| Runs don't appear in MLflow UI `:5000` | Set `MLFLOW_TRACKING_URI=http://localhost:5000` before running local training/demos |
| Drift alerts or fault remain after demo | Run `bash scripts/fix.sh` or `powershell -File scripts/fix.ps1` |
| `pytest` not found after `setup.ps1 -Local` | Activate `.venv` first: `.\.venv\Scripts\Activate.ps1` |

---

## 7. After class
Read `.class/progress.md`: it logs skipped beats, confusing topics, slide gaps, and ideas to refine the module files. `.class/` is git-ignored and personal to you.
