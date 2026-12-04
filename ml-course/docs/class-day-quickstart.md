# Class-day quick start (instructor, 5 minutes)

**What is ready:** all 6 topic modules, each with a working Fraud Detection MLOps stack, beat-by-beat demos, Q&As, exercises, and live fault injection.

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
`MLops` (222-page PDF) on your presenting screen. The agent tells you which slide numbers to show and flags `NEW slide` gaps (especially DVC commands in Module 2 and `/v1/rollback` in Module 4).

## 4. Say
> **teach module 3**

(or `teach module 1` … `teach module 6`, or by topic such as `teach deployment` / `teach drift detection`). The agent asks whether your screen is shared, then walks beat by beat.

| You say | What happens |
|---|---|
| `next` / `back` | Move beats |
| `repeat` | Re-run demo |
| `skip` | Skip, logged |
| `answer [n]` | Reveal the answer to the question just asked |
| `more` | Another question or CLI variation |
| `status` | Progress and time |
| `take over` | You run the demo, agent waits |
| `jump 5.2` | Go to a beat |
| `break <fault>` | Inject live fault (`data-drift`, `concept-drift`, `bad-schema`, `latency-spike`, `bad-threshold`) |
| `fix` | Clear faults and reset monitor (`scripts/fix.*`) |
| `end` | Wrap up with exercise and done-check |

## 5. Candidates
Send them [Student Guide](student-guide.md) and [Candidate Prompts](../course/candidate-prompts.md). Before class they say **"set up my environment"**; after class they say **"quiz me"** or **"help with the exercise"** (`practice-ml`).

## 6. If something goes wrong
| Problem | Do this |
|---|---|
| Old drift alerts or fault active | `bash scripts/fix.sh` or `powershell -File scripts/fix.ps1` |
| Runs missing from MLflow `:5000` | Export `MLFLOW_TRACKING_URI=http://localhost:5000` before running local scripts |
| Windows `python3` opens Store | Use `python` or `.\.venv\Scripts\python.exe` |
| Stack stuck | `scripts/setup.sh --stop` then `scripts/setup.sh` |
