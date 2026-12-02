# Instructor Guide — Statistics & Probability for ML (AI Engineering)

> **Story Anchor:** *"The weather forecaster who is never certain, only honest about the odds."*  
> **Session Length:** ~3 hours (`0:00 – 3:00`, including a 10-minute mid-session break).  
> **Three-Act Arc:** **1. Promise** (`00`) -> **2. Telling** (`01`–`05`, demo-first & concept-second) -> **3. Retelling** (`06`).

---

## 1. Pre-Class Setup (Instructor Only)

Run inside `statistics-probability-course/`:

```bash
bash scripts/setup.sh --instructor
```

What this verifies:
- Python 3.10+ (stdlib only—zero external packages needed).
- All modules (`course/modules/00`–`06`), slide deck (`course/slides/statistics-probability-slides.md`), 5 demos, 3 SVG outputs (`demos/output/*.svg`), and instructor reference solutions (`course/solutions/solution_01..03.py`).
- Runs `python3 -m unittest discover -s exercises/tests -v`.
- Initializes **only** `.class/progress.md` without modifying student practice state (`.practice/`).

To verify a single topic before class (`1`–`5`):
```bash
bash scripts/setup.sh --instructor --topic 3
```

To reset `.class/progress.md` before a fresh cohort (requires an explicit target and confirmation):
```bash
bash scripts/setup.sh --reset --instructor
```

---

## 2. Screen-Share Safety & Workflow Separation

- **Safe to share with students:** Terminal window running `demos/demo_0X_*.py`, generated SVG plots in `demos/output/`, and `course/slides/statistics-probability-slides.md` (plus `Essential Math for ML` / `ML_Fundamentals.pdf` pages).
- **Keep private (Instructor Only):** `course/modules/*.md` (`Expected answers` blocks), `course/solutions/*.py` (completed starter-lab solutions), and `.class/progress.md`.
- Always confirm **"Is your screen shared?"** before typing `answer` in live co-pilot mode (`/teach-statistics-class`).

---

## 3. Running Live Beats, Activities, & Progress Tracking

1. **Resume / Restart:** If `.class/progress.md` already has completed beats, `/teach-statistics-class` offers to resume from `Current Position`, restart with `--reset --instructor`, or jump directly (`jump 3.2`).
2. **Demo First, Concept Second:** Run the beat's `demos/demo_0X_*.py` (`run: agent` or `run: instructor`) *before* formal definitions.
3. **Interactive Hand-Calculations & Activities:**
   - **Topic 1 (`~30m`):** Plot reading & feature skew/tail quick classification.
   - **Topic 2 (`~30m`):** Equal-mean/different-variance dot sketch + `$650k` outlier shock.
   - **Topic 3 (`~35m`):** Class computes the `10,000`-case medical screening sheet by hand *first*, then verifies with `demo_03 --scenario medical` (`19.00%`), `fraud` (`8.27%`), and optional fractional `--prior 0.00125` (which scales population to `100,000` so natural counts stay exact whole cases and match `posterior`).
   - **Topic 4 (`~30m`):** Diagnose the "Three Ways a Sample Lies" cards (Selection/Coverage, Survivorship, Self-Selection) and examine `demo_04` Front Row vs Whole Classroom + Churn failure.
   - **Topic 5 (`~15m`):** Judge 3-week A/B deltas (`noise` vs `signal` vs `"we do not know yet"`) before running `demo_05`.
4. **Module Closing (`Exercise`, `Done-check`, `Clean-up`):** At the end of each module, record `Done-check` as `yes`, `partial`, or `no` in `.class/progress.md` alongside beat timing and topics to revisit.

---

## 4. Handling Unexpected Demo Outputs

- **No GUI / `matplotlib` missing in Demo 1:** Run `python3 demos/demo_01_distribution_plotter.py --brief` and open `demos/output/distributions_comparison.svg` in any browser or Markdown preview.
- **Surprising random swing in Demo 5 (`n=20`):** Use it! That fluctuation *is* the live proof that random noise mimics a winner when traffic is tiny.
- **Custom Bayes `--prior` seems to scale population above `10,000`:** That is intentional in `demo_03`: `choose_natural_population` scales by powers of `10` (e.g., `100,000` for `0.00125`) and uses exact products so natural counts (`True Positives / Total Alerts`) always equal `posterior`.

---

## 5. Slide & `Essential Math for ML` Mapping Convention

Every teaching beat in `course/modules/00`–`06` cites:
- Local slide number in [course/slides/statistics-probability-slides.md](../course/slides/statistics-probability-slides.md), AND
- Exact source pages in `Essential Math for ML` (`ML_Fundamentals.pdf`), plus explicit **`NEW slide`** markers wherever a topic (e.g., Weather Forecaster Story Anchor, Equal-Mean/Different-Spread Sensor Trap, Fraud `10,000`-Case Table, Churn Regional Bias, Checkout A/B Signal vs. Noise) extends beyond the original deck.
