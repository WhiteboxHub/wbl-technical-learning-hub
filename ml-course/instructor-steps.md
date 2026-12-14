# Instructor steps: how to start and take the class

Course: **Production ML & MLOps (Fraud Detection System)** — structured **Monday–Friday** (1 daily module per day), taught with an AI co-pilot.
Project folder: `ml-course/` (which holds `.claude/skills/`). More detail: [Instructor Guide](docs/instructor-guide.md) and [Class-Day Quick Start](docs/class-day-quickstart.md).

## Before class

1. **Open the right folder.** Open `ml-course/` in a **new AI session** so `.claude/skills/` load at session start (`setup-ml-class`, `teach-ml-class`).
2. **Start Docker Desktop** (or prepare `.venv` with `scripts/setup.ps1 -Local` / `scripts/setup.sh --local`).
3. **If teaching Day 4 (Monitoring) or Day 5 (Capstone) with Prometheus,** start the monitoring override early: `docker compose -f docker-compose.yml -f docker-compose.monitoring.yml up -d`.
4. **Open your slides** (`MLops`, 222-page PDF) on the presenting screen. Note Day 2's DVC slide gap—teach Beats 2.2–2.4 directly from `course/modules/02-data-and-pipeline-versioning.md` and the live demos.

## Starting the class (prompts ask which module first)

1. Say **"set up the class"**. It checks prerequisites, starts MLflow (`:5000`) and Fraud API (`:8000`), runs `scripts/smoke.*`, and ends with **READY** and the URLs.
2. Say **"start class"** or **"teach today's topic"** — the agent will ask **which Day/Module (1–5)** you are teaching so you can pick Monday–Friday. *(Or name it directly, e.g. `teach module 3` or `teach deployment`.)*
3. It asks whether your screen is shared. If yes, Beat and Done-check answers stay hidden until you ask for them.

## Daily Schedule & Start Requirements (Monday–Friday)

| Day | Module | Main Topic | Start / Extra Requirement |
|---|---|---|---|
| **Mon** | **Module 1** | ML Lifecycle + MLflow Experiment Tracking | `scripts/setup.sh` (or `setup.ps1`); export `MLFLOW_TRACKING_URI=http://localhost:5000` when running `demos/m01_*.py` against Docker MLflow |
| **Tue** | **Module 2** | DVC + Data and Pipeline Versioning | `scripts/setup.sh --local` or Docker (`dvc` installed) |
| **Wed** | **Module 3** | Model Deployment — FastAPI + Docker | `scripts/setup.sh` + `scripts/fix.sh` (Docker `fraud-api` on `:8000`, Swagger `/docs`, Postman, `/v1/rollback`) |
| **Thu** | **Module 4** | Monitoring + Drift Detection | `scripts/fix.sh`; optional `docker compose -f docker-compose.yml -f docker-compose.monitoring.yml up -d` for Prometheus `:9090` |
| **Fri** | **Module 5** | Worked Template Build — MLOps Fraud Detection System | `scripts/fix.sh`, `dvc.yaml` + `evaluate.py` + `course/examples/ml-course-ci.yml`, then `scripts/break.sh <fault>` (or `break.ps1 -Fault <fault>`) |

After Modules 3, 4, or 5, run `scripts/fix.sh` (or `powershell -File scripts/fix.ps1`) to clear faults and reset the monitoring window.

## During class

The agent works one beat at a time: it tells you which slide to show, gives the `Say:` key points, runs or hands over the demo, and asks 1 to 3 questions. You present and talk to the room.

| You say | What happens |
|---|---|
| `next` / `back` | Move between beats |
| `repeat` | Re-run the current demo |
| `skip` | Skip beat and log it |
| `answer [n]` | Reveal the answer to the question just asked |
| `more` | Another question or live CLI variation |
| `status` | Progress and time |
| `take over` | You run the demo yourself; the agent waits |
| `jump 3.3` | Go to a specific beat |
| `break <fault>` | Inject live fault (`data-drift`, `concept-drift`, `bad-schema`, `latency-spike`, `bad-threshold`) |
| `fix` | Clear faults and reset monitoring window (`scripts/fix.*`) |
| `end` | Recap, hand over Exercise, run Done-check, offer Clean-up |

- **Modules 1–5:** the agent runs CLI/`curl`/`python` demos (`run: agent`) and hands browser demos (MLflow UI `:5000`, Swagger `/docs`, Fraud Console `:8000`) to you (`run: instructor`).
- **Day 5 Fault Lab:** inject one fault at a time (`scripts/break.sh <fault>`), show the room the symptoms (`/health`, `/v1/predict`, `/v1/monitor/drift`), let them diagnose the layer, then run `scripts/fix.sh`.

## At the end of each module

1. Say `end`. The agent recaps, gives you the candidate Exercise, runs the Done-check (you report how the room did), and offers Clean-up.
2. It writes a post-class note to `.class/progress.md`: skipped beats, confusing topics, slide gaps.
3. Run `scripts/fix.sh` (or `scripts/fix.ps1`) before the next day's module.

## If something goes wrong

| Problem | Do this |
|---|---|
| Port `5000` busy on macOS | Disable **AirPlay Receiver** in System Settings, or map `5001:5000` in `docker-compose.yml` |
| Windows `python3` opens Microsoft Store | Use `python`, `py -3`, or `.\.venv\Scripts\python.exe` |
| Runs don't show up in MLflow `:5000` | Set `MLFLOW_TRACKING_URI=http://localhost:5000` in your shell before running `demos/m01_*.py` |
| Old drift alerts or fault remain on screen | Run `bash scripts/fix.sh` or `powershell -File scripts/fix.ps1` |
| Stack is stuck | `scripts/setup.sh --stop` then `scripts/setup.sh` (or `setup.ps1 -Stop` then `setup.ps1`) |

## Candidates

Send them [Student Guide](docs/student-guide.md) and [Candidate Prompts](course/candidate-prompts.md). Before class they say **"set up my environment"**; after each day's session they say **"practice"** (which asks them which Day 1–5 module they are practicing) or copy a day-specific prompt from `course/candidate-prompts.md`.
