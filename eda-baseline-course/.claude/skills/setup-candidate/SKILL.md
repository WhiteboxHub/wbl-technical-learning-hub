---
name: setup-candidate
description: Candidate (student) setup for the Consolidation + Mini Project (EDA to Baseline Model & Exit Gate) course. Use when a candidate says "set up my environment", "I can't get the lab running", or needs to reset their stack.
---

# Candidate setup

Get a learner from a fresh laptop to their first EDA summary and baseline check.

## Steps
1. **Run `scripts/setup.sh`** from the repo root.
2. **Handle exit codes:** `10` Docker missing, `11` Docker not running, `12` Port 8000/3000 in use (ask before stopping), `13/14` read `docker compose logs lab`, `15` curl missing. On Windows, require WSL2 or Git Bash.
3. **First check together:**
   ```bash
   curl -s http://localhost:8000/eda/summary | python3 -m json.tool
   ```
   Then open `http://localhost:3000` (Workbench UI) and `http://localhost:8000/docs` (Swagger UI).
4. **Wrap up** with how to reset (`scripts/setup.sh --reset`) and stop (`scripts/setup.sh --stop`).

## Rules
- Explain each step in one short sentence before running it.
- Do not edit course files or answer keys during setup.

