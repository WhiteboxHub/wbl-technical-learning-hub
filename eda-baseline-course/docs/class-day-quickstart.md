# Class-day quick start (instructor, 5 minutes)

1. Open `eda-baseline-course/` in a **new Claude Code session**.
2. Start Docker Desktop, then say **`"set up the class"`** (runs `scripts/setup.sh`).
3. Open `http://localhost:3000` (Workbench UI) and `http://localhost:8000/docs` (Swagger UI).
4. Before class: say **`"high-level overview"`** or **`"prep module 1"`** to revise.
5. In class: say **`"teach module 1"`** (through `6`). Use `next`, `back`, `answer`, `skip`, `end`.
6. Module 6 faults: `scripts/break.sh <fault>` → candidates diagnose → `scripts/fix.sh`.
7. After class: `scripts/setup.sh --stop`.

