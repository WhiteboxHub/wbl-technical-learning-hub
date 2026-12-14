# Class-day quick start (instructor, 5 minutes)

**What is ready:** 5 daily modules (**Monday–Friday**), each with a working Fraud Detection MLOps stack, beat-by-beat demos, Q&As, exercises, and live fault injection.

## 1. Open `ml-course/` in a NEW AI session
Open the `ml-course` folder, then start a **new session** in it. Skills in `.claude/skills/` load only at session start.

## 2. Start Docker Desktop, then say
> **set up the class**

Wait for **READY**:
- Fraud Console: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- MLflow UI: `http://localhost:5000`

*(Local Python without Docker: `bash scripts/setup.sh --local` or `powershell -File scripts/setup.ps1 -Local`. macOS `:5000` conflict: disable AirPlay Receiver.)*

## 3. Open your slides
`MLops` (222-page PDF) on your presenting screen. The agent tells you which slide numbers to show and flags `NEW slide` gaps (especially DVC commands on Day 2 and 3-level rollback on Day 3).

## 4. Say
> **start class** *(or **teach module 3** / **teach deployment** / **teach drift detection**)*

If you say **"start class"**, the agent asks **which Day/Module (1–5)** you are going to teach today:
1. **Day 1 (Monday)** — ML Lifecycle + MLflow Experiment Tracking
2. **Day 2 (Tuesday)** — DVC + Data and Pipeline Versioning
3. **Day 3 (Wednesday)** — Model Deployment: FastAPI + Docker
4. **Day 4 (Thursday)** — Monitoring + Drift Detection
5. **Day 5 (Friday)** — Worked Template Build: MLOps Fraud Detection System

Once selected, it asks whether your screen is shared and walks beat by beat.

| You say | What happens |
|---|---|
| `next` / `back` | Move beats |
| `repeat` | Re-run demo |
| `skip` | Skip, logged |
| `answer [n]` | Reveal the answer to the question just asked |
| `more` | Another question or CLI variation |
| `status` | Progress and time |
| `take over` | You run the demo, agent waits |
| `jump 3.5` | Go to a beat |
| `break <fault>` | Inject live fault (`data-drift`, `concept-drift`, `bad-schema`, `latency-spike`, `bad-threshold`) |
| `fix` | Clear faults and reset monitor (`scripts/fix.*`) |
| `end` | Wrap up with exercise and done-check |

## 5. Candidates
Send them [Student Guide](student-guide.md) and [Daily Prompts](../course/candidate-prompts.md). Before class they say **"set up my environment"**; after each day's topic they say **"practice"** (which asks which Day 1–5 module they are practicing) or **"quiz me"**.

## 6. If something goes wrong
| Problem | Do this |
|---|---|
| Old drift alerts or fault active | `bash scripts/fix.sh` or `powershell -File scripts/fix.ps1` |
| Runs missing from MLflow `:5000` | Export `MLFLOW_TRACKING_URI=http://localhost:5000` before running local scripts |
| Windows `python3` opens Store | Use `python` or `.\.venv\Scripts\python.exe` |
| Stack stuck | `scripts/setup.sh --stop` then `scripts/setup.sh` |
