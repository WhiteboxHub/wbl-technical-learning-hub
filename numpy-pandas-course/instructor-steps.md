# Instructor steps: how to start and take the class

Course: **Week 2 AM Tuesday — NumPy + Pandas (Working With Data)**, taught with an AI co-pilot and a shared **Workshop Retail & Operations** dataset.
Project folder: `numpy-pandas-course/`. More detail: `docs/instructor-guide.md` and `docs/class-day-quickstart.md`.

## Before class

1. **Open the right folder.** Open `numpy-pandas-course/` in your AI coding co-pilot (Claude Code / Antigravity / Cursor) and start a **new session** so `.claude/skills/` loads.
2. **Verify local Python.** Run `python scripts/setup.py` (or `python scripts/setup.py --venv` if packages are not installed yet). Wait for **READY**.
3. **Open your slides.** Open the `Data Analysis` presentation (`Course Material > Presentations`) on your presenting screen.

## Starting the class

1. Say **"set up the class"**. It checks Python, NumPy, Pandas, generates `data/raw/*.csv`, runs `scripts/smoke.py`, and reports **READY**.
2. Say **"teach module 1"** (modules `1`–`4`, running sequentially across the ~3-hour block).
3. The agent asks whether your screen is shared. If yes, answers stay hidden until you say `answer`.

## Start & fault commands by module

| Module | Topic (~3 hrs total) | Start / Reset command |
|---|---|---|
| 1 | NumPy: The Power Tool (Intro + Shapes + Broadcasting + Timing Race) | `python scripts/setup.py` |
| 2 | Pandas: The Workbench + Cleaning Dirty CSVs | `python scripts/setup.py` |
| 3 | Joins (Row Explosion), Group-By, Pivot & Missing-Value Policy | `python scripts/setup.py` |
| 4 | Fault Clinic, Real Scenarios, Conclusion & Exit Check | `python scripts/fix_data.py`, then `python scripts/break_data.py <fault>` |

After Module 4 (or any fault demo), run `python scripts/fix_data.py` to restore clean `data/raw/*.csv`.

## During class

The co-pilot works one beat at a time: it cues the slide/supplement, gives key talking points through the **Workshop story anchor** (*NumPy = power tool, Pandas = workbench with labelled drawers*), runs the demo, and asks 1–3 questions.

| You say | What happens |
|---|---|
| `next` / `back` | move between beats |
| `repeat` | re-run the demo |
| `skip` | skip it and log it |
| `answer` | reveal the answer to the question just asked |
| `more` | another question or example |
| `status` | progress and time |
| `take over` | you run the demo yourself; the agent waits |
| `jump 2.3` | go to a beat |
| `end` | wrap up with exercise and done-check |

- **Modules 1 to 3:** run each demo first, then trigger its live variation (`--size 2000000`, `--bad-shape`, `--show-bug`, `--strict`, `--policy drop-all`).
- **Module 4:** inject one fault at a time (`python scripts/break_data.py <fault>`): `duplicate-keys`, `string-prices`, `nan-spike`. Show the terminal evidence, let the room diagnose, then run `python scripts/fix_data.py`.

## At the end of the session

1. Say `end` on Module 4. The agent recaps the Workshop story in 1 minute, runs the **3 Exit Check questions**, hands over the evening 4-agent prompts, and writes `.class/progress.md`.
2. Run `python scripts/fix_data.py` and `python scripts/smoke.py` to leave the repo clean.

## If something goes wrong

| Problem | Do this |
|---|---|
| `numpy` or `pandas` missing (exit 12) | `python scripts/setup.py --venv` |
| Demo output looks wrong | Run `python scripts/fix_data.py` (clears injected faults and restores `data/raw/`) |
| Skill not found | You are in an old session; open `numpy-pandas-course/` in a new session |
| Windows PowerShell blocks `.venv` activate | Run `.venv\Scripts\python.exe scripts/smoke.py` directly, or use Git Bash |

## Candidates

Send them `docs/student-guide.md`. Before class they say **"set up my environment"**; afterwards they follow the PDF's 4-agent evening loop (or say **"quiz me"** / **"help with the exercise"**).
