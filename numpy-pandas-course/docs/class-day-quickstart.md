# Class-day quick start (instructor, 5 minutes)

**What is ready:** All 4 modules (`~3 hours`), 4 deterministic messy CSVs, 4 live demos with `--variation` flags, 3 fault-injection scenarios, and `unittest`/`pytest` verification.

## 1. Open the repo in a NEW AI co-pilot session
Open the `numpy-pandas-course/` folder, then start a **new session** so `.claude/skills/` loads.

## 2. Verify Python & datasets
Say:
> **set up the class**

Or run directly in terminal:
```bash
python scripts/setup.py
```
Wait for **READY** and `ALL CHECKS PASSED`. (If `numpy`/`pandas` are missing, run `python scripts/setup.py --venv`.)

## 3. Open your slides
Open `Data Analysis` (`Course Material > Presentations`) on your presenting screen. Beats tagged `Supplement:` teach from the talking points and live demos.

## 4. Say
> **teach module 1**

(then `teach module 2`, `3`, `4`). Answer **"Yes"** if your screen is shared so answers stay hidden until you say `answer`.

| You say | What happens |
|---|---|
| `next` / `back` | move beats |
| `repeat` | re-run the demo |
| `skip` | skip, logged |
| `answer` | reveal the answer to the question just asked |
| `more` | another question or example |
| `status` | progress and time |
| `take over` | you run the demo, agent waits |
| `jump 2.3` | jump to a beat |
| `end` | wrap up with exercise and done-check |

## Demo & fault quick reference
| Module | Commands |
|---|---|
| 1 | `python demos/demo1_timing_race.py` (variations: `--size 2000000`, `--bad-shape`) |
| 2 | `python demos/demo2_dirty_csv_cleaning.py` (variations: `--raw-only`, `--show-bug`) |
| 3 | `python demos/demo3_broken_join.py` (`--strict`), `python demos/demo4_groupby_pivot.py` (`--policy drop-all`) |
| 4 | `python scripts/break_data.py <duplicate-keys\|string-prices\|nan-spike>` → diagnose → `python scripts/fix_data.py` |

## 5. Candidates
Send them [`student-guide.md`](student-guide.md). Before class they say **"set up my environment"**; after class they run the evening 4-agent loop (`Tutor`, `Practice`, `Coding`, `Quiz` + `Daily Report`).
