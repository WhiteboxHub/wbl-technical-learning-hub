# Production ML & MLOps — Candidate Practice & Agent Prompts

After each topic module (~2 hours of self-paced practice):

| Step | Time | What to Do |
|---|---|---|
| **Tutor Agent** | 30 min | Rebuild the topic's story in your own words using its Story Anchor; fill every gap left from class. |
| **Practice Agent** | 45 min | Complete hands-on tasks locally with saved evidence (files, `curl` outputs, `pytest` / MLflow / DVC runs). |
| **Coding Agent** | 30 min | Build and review your code; hints before solutions (`question -> hint -> outline -> code`). |
| **Quiz Agent** | 15 min | Closed-book quiz on that module; weak areas logged in `.practice/progress.md` / `.candidate/state.md`. |
| **Summary Report** | 5 min | Share your Progress Report block with your instructor. |

### Practice Checklist (Per Module)
- [ ] Tutor session done — I can retell the topic's story without notes
- [ ] Practice work done, with terminal/file evidence saved
- [ ] Code runs locally on my machine *(every task runs locally with Python/Docker)*
- [ ] Quiz taken; weak areas recorded in `.practice/progress.md`
- [ ] Progress Report sent to the instructor

---

## Module 1 — ML Lifecycle, Experiment Tracking & Model Registry
- **Core takeaway:** *An experiment you cannot reproduce is a rumour. MLflow is the lab notebook that turns rumours into engineering.*
- **Tutor Prompt:** `Tutor Agent: Today we covered Module 1 (ML Lifecycle, Experiment Tracking & MLflow Model Registry). Teach it back to me using the story anchor (The lab notebook: a scientist who cannot reproduce a past result has an anecdote, not engineering). Ask me one question at a time, wait for my answer, and correct me before moving on. Do not do my assignment. End by naming my two weakest points.`
- **Practice Prompt:** `Practice Agent: Give me hands-on practice for Module 1 (6-stage ML lifecycle, accuracy paradox on imbalanced fraud data, MLflow params/metrics/artifacts/tags, and Model Registry promotion). One task at a time, real Fraud Detection scenarios, increasing difficulty. Check my evidence after each task before giving the next.`
- **Coding Prompt:** `Coding Agent: Review my Module 1 training/MLflow code in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder (question -> hint -> outline -> code) and stop at the lowest rung that unblocks me.`
- **Quiz Prompt:** `Quiz Agent: Quiz me on Module 1 from course/modules/01-ml-lifecycle-and-mlflow.md, one question at a time, no answers until the end. Score me per beat, name weak areas, update my progress file, and close with the Progress Report block.`

---

## Module 2 — Data Versioning, Feature Parity & DVC Pipelines
- **Core takeaway:** *Code without its data is a recipe without the ingredients list from that day. DVC is how the ingredients get remembered.*
- **Tutor Prompt:** `Tutor Agent: Today we covered Module 2 (Data Versioning, Feature Parity & DVC Pipelines). Teach it back to me using the story anchor (The time machine for data: Git remembers the code; DVC remembers the world the code ran on). Ask me one question at a time, wait for my answer, and correct me before moving on.`
- **Practice Prompt:** `Practice Agent: Give me hands-on practice for Module 2 (why Git fails on large data, .dvc pointers and rollback, dvc.yaml + dvc repro incremental caching, silent data edits via data_sha256, and training-serving parity in fraud_system/features.py). Check my terminal evidence after each task.`
- **Coding Prompt:** `Coding Agent: Review my DVC pipeline / feature engineering changes in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder (question -> hint -> outline -> code).`
- **Quiz Prompt:** `Quiz Agent: Quiz me on Module 2 from course/modules/02-data-and-pipeline-versioning.md, one question at a time, no answers until the end. Score me per beat, name weak areas, and close with the Progress Report block.`

---

## Module 3 — Model Deployment: FastAPI, Validation & Docker
- **Core takeaway:** *A model in a notebook helps nobody. Deployment is the moment ML becomes a product — with users, schemas, containers, and latency SLAs.*
- **Tutor Prompt:** `Tutor Agent: Today we covered Module 3 (Model Deployment: FastAPI, Pydantic Validation & Docker). Teach it back to me using the story anchor (The restaurant opens: the recipe leaves the test kitchen and has to survive paying customers). Ask me one question at a time, wait for my answer, and correct me before moving on.`
- **Practice Prompt:** `Practice Agent: Give me hands-on practice for Module 3 (REST vs batch vs streaming, FastAPI lifespan startup loading, /health and /v1/predict 200 vs 422 validation, Dockerfile layer caching, and Swagger/curl/Postman testing). Check my curl/pytest evidence after each task.`
- **Coding Prompt:** `Coding Agent: Review my FastAPI serving / Pydantic schema / Dockerfile code in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder (question -> hint -> outline -> code).`
- **Quiz Prompt:** `Quiz Agent: Quiz me on Module 3 from course/modules/03-model-deployment-fastapi-docker.md, one question at a time, no answers until the end. Score me per beat, name weak areas, and close with the Progress Report block.`

---

## Module 4 — Evaluation Gates, CI/CD, Registry Serving & Safe Rollback
- **Core takeaway:** *No model reaches customers on trust alone: every promotion passes an automated gate, and every launch has a 10-second reverse gear.*
- **Tutor Prompt:** `Tutor Agent: Today we covered Module 4 (Evaluation Gates, CI/CD, Registry Serving & Safe Rollback). Teach it back to me using its story anchor. Ask me one question at a time, wait for my answer, and correct me before moving on.`
- **Practice Prompt:** `Practice Agent: Give me hands-on practice for Module 4 (Precision/Recall/F1 thresholds, evaluate.py exit codes, ml-course-ci.yml stages, Staging-first validation, and executing /v1/rollback). Check my terminal evidence after each task.`
- **Coding Prompt:** `Coding Agent: Review my evaluation gate / rollback / test code in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder (question -> hint -> outline -> code).`
- **Quiz Prompt:** `Quiz Agent: Quiz me on Module 4 from course/modules/04-cicd-registry-serving-and-rollback.md, one question at a time, no answers until the end. Score me per beat, name weak areas, and close with the Progress Report block.`

---

## Module 5 — Production Monitoring, Data Drift & Concept Drift
- **Core takeaway:** *Deployment is not the finish line; it is day one of exposure to a changing world. Monitoring is how you discover the world moved before your users do.*
- **Tutor Prompt:** `Tutor Agent: Today we covered Module 5 (Production Monitoring, Data Drift & Concept Drift). Teach it back to me using the story anchor (The lighthouse keeper: the model does not announce when the world has moved on). Ask me one question at a time, wait for my answer, and correct me before moving on.`
- **Practice Prompt:** `Practice Agent: Give me hands-on practice for Module 5 (4 monitoring layers, Data Drift vs Concept Drift, PSI and KS p-value interpretation, delayed ground truth via /v1/feedback, and Prometheus /metrics). Check my curl/UI evidence after each task.`
- **Coding Prompt:** `Coding Agent: Review my monitoring / drift detection changes in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder (question -> hint -> outline -> code).`
- **Quiz Prompt:** `Quiz Agent: Quiz me on Module 5 from course/modules/05-monitoring-and-drift-detection.md, one question at a time, no answers until the end. Score me per beat, name weak areas, and close with the Progress Report block.`

---

## Module 6 — Alerting, Retraining Triggers & Fraud System Capstone
- **Core takeaway:** *Tracking, data versioning, serving, and monitoring only become engineering when one real system wires them end to end.*
- **Tutor Prompt:** `Tutor Agent: Walk me through the complete Fraud Detection MLOps story across Modules 1–6 (lab notebook -> time machine -> restaurant -> evaluation gate -> lighthouse -> closed feedback loop), one question at a time. Where my trace breaks, reteach that piece only.`
- **Practice Prompt:** `Practice Agent: Walk me through verifying all 4 Exit Gate outcomes on my local Fraud Detection build (MLflow run + registered model, DVC pipeline dvc repro, Dockerized FastAPI /health + /v1/predict 200/422 + /v1/rollback, and live drift detection alert + reset) and diagnosing faults with scripts/break.*. Check my evidence at each step.`
- **Coding Prompt:** `Coding Agent: Review my Fraud Detection capstone extension (features.py, train.py, evaluate.py, serve.py, monitor.py, tests/) in order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder.`
- **Quiz / Capstone Prompt:** `Quiz Agent: Run a closed-book quiz across all 6 modules (reproducibility, DVC vs MLflow, FastAPI validation & Docker, CI/CD & rollback, data vs concept drift, alerting & retraining), one question at a time, no answers until the end. Close with my Capstone Readiness Report.`

---

## Progress Report Template
```markdown
## Production ML & MLOps Progress Report — <Module / Topic>
- **Story retell:** <1-2 sentences in your own words>
- **Hands-on evidence:** <commands run / files created / test results>
- **Quiz score & weak areas:** <topics solid vs weak areas logged in .practice/progress.md>
- **Open questions:** <any blockers for the instructor>
```
