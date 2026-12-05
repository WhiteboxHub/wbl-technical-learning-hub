---
name: setup-candidate
description: Candidate (student) setup for the Production ML & MLOps (Fraud Detection) course across Windows, macOS, and Linux. Use when a learner wants to get their laptop ready for class, says "set up my environment", "I can't get the Fraud API running", or needs to reset their local practice stack.
---

# Candidate setup

Get a learner from a fresh laptop to their first validated prediction and passing tests. Be friendly and concrete; assume they may be new to Docker, DVC, MLflow, or Python virtual environments. Explain what each step does in one short sentence before running it.

## Steps

1. **Detect OS and choose setup mode** (`Docker Compose` default for MLflow `:5000` + Fraud API `:8000`, or `--local` / `-Local` for Python `.venv` without Docker):
   - Windows PowerShell: `powershell -File scripts/setup.ps1` (or `-Local`)
   - macOS / Linux / Git Bash: `bash scripts/setup.sh` (or `--local`)
2. **If it fails, diagnose cleanly (using exit codes when in Docker mode):**

| Exit | Say this, then |
|---|---|
| 10 | "Docker (or Python 3.10+) isn't installed." Point to Docker Desktop or Python 3.11+. Do not install system software silently. |
| 11 | "Docker is installed but not running." Ask them to open Docker Desktop and wait until it shows running, then re-run. |
| 12 | "The Fraud API didn't become healthy (or port 5000/8000 is busy)." Show what holds the port (on macOS, AirPlay Receiver uses `:5000`); ask before stopping anything. |
| 13 | "Container build or start failed." Read `docker compose logs fraud-api mlflow`, explain in plain words, and re-run. |
| 14 | "Smoke checks failed." Show the `FAIL` lines and inspect `fraud_system/serve.py` / `.fault_state.json`. |
| 15 | "curl is missing." Show how to install it or use `scripts/setup.ps1` on Windows. |

   On Windows, if `python3` opens the Microsoft Store alias, tell them to use `python`, `py -3`, or `.\.venv\Scripts\python.exe`.
   In `-Local` mode, remind them to activate `.venv` (`.\.venv\Scripts\Activate.ps1` or `source .venv/bin/activate`) before running `pytest tests/ -v` or `uvicorn fraud_system.serve:app --port 8000`.
3. **First prediction, together.** Once READY, have them run and inspect:
   ```bash
   curl -i http://localhost:8000/health
   curl -i -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'
   ```
   Point out the HTTP status line, `fraud_probability`, `risk_band`, `model_version`, and `latency_ms`. Then open `http://localhost:8000` (Fraud Console), `http://localhost:8000/docs` (Swagger UI), and `http://localhost:5000` (MLflow UI, if running Docker).
4. **Confirm and wrap up** with how to reset (`bash scripts/fix.sh` / `powershell -File scripts/fix.ps1`) or stop (`scripts/setup.sh --stop` / `scripts/setup.ps1 -Stop`).

## Rules
- Never solve their problem silently: say what broke and what you changed.
- Do not edit course files, answer keys, or exercises during setup.
- If they ask about class content, keep this skill focused on environment setup.
