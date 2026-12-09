# Instructor Steps: How to Start and Teach the Class

Course: **Classical ML — Regression, Classification, and Metrics** (Week 2 AM — Thursday), taught with an AI co-pilot and the **Apprentice Chef** kitchen workbench.  
Project folder: `classical-ml-course/`. Full details: [Instructor Guide](docs/instructor-guide.md) and [Class-Day Quickstart](docs/class-day-quickstart.md).

## Before Class

1. **Open the `classical-ml-course/` folder** in Claude Code or Antigravity and start a **new session** so `.claude/skills/` loads cleanly.
2. **Run environment setup:** say **"set up the class"** (or run `python scripts/setup.py`). Confirm it prints `READY`.
3. **Open the slides:** *ML Fundamentals* presentation (`pp. 145–397` & `470` — see `course/slides/classical-ml-slide-map.md` for exact slide numbers per topic).

## Starting the Class

1. Say **"teach module 0"** (or **"start class"**) for Act 1, then **"teach module 1"** through **"teach module 6"** (or walk continuously with `next`).
2. When the agent asks **"Is your screen shared?"**, confirm **yes** so Beat and Exit Check answers stay hidden until you ask for them.

## Live Session Flow & Timing (~3 Hours + Break)

| Command / Module | Topic | Primary Demo |
|---|---|---|
| `teach module 0` | Act 1 — Apprentice Chef Hook (~15 min) | Preview `demos/demo1_overfitting_polynomials.py` |
| `teach module 1` | Train/Val/Test Split & Data Leakage (~25 min) | `demos/demo0_leakage_trap.py` |
| `teach module 2` | Linear/Poly Regression, Overfitting, Ridge/Lasso, Metrics (~35 min) | `demos/demo1_overfitting_polynomials.py` |
| `teach module 3` | Logistic Regression, Decision Trees & Classical Models (~35 min) | Credit Scoring & Sensor Maintenance models |
| *Break (10 min)* | Pause after Module 3 | — |
| `teach module 4` | Metrics That Matter: Accuracy Trap, Confusion Matrix, PR/ROC (~35 min) | `demos/demo2_accuracy_trap_fraud.py` |
| `teach module 5` | Cross-Validation & First Baseline (~25 min) | `demos/demo3_baseline_to_tuned.py` |
| `teach module 6` | Act 3 — Retell, Oral Exit Check & Evening Prompts (~15 min) | Exit Check Q&A |

## Controls During Class

| You say | What happens |
|---|---|
| `next` / `back` | move to the next or previous beat |
| `repeat` | re-run the current demo with default or new CLI flags |
| `skip` | skip the beat and log it to `.class/progress.md` |
| `answer` / `answer 2` | reveal the answer to the current question(s) |
| `more` | ask another check question or give a second kitchen analogy |
| `status` | show completed beats and elapsed timing |
| `take over` | you type/run the demo live; agent waits |
| `jump 4.2` | jump directly to Beat 4.2 |
| `end` | wrap up, run Exit Check, write `.class/progress.md` |

## Candidates After Class

Point candidates to [Student Guide](docs/student-guide.md) and [Candidate Prompts](course/candidate-prompts.md):
- Before/after class setup: **"set up my environment"** (`setup-candidate`)
- Evening practice: **"quiz me"** or **"help with exercise 2"** (`practice-classical-ml`)
