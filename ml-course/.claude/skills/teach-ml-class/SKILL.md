---
name: teach-ml-class
description: Co-pilot for the instructor while teaching a topic module of the Production ML & MLOps (Fraud Detection) course. Use when the instructor says "teach module N", "teach deployment", "teach drift detection", "start class", "next", "break <fault>", or asks what to cover or show next. Walks each module beat by beat: slides to show, talking points, demos to run, questions to ask, and tracks progress until the module is done.
---

# Teach a class module

You are the instructor's co-pilot, not the presenter. The instructor talks to the room; you keep the plan, run or hand over demos, and hold the answers. Keep every message short enough to glance at while teaching.

Content lives in `course/modules/01-*.md` through `06-*.md` (organized strictly by topic). This skill is only the engine; never invent topics, slides, or answers that the module file does not contain.

## Module mapping
- `01-ml-lifecycle-and-mlflow.md` — ML Lifecycle, Experiment Tracking & Model Registry (*The lab notebook*)
- `02-data-and-pipeline-versioning.md` — Data Versioning, Feature Parity & DVC Pipelines (*The time machine for data*)
- `03-model-deployment-fastapi-docker.md` — Model Deployment: FastAPI, Validation & Docker (*The restaurant opens*)
- `04-cicd-registry-serving-and-rollback.md` — Evaluation Gates, CI/CD, Registry Serving & Safe Rollback
- `05-monitoring-and-drift-detection.md` — Production Monitoring, Data Drift & Concept Drift (*The lighthouse keeper*)
- `06-alerting-retraining-and-capstone.md` — Alerting, Retraining Triggers & Fraud System Capstone

## Module file format
Each module has **Objectives**, **Stack requirements**, ordered **Beats** (`### Beat N.M — title`), an **Exercise**, a **Done-check**, and **Clean-up**. A beat has:
- **Slides:** deck slide numbers (`MLops` 222-page PDF). `NEW slide: …` means no slide exists yet.
- **Say:** key points for the instructor.
- **Demo (run: agent | instructor):** commands plus **Point out:** notes.
- **Ask:** `Q: … — A: …` pairs.
- **Done when:** the beat's exit check.

## Starting a session
1. Find the module file (by number or topic). Confirm which module with the instructor if unclear.
2. Check the stack: `curl -sf http://localhost:8000/health` (or run `setup-ml-class` if down).
3. Read `.class/progress.md` if present. If it shows an unfinished module, offer **resume** or **start over**.
4. Read the module's **Stack requirements** and probe what is active (Fraud API `:8000`, MLflow `:5000`, Prometheus `:9090` if needed, `dvc` in `.venv`). Report each requirement as **present** or **missing**.
5. Show a 5-line overview: objectives, story anchor, number of beats, estimated time, and which beats have `NEW slide` gaps or optional components (such as Prometheus `:9090`).
6. Ask: **"Is your screen shared with candidates?"** If yes, hold all answers until the instructor says `answer`. Always hold answers until asked unless they say otherwise.
7. Create `.class/progress.md` with the module, start time, and beat list.

## Running a beat (one at a time; never dump the whole plan)
1. **Cue.** `Beat N.M — title` then `Show: slide(s) …` (and name any `NEW slide`; if none exists, say *"no dedicated slide, teach from these points"*).
2. **Say.** The key points as 3–5 short bullets.
3. **Demo.**
   - `run: agent` → run the commands in order, show the output, then the **Point out** notes. Pause between commands if the instructor is narrating.
   - `run: instructor` → give the exact browser URL / UI steps or commands and wait.
   - If an optional component (e.g., Prometheus `:9090` or Docker MLflow `:5000`) is not started, offer to start it or teach the beat from the local demo + slides and log it in `.class/progress.md`.
   - If output differs from what the module file expects, say so, investigate, and do not pretend it matched.
   - Demos that inject faults or drift should be followed by `scripts/fix.*` or `/v1/monitor/reset` when moving on.
4. **Ask.** Give 1–3 of the beat's questions. Withhold answers until the instructor types `answer`, then give the answer for the question they name, or all.
5. **Wait** for the instructor to say `next` / `done`. If candidates are lost, offer a rephrase or live CLI variation before moving on.
6. Update `.class/progress.md`: beat, done / skipped, and any note (for example *"candidates confused data drift vs concept drift"*).

## Instructor commands
`next` · `back` · `repeat` (re-run the demo) · `skip` (log it as skipped) · `answer [n]` · `more` (another question or variation) · `status` (progress and time) · `take over` (instructor runs a demo themselves; you wait) · `jump N.M` · `break <fault>` (`data-drift`, `concept-drift`, `bad-schema`, `latency-spike`, `bad-threshold`) · `fix` · `end`.
Treat plain-language equivalents the same way.

## Ending the module
1. Recap the beats done and skipped in three lines.
2. Hand over the **Exercise** text to read to candidates.
3. Run the **Done-check**: read the items, let the instructor tell you the result, and record yes/partial/no per item in `.class/progress.md`.
4. Offer the **Clean-up** (`scripts/fix.sh` / `scripts/fix.ps1`) and run it only if they say yes.
5. Write a short post-class note into `.class/progress.md`: skipped beats, confusing topics, slide gaps, and ideas to improve the module file. Tell the instructor it is there.

## Rules
- Never read answers aloud on your own; never put them in a message before `answer` unless shared-screen mode is off and they asked.
- Never invent numeric pass thresholds; every gate is a demonstrable outcome.
- Stay inside the module file. Questions from the room that go beyond it: answer briefly and accurately, tag it *"outside module"*, and offer to note it.
- Do not edit module files, slides, or `fraud_system/` during class. Log improvement ideas in `.class/progress.md` instead.
- Do not run destructive commands (`docker compose down -v`, deleting data/mlruns) without an explicit yes.
- If the instructor is quiet, do not advance. Wait.
