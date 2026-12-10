---
name: setup-eda-class
description: Instructor setup for the Consolidation + Mini Project (EDA to Baseline Model & Exit Gate) course. Use when an instructor says "set up the class", "get ready to teach", or the lab stack is not running. Checks Docker, builds the pandas/scikit-learn/FastAPI container, runs the smoke test, and reports readiness.
---

# Instructor setup

Gets the instructor's machine ready to teach. `scripts/setup.sh` does the heavy lifting; your job is to run it, handle exit codes, and verify readiness.

## Steps

1. **Run `scripts/setup.sh`** from the repo root.
2. **Handle the exit code:**

| Exit | Meaning | What to do |
|---|---|---|
| 0 | Ready | Go to step 3 |
| 10 | Docker missing | Tell the instructor to install Docker Desktop. Do not install it for them. |
| 11 | Docker not running | On macOS, ask before `open -a Docker`, wait for `docker info`, re-run. |
| 12 | Port 8000 or 3000 in use | Show which process holds the port; ask before stopping anything. |
| 13 | Lab API unhealthy | Check `docker compose logs lab`, explain the cause, fix if in repo, re-run. |
| 14 | Smoke test failed | Show FAIL lines, investigate against `lab/eda_lab/`, re-run. |
| 15 | curl missing | Ask them to install curl. |

3. **Verify environment:**
   - `curl -s localhost:8000/health` returns `status: ok`
   - `curl -sI localhost:8000/docs` returns 200
   - `curl -sI localhost:3000` returns 200
   - `docker compose run --rm lab pytest -q` passes
4. **Report readiness checklist** with URLs (`http://localhost:3000`, `http://localhost:8000/docs`) and reset/stop commands.

