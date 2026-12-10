# Instructor steps: Consolidation + Mini Project (EDA to Baseline + Exit Gate)

Project folder: `eda-baseline-course/`. More detail: `docs/instructor-guide.md` and `docs/class-day-quickstart.md`.

## Before class
1. **Open `eda-baseline-course/`** in Claude Code and start a **new session** (skills in `.claude/skills/` load at session start).
2. **Start Docker Desktop** and wait until it is running.
3. Say **"set up the class"** (or run `scripts/setup.sh`).
4. Open `http://localhost:3000` (Workbench UI) and `http://localhost:8000/docs` (Swagger UI).

## Pre-class prep & revision
- Say **`"high-level overview"`** to get the 1-page consolidation map.
- Say **`"prep module 2"`** (1–6) for a 30-second summary, analogies, demos, and candidate gotchas.

## During class
- Say **`"teach module 1"`** (through `6`).
- Controls: `next`, `back`, `repeat`, `skip`, `answer [n]`, `more`, `status`, `take over`, `jump N.M`, `end`.
- In **Module 6 (Demos & Exit Gate)**, run `scripts/break.sh <fault>` one fault at a time (`data-leakage`, `target-leakage`, `unstratified-split`, `accuracy-trap`, `missing-imputer`, `missing-eval-metrics`), let candidates diagnose, then run `scripts/fix.sh`.

## Candidates
Send them `docs/student-guide.md`. Before class they say **"set up my environment"**; during/after class they say **"learn module 1"**, **"quiz me"**, or **"help with the exercise"**.

