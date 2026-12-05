---
name: setup-ml-class
description: Instructor setup for the Production ML & MLOps (Fraud Detection) course. Use when an instructor wants to prepare their machine for teaching, says "set up the class", "get ready to teach", or the MLflow/Fraud API stack is not running. Checks prerequisites, prepares baseline data/model, starts the stack, runs smoke checks, and reports readiness.
---

# Instructor setup

Gets the instructor's machine ready to teach. The work is done by `scripts/setup.sh` (macOS/Linux/Git Bash) or `scripts/setup.ps1` (Windows PowerShell); your job is to run it, interpret the result, and fix what you safely can.

## Steps

1. **Ask Docker vs local `.venv`** if not already specified (default: Docker stack with MLflow `:5000` + Fraud API `:8000`; use `--local` / `-Local` for local Python `.venv`).
2. **Run the setup script** from the `ml-course/` root:
   - macOS / Linux / Git Bash: `bash scripts/setup.sh` (or `--local`)
   - Windows PowerShell: `powershell -File scripts/setup.ps1` (or `-Local`)
3. **Handle the exit code:**

| Exit | Meaning | What to do |
|---|---|---|
| 0 | Ready | Go to step 4 |
| 10 | Docker or Python missing | Tell the instructor to install Docker Desktop (or Python 3.10+ for local mode). Do not install it for them. |
| 11 | Docker not running | Ask them to open Docker Desktop and wait until it shows running, then re-run. |
| 12 | Fraud API failed health check (or port `:5000` / `:8000` conflict) | Check `docker compose logs fraud-api mlflow` and bound ports (on macOS, AirPlay Receiver often holds `:5000`). Ask before stopping any external process. |
| 13 | `docker compose up` failed | Read the build/compose error, fix repo issues if safe, and re-run. |
| 14 | Smoke test failed | Show the `FAIL` lines from `scripts/smoke.*`, inspect `fraud_system/serve.py`, and re-run. |
| 15 | `curl` missing | Ask them to install `curl` (or use `scripts/setup.ps1` on Windows). |

4. **Check the teaching environment** (report each as ready or missing; do not invent missing items):
   - `docs/course-toc.md` and `course/modules/01`–`06` exist
   - Fraud API health passes: `curl -sf http://localhost:8000/health` returns `{"status":"ok",...}`
   - Swagger UI loads: `curl -sI http://localhost:8000/docs` returns `200`
   - MLflow UI loads (when Docker stack is up): `curl -sf http://localhost:5000/health` returns `200`
   - Optional Postman / `pytest` / `dvc` availability
5. **Report a short readiness checklist** with URLs (Fraud Console `http://localhost:8000`, Swagger `http://localhost:8000/docs`, MLflow UI `http://localhost:5000`), and how to reset (`bash scripts/fix.sh` / `powershell -File scripts/fix.ps1`) or stop (`scripts/setup.sh --stop` / `scripts/setup.ps1 -Stop`).
6. **Point to the next step:** the instructor can start teaching any module right away with **"teach module 1"** (or name a topic such as *"teach deployment"* or *"teach drift detection"*).

## Rules
- Idempotent: running again on a healthy stack is safe and quick.
- Never kill a port-holding process without explicit instructor permission.
- Do not modify `docker-compose.yml` or `fraud_system/` just to pass setup without explaining what and why.
- Never fabricate test output; report actual smoke check output.
