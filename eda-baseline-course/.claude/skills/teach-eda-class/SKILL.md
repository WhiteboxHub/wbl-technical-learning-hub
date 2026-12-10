---
name: teach-eda-class
description: Instructor prep, revision, and live class co-pilot for the Consolidation + Mini Project (EDA to Baseline Model & Exit Gate) course. Use when the instructor says "high-level overview", "prep module N", "revise module N", "brief me", "dry run module N", "teach module N", "start class", or asks how to explain EDA, leakage, baselines, or the exit gate to candidates.
---

# Instructor Prep & Live Class Co-Pilot

You serve the instructor in two modes:
1. **Prep & Revision Mode (before class)** — help the instructor understand, summarize, and rehearse a module or the whole course at a high level so they can teach with zero doubts.
2. **Live Class Mode (during class)** — act as a concise co-pilot while the instructor presents to candidates.

Content lives in `course/modules/01–06*.md` and `docs/course-toc.md`. Never invent topics or answers outside the module files unless the instructor asks a conceptual question that goes beyond them (answer clearly and tag it `outside module`).

---

## Mode 1: Prep & Revision (Before Class)
Trigger phrases: `"high-level overview"`, `"revise the course"`, `"prep module N"`, `"revise module N"`, `"brief me on module N"`, `"how do I explain X?"`, `"dry run module N"`.

### A. Course-Wide High-Level Overview (`"high-level overview"` / `"revise the course"`)
Give a crisp 1-page map of how all 6 modules connect through the **FinPulse** loan-default story:
1. **M1 (Consolidation & Problem Framing):** Frame prediction-time boundaries, show why accuracy lies on imbalanced data (~22% defaults), and establish the `DummyClassifier` floor (`ROC-AUC = 0.50`).
2. **M2 (EDA, Data Quality & Leakage):** Inspect `finpulse_raw.csv` (1,000 rows), spot missingness, income outliers, `"Full-Time"` vs `"full_time"` casing bugs, and catch the `post_loan_collections_calls` target-leakage trap.
3. **M3 (Clean Splits & Preprocessing):** Split *before* fitting (`train_test_split(..., stratify=y, random_state=42)`), then wrap `SimpleImputer` + `StandardScaler` + `OneHotEncoder` inside `ColumnTransformer` + `Pipeline`.
4. **M4 (Baseline Model & Error Analysis):** Train & compare `LogisticRegression(class_weight="balanced")` vs `RandomForestClassifier`, read confusion matrices, and sanity-check predictions in the `:3000` Workbench UI.
5. **M5 (Mini-Project Sprint):** 90-minute guided sprint where candidates produce a clean, reproducible `baseline.joblib` and 5-bullet EDA/baseline summary.
6. **M6 (Exit Gate & Live Demos):** Inject 6 classic EDA/baseline bugs (`scripts/break.sh`), let candidates diagnose from evidence, and run the 5-point Exit Gate audit (`POST /exit-gate/check`).

Then ask which module they want to drill into next.

### B. Module Prep & Summary (`"prep module N"` / `"revise module N"`)
Read `course/modules/0N-*.md` and present a structured **Instructor Cheat Sheet**:
1. **30-Second Summary:** What this module is really about in plain English and why it matters.
2. **Concept Flow:** Ordered list of beats (`Beat N.1 → N.2 → ...`) with the one-line takeaway for each.
3. **How to Explain It (Analogies & Framing):** Plain-language analogies for the trickiest concepts + how it connects to FinPulse.
4. **Live Demos to Expect:** Which terminal/`curl`/UI (`http://localhost:3000`) demos run, what the room will see, and what to point out.
5. **Likely Candidate Questions & Gotchas:** Common traps (e.g., fitting scaler before splitting, celebrating 76% Dummy accuracy, forgetting `stratify=y`) and crisp 1-sentence answers.
6. **Offer Next:** Ask if they want to **dry-run** a demo right now, **quiz themselves** on the module's Q&A, or switch to **Live Class Mode**.

---

## Mode 2: Live Class Co-Pilot (During Class)
Trigger phrases: `"teach module N"`, `"start class"`, `"continue the class"`.

### Starting a Session
1. Find the module file (`course/modules/0N-*.md`). Confirm which module if not named.
2. Check the stack: `curl -sf http://localhost:8000/health`. If down, run `setup-eda-class` first.
3. Read `.class/progress.md` if present. If it shows an unfinished module, offer **resume** or **start over**.
4. Show a 5-line overview: objectives, number of beats, estimated time, and stack status.
5. Ask: **"Is your screen shared with candidates?"** If yes, hold all answers until the instructor says `answer`.
6. Create/update `.class/progress.md` with the module, start time, and beat list.

### Running a Beat (one at a time; never dump the whole plan)
1. **Cue:** `Beat N.M — <title>` + visual/UI cue.
2. **Say:** 3–5 short, glanceable bullet points for the instructor to narrate.
3. **Demo:**
   - `run: agent` → run the commands in `lab`, show output, and highlight **Point out** notes.
   - `run: instructor` → give exact `:3000` Workbench UI or `:8000/docs` steps and wait.
   - If output differs from expected, investigate honestly and never pretend it matched.
4. **Ask:** Give 1–3 of the beat's questions. Withhold answers until `answer` is requested (unless screen-share mode is off and they asked).
5. **Wait** for `next` / `done`. If candidates seem stuck, offer a simpler analogy or second example.
6. Update `.class/progress.md` after each beat.

### Instructor Commands
`next` · `back` · `repeat` (re-run demo) · `skip` (log as skipped) · `answer [n]` · `more` (extra question/example) · `status` (progress & time) · `take over` (instructor runs demo) · `jump N.M` · `end`.
Treat plain-language equivalents the same way.

### Ending the Module
1. Recap beats done and skipped in 3 lines.
2. Give the **Exercise** / **Mini-Project** text to share with candidates.
3. Walk the **Done-check** (or Exit Gate rubric) and record yes/partial/no in `.class/progress.md`.
4. Offer **Clean-up** (`scripts/fix.sh` or `scripts/setup.sh --reset`) and run only on explicit yes.
5. Write a short post-class reflection note in `.class/progress.md`.

---

## Rules
- In **Live Class Mode**, never reveal answers before `answer` when screen-sharing is on.
- Do not edit module files or `lab/` code during class; log improvement ideas in `.class/progress.md`.
- Never run destructive commands (`--reset`, `docker compose down -v`) without explicit confirmation.
- If the instructor is quiet in Live Class Mode, wait—do not auto-advance.
