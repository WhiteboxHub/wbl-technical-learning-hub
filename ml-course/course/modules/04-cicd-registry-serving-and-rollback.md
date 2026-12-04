# Module 4 — Evaluation Gates, CI/CD, Registry Serving & Safe Rollback

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF; slide numbers below).
**Story anchor:** *No model reaches customers on trust alone: every promotion passes an automated gate, and every launch has a 10-second reverse gear.*
Time: about 75–90 minutes with demos and questions.

## Objectives
Design automated evaluation gates before promotion, trace an ML CI/CD pipeline (`ml-course-ci.yml`), understand Staging-first validation vs direct Production pushes, and execute fast threshold/model rollbacks via `/v1/rollback` and MLflow Registry.

## Stack requirements
- Fraud API running on `http://localhost:8000` (`scripts/setup.sh` / `scripts/setup.ps1`).
- Files in repo: `fraud_system/evaluate.py`, `course/examples/ml-course-ci.yml` (reference workflow—not enabled in `.github/workflows/`), `params.yaml`.

---

### Beat 4.1 — Choosing Metrics & Automated Promotion Gates
- **Slides:** 120–127, 140, 148, 213–214
- **Say:**
  - Before deploying a candidate model, run an automated gate that returns exit code `0` (`PROMOTE`) or `1` (`HOLD`) so bad models block CI/CD automatically.
  - **Real-world lesson:** in `fraud_system/evaluate.py`, our baseline checks `recall >= min_recall_gate` (`0.70`), while Slide 213 highlights comparing `new_f1 > prod_f1` so a model can't "cheat" Recall by flagging 90% of legitimate users!
  - Let's see both what `evaluate.py` checks today and why multi-metric gates (Recall + Precision/F1) matter.
- **Demo (run: agent):** inspect `artifacts/metrics.json`, run `evaluate.py` against `params.yaml`, then test a failing gate.
  ```bash
  cat artifacts/metrics.json
  python -m fraud_system.evaluate --metrics artifacts/metrics.json --params params.yaml --out artifacts/eval_report.json
  python -c "import pathlib; pathlib.Path('/tmp/strict.yaml').write_text('monitoring:\n  min_recall_gate: 1.01\n')"
  python -m fraud_system.evaluate --metrics artifacts/metrics.json --params /tmp/strict.yaml --out /tmp/eval_fail.json; echo "exit=$?"
  cat /tmp/eval_fail.json
  ```
  **Point out:** notice `metrics.json` shows `recall: 1.0`, `precision: 0.0876`, `f1: 0.161` (`class_weight: balanced` at `threshold: 0.35`). The single-metric recall gate says `PROMOTE` (`exit=0`), whereas a strict gate returns `HOLD` (`exit=1`)—which stops CI/CD before deployment.
- **Ask:**
  - Q: Why must an evaluation gate exit non-zero (`sys.exit(1)`) on failure? — A: So CI/CD pipelines (GitHub Actions, Jenkins) fail the job and block promotion automatically.
  - Q: What risk does a Recall-only gate create? — A: A model or low threshold that flags nearly everything as fraud scores 100% Recall while flooding users with false positives (low Precision/F1).
- **Done when:** candidates can explain how `evaluate.py` acts as a CI/CD blocker.

### Beat 4.2 — CI/CD for ML (`ml-course-ci.yml`)
- **Slides:** 21–22, 165–171
- **Say:**
  - Traditional software CI runs unit tests and builds an image; **ML CI/CD** also validates data generation, model training, evaluation gates, `dvc repro` pipeline integrity, serving tests, and Docker build.
  - Trigger on code, `params.yaml`, or `dvc.yaml` changes—never manually deploy untested notebooks.
- **Demo (run: agent):** walk through `course/examples/ml-course-ci.yml` (example GitHub Actions workflow—stored under `course/examples/` for teaching rather than `.github/workflows/`) and run the same sequence locally.
  ```bash
  cat course/examples/ml-course-ci.yml
  dvc repro
  pytest tests/ -v
  ```
  **Point out:** six automated stages in CI: install deps → `data_gen` + `train` + `evaluate` → `dvc repro` → `pytest tests/ -v` → `docker build`. In a production ML repo (where this file lives in `.github/workflows/`), every PR touching `ml-course/**` proves reproducibility and serving health before merge.
- **Ask:**
  - Q: Name two checks in an ML CI pipeline that don't exist in a normal web-app CI pipeline. — A: Reproducing the data/training pipeline (`dvc repro`) and enforcing model metric gates (`evaluate.py`).
- **Done when:** they can trace each step of `ml-course-ci.yml`.

### Beat 4.3 — Staging-First Deployment & MLflow Serving
- **Slides:** 86–88, 159–160, 215–216
- **Say:**
  - Never deploy a retrained model straight to 100% of production traffic. Promote to **Staging** (`@staging`) first, run smoke/latency/shadow checks, then promote to **Production** (`@production` / `@champion`).
  - Two common ways to serve registered models:
    1. **Custom FastAPI service** (`fraud_system/serve.py` with Pydantic contracts + custom monitoring).
    2. **MLflow built-in server** (`mlflow models serve -m models:/fraud-detector/Production -p 5001`), which is framework-agnostic (`POST /invocations`).
- **Demo (run: agent):** inspect how `train.py` registers and promotes versions, and show the Registry state.
  ```bash
  python demos/m01_03_registry_promotion.py --stage Staging
  curl -s http://localhost:8000/v1/model-info
  ```
  **Point out:** holding a candidate model at `Staging` keeps live traffic on the existing Production baseline while QA/smoke checks validate the new version.
- **Ask:**
  - Q: Why validate in Staging before moving `@production`? — A: Catches schema mismatches, latency spikes, and bad thresholds before real customers are affected.
- **Done when:** they can explain the Staging → Validation → Production flow.

### Beat 4.4 — Fast Rollback: Threshold, Baseline & Container Tag
- **Slides:** 172, 217 · NEW slide: "Three levels of rollback: config/threshold, MLflow alias, container tag"
- **Say:**
  - **Rollback does NOT mean retraining.** When production misbehaves, you recover in seconds at one of three levels:
    1. **Config / threshold rollback:** adjust `threshold` or restore the baseline bundle (`POST /v1/rollback`).
    2. **Registry rollback:** move `@production` alias back to the previous validated MLflow version.
    3. **Infra rollback:** redeploy the previous immutable Docker image tag (`fraud-api:v1.0.2`).
- **Demo (run: agent):** simulate a bad threshold push, verify predictions shift, then roll back via `POST /v1/rollback`.
  ```bash
  curl -s http://localhost:8000/v1/model-info | python -c "import sys,json; d=json.load(sys.stdin); print('before:', d['model_version'], d['threshold'])"
  curl -s -X POST http://localhost:8000/v1/rollback -H "Content-Type: application/json" -d '{"threshold":0.95,"restore_baseline":false}'
  curl -s -X POST http://localhost:8000/v1/predict -H "Content-Type: application/json" -d '{"amount":1850,"hour_of_day":2,"merchant_risk_score":0.85,"tx_velocity_24h":5,"distance_from_home_km":220,"is_international":1,"card_present":0,"account_age_days":60}'
  curl -s -X POST http://localhost:8000/v1/rollback -H "Content-Type: application/json" -d '{"restore_baseline":true}'
  ```
  **Point out:** raising the threshold to `0.95` flips `is_fraud` on the exact same transaction; calling `{"restore_baseline": true}` snaps `model_version` and `threshold` (`0.35`) back immediately with zero downtime. (Note: `serve.py` keeps this baseline snapshot in memory—in full production, persist or redeploy from the MLflow Registry / image tag!)
- **Ask:**
  - Q: Why is "retrain a new model" the wrong first response during a live incident? — A: Retraining takes minutes or hours and may fail again; rolling back to a known-good version/threshold restores service in seconds.
  - Q: Name two ways to roll back a deployed ML model. — A: Revert the Docker image tag / container deployment, revert the MLflow `@production` alias, or restore a prior threshold/bundle via `/v1/rollback`.
- **Done when:** every candidate has executed a `/v1/rollback` round trip.

---

## Exercise (candidates, ~20 min)
1. Run `python -m fraud_system.evaluate` with a temporary params YAML where `min_recall_gate: 0.90`, then `1.01`, and verify the exit codes (`0` vs `1`).
2. Using `curl` or Postman (`folder 2 Rollback`), change the live threshold to `0.85`, score the same high-risk transaction before and after, and then restore the baseline (`restore_baseline: true`).
3. Propose in 2 sentences how you would upgrade `fraud_system/evaluate.py` to enforce **both** `recall >= 0.70` and a minimum `f1` or `precision` floor.
*Stretch:* Edit `fraud_system/evaluate.py` locally to also check `min_f1_gate` (default `0.0` so existing behavior works) and write a pytest assertion in `tests/test_features_and_data.py`.

## Done-check
1. Explain how `evaluate.py` stops a bad model in CI/CD.
2. Walk through the stages of `ml-course-ci.yml`.
3. Explain why Staging validation precedes Production promotion.
4. Execute a live threshold change and baseline rollback via `/v1/rollback`.

## Clean-up
```bash
curl -s -X POST http://localhost:8000/v1/rollback -H "Content-Type: application/json" -d '{"restore_baseline":true}'
rm -f /tmp/strict.yaml /tmp/eval_fail.json
```
