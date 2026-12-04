---
name: setup-mlops-class
description: Instructor environment setup for the MLOps course. Verifies Python, Git, DVC, unit tests, and optional Docker Compose stack (MLflow + MinIO + API + Web) before class.
---

# Instructor Class Setup

1. Run `bash scripts/setup.sh` to verify preprocessing, training, evaluation, and unit tests.
2. If teaching Module 6 (Remote) or Module 8 (MLflow), run `bash scripts/setup.sh --docker` and verify `http://localhost:5000` (MLflow), `http://localhost:9001` (MinIO), `http://localhost:8000/health` (API), and `http://localhost:3000` (Web).
3. Test `bash scripts/switch-data.sh jan` and `python3 src/monitor.py --current data/seed/houses_dec_drift.csv` so live demos are verified before class.
