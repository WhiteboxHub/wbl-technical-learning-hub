---
name: setup-candidate
description: Set up a candidate's local environment for the MLOps (DVC & Lifecycle) course. Use when a candidate says "set up my environment", "nothing works", "API isn't responding", or "start the MLOps lab". Checks Python/Git/DVC/Docker, runs scripts/setup.sh, verifies tests, and prints READY.
---

# Candidate Environment Setup

1. Verify `python3 --version` and `git --version`.
2. Run `bash scripts/setup.sh` inside `mlops-course/`.
3. Confirm `data/processed/train.csv`, `models/model.pkl`, and `metrics.json` exist and unit tests pass.
4. Explain how to start the API (`python3 api/app.py`) and open `web/index.html` (or `bash scripts/setup.sh --docker` for MLflow `:5000` and MinIO `:9001`).
5. Print **READY** when verified.
