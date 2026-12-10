# Consolidation + Mini Project: EDA to Baseline Model — Demos & Exit Gate

Running example: **FinPulse** (loan default & credit risk prediction on a messy 1,000-row tabular dataset with missing values, outliers, class imbalance, and a deliberate target-leakage trap).

## Guides
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Guide](docs/instructor-guide.md) — setup, running demos, Mini Project & Exit Gate facilitation
- [Student Guide](docs/student-guide.md) — laptop setup, EDA-to-Baseline cheat sheet, Mini Project & Exit Gate checklist
- [Course Table of Contents](docs/course-toc.md) — 6-module consolidation, demo & exit-gate syllabus

## Start the stack
Requires Docker Desktop running.

```bash
scripts/setup.sh
```

- EDA & Baseline API: http://localhost:8000/docs (Swagger UI)
- Interactive Workbench UI: http://localhost:3000
- Health check: http://localhost:8000/health

Run the test suite:

```bash
docker compose run --rm lab pytest -q
```

Reset dataset, artifacts & fault state:

```bash
scripts/setup.sh --reset
```

## Endpoints
| Method | Path | Notes |
|---|---|---|
| GET | `/health` | Liveness + dataset & baseline artifact status |
| GET | `/eda/summary` | Row count, missingness, target balance, leakage scan |
| GET | `/eda/columns` | Per-column dtype, nulls, min/max/top values |
| POST | `/baseline/train` | Train `dummy`, `logreg`, or `rf` with leak-free `Pipeline` |
| POST | `/baseline/predict` | Score a single loan application |
| POST | `/exit-gate/check` | Run the 5-point Exit Gate audit on the baseline pipeline |

## Layout
```
docker-compose.yml       lab (pandas + scikit-learn + FastAPI on :8000) + web (:3000)
lab/                     Python package (eda_lab/: data_gen, eda, pipeline, exit_gate, server) + tests/
web/                     Interactive FinPulse EDA & Baseline Workbench (:3000)
scripts/                 setup.sh, smoke.sh, break.sh, fix.sh
course/modules/          6 beat-by-beat modules (01-consolidation .. 06-exit-gate-and-demos)
course/stack-backlog.md  component inventory & verification matrix
.claude/skills/          setup-eda-class, teach-eda-class (instructors); setup-candidate, practice-eda (candidates)
docs/                    quick start, TOC, instructor & student guides
```

