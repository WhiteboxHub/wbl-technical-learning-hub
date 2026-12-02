# Module 1 — NumPy: The Power Tool (Arrays, Shapes, Broadcasting & Vectorisation)

Teach-skill content file. Format is described in `.claude/skills/teach-data-class/SKILL.md`.
Deck: `Data Analysis` presentation (`Course Material > Presentations`). **Supplement:** beats marked `Supplement:` cover material beyond the deck.
Story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**
Environment: Local Python with `numpy` and `pandas` (`python scripts/setup.py` must report `READY`).
Time: about 45 minutes with demos and questions.

## Objectives
By the end of Module 1, candidates can explain why NumPy arrays beat Python loops, read `.shape` / `.ndim` / `.dtype`, predict when broadcasting works or fails, and time a vectorised calculation locally.

---

### Beat 1.1 — Act 1 Hook: Show the Finish Line First (Intro, 15 min)
- **Slides:** `Data Analysis` intro slides · Supplement: "The Workshop: Power Tool & Workbench"
- **Say:**
  - Today's story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**
  - Yesterday (Monday) we learned how data lies if you don't inspect its shape and spread. Today we build the hands to work with real messy data in code, without touching Excel.
  - Destination in one sentence: *By the end of this morning you will load a messy CSV, join two tables without doubling rows, summarise by group, and explain why vectorised NumPy runs orders of magnitude faster than a loop.*
  - Three questions we will answer today: (1) Why is vectorised code faster? (2) How do we clean and join messy tables without silent bugs? (3) When do we delete vs. impute missing values?
- **Demo (run: agent):** show the end result first (Module 4's finished regional summary) before teaching a single line of syntax.
  ```bash
  python demos/demo4_groupby_pivot.py
  ```
  **Point out:** clean regional revenue totals, a Region x Category pivot table, and documented missing-value decisions — generated in under 1 second from messy CSVs.
- **Ask:**
  - Q: In our workshop story, what is NumPy and what is Pandas? — A: NumPy is the power tool (fast batch math on uniform arrays); Pandas is the workbench with labelled drawers (columns and rows with names).
- **Done when:** candidates can state the workshop anchor and the three questions for the day.

### Beat 1.2 — NumPy Arrays vs Python Lists (`ndarray`, `shape`, `dtype`)
- **Slides:** `Data Analysis` (NumPy section) · Supplement: "Uniform Power Tool Batches vs Mixed Lists"
- **Say:**
  - A Python `list` can hold anything — strings, ints, dicts — so Python has to check each item's type one by one.
  - A NumPy `ndarray` packs **one single `dtype`** into a continuous block of memory — that is why the power tool cuts through 200,000 numbers in one pass.
  - Three attributes you inspect every time: `.shape` (rows, cols), `.ndim` (number of axes), `.dtype` (data type, e.g. `float64`, `int64`).
  - Reshaping (`.reshape(rows, cols)`) rearranges the view without copying data.
- **Demo (run: agent):** inspect shape, ndim, dtype, and reshape in one quick command.
  ```bash
  python -c "import numpy as np; a = np.arange(12); m = a.reshape(3, 4); print('1D:', a.shape, a.dtype); print('2D:\n', m); print('shape:', m.shape, 'ndim:', m.ndim)"
  ```
  **Point out:** `a.reshape(3, 4)` has 3 rows, 4 columns, `ndim == 2`, and every element shares one `dtype`.
- **Ask:**
  - Q: Why can a NumPy `ndarray` compute faster than a Python `list`? — A: It stores one uniform `dtype` in contiguous memory instead of checking object types per element.
  - Q: An array has `.shape == (4, 3)`. How many rows, columns, and dimensions (`ndim`) does it have? — A: 4 rows, 3 columns, 2 dimensions.
- **Done when:** candidates can read `.shape`, `.ndim`, and `.dtype` from terminal output.

### Beat 1.3 — Demo-First: Loop vs Vectorised Timing Race
- **Slides:** Supplement: "Vectorisation — One Power-Tool Pass vs 200,000 Hammer Hits"
- **Say:**
  - Don't take my word that loops are slow — watch the clock.
  - Demo-first: run the race with `N = 200,000`, then scale `N` up to `2,000,000` live to feel the difference.
- **Demo (run: agent):**
  ```bash
  python demos/demo1_timing_race.py --size 200000
  python demos/demo1_timing_race.py --size 2000000
  ```
  **Point out:** identical math (`max_diff ~ 0`), yet NumPy finishes in milliseconds while the Python loop takes 10x–50x longer because the loop runs in interpreted Python per item while NumPy runs compiled C loops over contiguous memory.
- **Ask:**
  - Q: Why does `prices_np * 1.08 + 2.50` beat `[p * 1.08 + 2.50 for p in prices_list]`? — A: Vectorised operations run in compiled C over contiguous typed arrays without per-element Python loop overhead.
- **Done when:** every candidate has run `demo1_timing_race.py` on their own machine and seen the speedup.

### Beat 1.4 — Broadcasting (Stretching Without Copying)
- **Slides:** Supplement: "Broadcasting — Matching Shapes Along Missing Dimensions"
- **Say:**
  - What if you have a `(2, 3)` table of prices (2 stores × 3 categories) and a `(3,)` array of regional multipliers?
  - **Broadcasting** lets NumPy apply operations across arrays of different shapes by **stretching the smaller array along missing or size-1 dimensions** — without copying data in memory.
  - The rule from right to left: trailing dimensions must be **equal**, or **one of them is 1**.
  - Let's deliberately break the shape (`(2, 3)` vs `(2,)`) so we see the exact `ValueError` instead of fearing it.
- **Demo (run: agent):**
  ```bash
  python demos/demo1_timing_race.py --bad-shape
  ```
  **Point out:** `(2, 3)` vs `(2,)` fails because the trailing dimension `3 != 2` and neither is `1`. Changing `(2,)` to `(2, 1)` (one multiplier per store) or `(3,)` (one per category) succeeds.
- **Ask:**
  - Q: What does broadcasting do? — A: It lets NumPy apply operations across arrays of different shapes by stretching the smaller one along missing or size-1 dimensions.
  - Q: Can a `(4, 3)` array broadcast with a `(3,)` array? What about `(4,)`? — A: `(3,)` works (aligns on trailing axis `3`); `(4,)` fails unless reshaped to `(4, 1)`.
- **Done when:** candidates can predict whether two shapes broadcast and explain why `(2, 3)` + `(2,)` fails.

---

## Exercise (candidates, ~10 min)
1. Run `python demos/demo1_timing_race.py --size 500000` on your machine and note the speedup.
2. In Python one-liner or a short script, create a `(4, 3)` array of base scores and broadcast a `(3,)` bonus vector across all 4 rows.
Stretch: broadcast a `(4, 1)` column weight vector against the same `(4, 3)` array.

## Done-check (instructor asks the room; agent records the result)
1. Explain the workshop story anchor in one sentence.
2. State what `.shape`, `.ndim`, and `.dtype` tell you.
3. Explain why vectorised NumPy beats a Python `for` loop.
4. State what broadcasting does and why `(2, 3)` + `(2,)` raises `ValueError`.

## Clean-up
No dirty files created in Module 1. Proceed to `02-pandas-workbench.md`.
