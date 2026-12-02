---
name: setup-candidate
description: Prepare a student laptop for practicing Statistics & Probability for ML. Verifies Python 3.10+, checks demos and starter TODO exercises, initializes .practice/progress.md only, and enforces strict Student Mode isolation.
---

# Setup Candidate (Student Mode)

Run this workflow when a student says **"setup candidate"**, **"prepare my laptop"**, **"student setup"**, or `/setup-candidate`.

## Isolation Rule

- **Student Mode Boundary:** Never inspect, read, summarize, or expose `course/modules/`, `course/solutions/`, or `.class/`. Work only with `docs/student-guide.md`, `students/`, `exercises/`, `demos/`, and `.practice/progress.md`.

## Steps

1. **Run student-only setup:**
   ```bash
   bash scripts/setup.sh --student
   ```
   - Verifies Python 3.10+, runs all 5 interactive demos (`demos/demo_01..05`), checks the 3 generated SVG plots in `demos/output/`, compiles and verifies starter exercises `exercises/exercise_01..03.py`, and creates `.practice/progress.md` ONLY (does not touch `.class/`).
   - To reset personal practice tracking later (requires explicit `--student` target and confirmation):
     ```bash
     bash scripts/setup.sh --reset --student
     ```

2. **Point student to their study path:**
   - Plain-English summaries: `students/learning-guide.md`
   - Real-world scenarios & quick rules: `students/scenarios-and-cheat-sheet.md`
   - Practice bank & mixed quizzes: `students/self-check-quiz.md` and `students/practice-bank.md`
   - Hands-on coding starter labs (`# TODO`): `exercises/README.md`

3. **Recommend next action:**
   Invite the student to say **"practice"** for the 4-step hint ladder on any lab/concept or **"quiz me"** for a 5-question mixed recap across all 5 topics.
