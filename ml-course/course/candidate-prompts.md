# Production ML & MLOps — Segregated Daily Prompts (Instructor & Candidate)

Each day covers one dedicated topic/module (**Monday–Friday**). Use the **Universal Prompts** below to let the AI ask which module you are working on, or copy a **Day-Specific Prompt** directly.

---

## Universal "Select Module First" Prompts

### Instructor Entry Prompt (asks which Day/Module you are teaching)
> `Start today's ML class. First ask me which module (Day 1 Monday through Day 5 Friday) I am going to teach today, verify the stack requirements for that module only, and then walk me through it beat by beat.`

### Candidate Entry Prompt (asks which Day/Module you are practicing)
> `Practice Coach: I want to practice today's MLOps topic. First ask me which module (Day 1 Monday through Day 5 Friday) I am working on and whether I want Tutor, Practice Exercise, Code Review, or Quiz mode.`

---

## Candidate Practice Workflow (Per Day, ~2 hours)

| Step | Time | What to Do |
|---|---|---|
| **Tutor Agent** | 30 min | Rebuild the day's story using its Story Anchor; close gaps from class. |
| **Practice Agent** | 45 min | Run hands-on tasks locally with terminal/API evidence (`curl`, `pytest`, MLflow, DVC). |
| **Coding Agent** | 30 min | Build and review code with hints before solutions (`question -> hint -> outline -> code`). |
| **Quiz Agent** | 15 min | Closed-book quiz for that module; weak areas logged in `.practice/progress.md`. |
| **Summary Report** | 5 min | Share your Progress Report block with your instructor. |

### Practice Checklist (Per Module)
- [ ] Module selected (Day 1–5)
- [ ] Tutor session done — I can retell the module's story without notes
- [ ] Practice work done locally with terminal/file evidence saved
- [ ] Quiz taken; weak areas recorded in `.practice/progress.md`
- [ ] Progress Report sent to the instructor

---

## Day 1 (Monday) — ML Lifecycle + MLflow Experiment Tracking
- **Module file:** `course/modules/01-ml-lifecycle-and-mlflow.md` · **Demos:** `m01_01` .. `m01_03`
- **Core takeaway:** *An experiment you cannot reproduce is a rumour. MLflow is the lab notebook that turns rumours into engineering.*
- **Instructor Prompt:** `Teach Module 1 (Monday: ML Lifecycle + MLflow Experiment Tracking) beat by beat from course/modules/01-ml-lifecycle-and-mlflow.md.`
- **Candidate Tutor:** `Tutor Agent (Module 1 - Monday): Teach back ML Lifecycle & MLflow Experiment Tracking using the lab notebook story anchor. Ask me one question at a time, wait for my answer, and correct me before moving on.`
- **Candidate Practice:** `Practice Agent (Module 1 - Monday): Give me hands-on tasks for the 6-stage ML lifecycle, accuracy paradox, MLflow tracking (C and threshold runs), and Model Registry promotion. Check my evidence after each task.`
- **Candidate Coding:** `Coding Agent (Module 1 - Monday): Review my fraud_system/train.py or MLflow experiment changes in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder.`
- **Candidate Quiz:** `Quiz Agent (Module 1 - Monday): Quiz me on course/modules/01-ml-lifecycle-and-mlflow.md, one question at a time, no answers until the end, and close with the Progress Report block.`

---

## Day 2 (Tuesday) — DVC + Data and Pipeline Versioning
- **Module file:** `course/modules/02-data-and-pipeline-versioning.md` · **Demos:** `m02_01` .. `m02_03`
- **Core takeaway:** *Code without its data is a recipe without the ingredients list from that day. DVC is how the ingredients get remembered.*
- **Instructor Prompt:** `Teach Module 2 (Tuesday: DVC + Data and Pipeline Versioning) beat by beat from course/modules/02-data-and-pipeline-versioning.md.`
- **Candidate Tutor:** `Tutor Agent (Module 2 - Tuesday): Teach back DVC data/pipeline versioning & feature parity using the time machine story anchor. Ask one question at a time and wait for my answer.`
- **Candidate Practice:** `Practice Agent (Module 2 - Tuesday): Give me hands-on tasks for .dvc pointers and rollback, dvc.yaml + dvc repro incremental runs, data_sha256 silent-edit detection, and feature parity in fraud_system/features.py.`
- **Candidate Coding:** `Coding Agent (Module 2 - Tuesday): Review my dvc.yaml / params.yaml / fraud_system/features.py changes in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder.`
- **Candidate Quiz:** `Quiz Agent (Module 2 - Tuesday): Quiz me on course/modules/02-data-and-pipeline-versioning.md, one question at a time, no answers until the end, and close with the Progress Report block.`

---

## Day 3 (Wednesday) — Model Deployment: FastAPI + Docker
- **Module file:** `course/modules/03-model-deployment-fastapi-docker.md` · **Demos:** `m03_01` .. `m03_04`
- **Core takeaway:** *Deployment is the moment ML becomes a product — with Pydantic contracts, Docker containers, health checks, fast rollback, and latency SLAs.*
- **Instructor Prompt:** `Teach Module 3 (Wednesday: Model Deployment - FastAPI + Docker) beat by beat from course/modules/03-model-deployment-fastapi-docker.md.`
- **Candidate Tutor:** `Tutor Agent (Module 3 - Wednesday): Teach back Model Deployment (REST/batch/streaming, FastAPI lifespan, Pydantic 200 vs 422, Docker, /v1/rollback, p50/p95 latency) using the restaurant story anchor. Ask one question at a time.`
- **Candidate Practice:** `Practice Agent (Module 3 - Wednesday): Give me hands-on tasks against localhost:8000 for /health, /v1/model-info, /v1/predict (200 and 422), Docker Compose, /v1/rollback round trip, and p95 latency checks. Verify my curl/pytest output at each step.`
- **Candidate Coding:** `Coding Agent (Module 3 - Wednesday): Review my FastAPI serving (fraud_system/serve.py), Pydantic schemas, Dockerfile, or tests/test_api_serving.py changes in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder.`
- **Candidate Quiz:** `Quiz Agent (Module 3 - Wednesday): Quiz me on course/modules/03-model-deployment-fastapi-docker.md, one question at a time, no answers until the end, and close with the Progress Report block.`

---

## Day 4 (Thursday) — Monitoring + Drift Detection
- **Module file:** `course/modules/04-monitoring-and-drift-detection.md` · **Demos:** `m04_01` .. `m04_03`
- **Core takeaway:** *Deployment is day one of exposure to a changing world. Monitoring and tuned alerts tell you when the world moved before your users pay the price.*
- **Instructor Prompt:** `Teach Module 4 (Thursday: Monitoring + Drift Detection) beat by beat from course/modules/04-monitoring-and-drift-detection.md.`
- **Candidate Tutor:** `Tutor Agent (Module 4 - Thursday): Teach back Monitoring & Drift Detection (4 monitoring layers, Data Drift vs Concept Drift, PSI & KS, delayed /v1/feedback, Prometheus, and alert tuning) using the lighthouse keeper story anchor. Ask one question at a time.`
- **Candidate Practice:** `Practice Agent (Module 4 - Thursday): Give me hands-on tasks using /v1/monitor/simulate (clean, data_drift, concept_drift), /v1/monitor/drift, /v1/feedback, /metrics, and monitoring/alerts.yml. Verify my output after each task.`
- **Candidate Coding:** `Coding Agent (Module 4 - Thursday): Review my monitoring/drift or alert rule changes (fraud_system/monitor.py, monitoring/alerts.yml, tests/test_monitoring_drift.py) in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder.`
- **Candidate Quiz:** `Quiz Agent (Module 4 - Thursday): Quiz me on course/modules/04-monitoring-and-drift-detection.md, one question at a time, no answers until the end, and close with the Progress Report block.`

---

## Day 5 (Friday) — Worked Template Build: MLOps Fraud Detection System
- **Module file:** `course/modules/05-fraud-detection-system-build.md` · **Demos:** `m05_01` + `scripts/break.*`
- **Core takeaway:** *Tracking, data versioning, CI/CD gates, serving, and monitoring only become engineering when one Fraud Detection system wires them end to end.*
- **Instructor Prompt:** `Teach Module 5 (Friday: Worked Template Build - MLOps Fraud Detection System) beat by beat from course/modules/05-fraud-detection-system-build.md.`
- **Candidate Tutor:** `Tutor Agent (Module 5 - Friday): Walk me through the complete Fraud Detection MLOps pipeline end to end (DVC -> features.py -> train/MLflow -> evaluate/CI -> FastAPI/Docker -> Monitoring -> Retraining), one question at a time.`
- **Candidate Practice:** `Practice Agent (Module 5 - Friday): Guide me through verifying all 4 PM End-of-Week Outcomes (MLflow tracked/registered model, DVC reproducible pipeline, FastAPI inside Docker, and drift monitoring) plus diagnosing faults with scripts/break.*.`
- **Candidate Coding:** `Coding Agent (Module 5 - Friday): Review my Fraud Detection capstone extension (features.py, train.py, evaluate.py, serve.py, monitor.py, tests/) in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder.`
- **Candidate Quiz / Capstone:** `Quiz Agent (Module 5 - Friday): Run a closed-book quiz across all 5 daily modules (MLflow, DVC, FastAPI+Docker+Rollback, Monitoring+Drift+Alerts, Fraud System CI/CD & Fault Lab), one question at a time, and close with my Capstone Readiness Report.`

---

## Progress Report Template
```markdown
## Production ML & MLOps Progress Report — Day <1-5> (<Topic>)
- **Story retell:** <1-2 sentences in your own words>
- **Hands-on evidence:** <commands run / files created / test results>
- **Quiz score & weak areas:** <topics solid vs weak areas logged in .practice/progress.md>
- **Open questions:** <any blockers for the instructor>
```
