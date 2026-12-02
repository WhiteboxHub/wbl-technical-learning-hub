---
name: setup-statistics-class
description: Prepare the instructor workstation for teaching the Statistics & Probability for ML live session. Verifies Python 3.10+, required course files, SVG plot generation, Bayes fractional priors, instructor solutions, and initializes .class/progress.md cleanly without altering student practice state.
---

# Setup Statistics Class (Instructor)

Run this workflow when the instructor says **"set up the class"**, **"prepare to teach statistics"**, or `/setup-statistics-class`.

## Steps

1. **Run role-isolated instructor setup:**
   ```bash
   bash scripts/setup.sh --instructor
   ```
   - This checks Python 3.10+, verifies all modules, demos, slides, and `course/solutions/`, initializes `.class/progress.md` only (leaving `.practice/` untouched), runs `bash scripts/smoke.sh --instructor`, and runs the automated test suite (`unittest`).
   - To check one topic specifically (`1` through `5`):
     ```bash
     bash scripts/setup.sh --instructor --topic 3
     ```
   - To reset class progress before a new cohort (always requires an explicit target and safe confirmation):
     ```bash
     bash scripts/setup.sh --reset --instructor
     ```

2. **Check demo SVG outputs:**
   Confirm `demos/output/distributions_comparison.svg`, `demos/output/same_mean_different_spread.svg`, and `demos/output/sampling_bias_comparison.svg` were generated cleanly.

3. **Remind the instructor about Screen-Share Safety:**
   - Keep **shared**: terminal, `demos/output/*.svg`, and `course/slides/statistics-probability-slides.md`.
   - Keep **private**: `course/modules/`, `course/solutions/`, and `.class/progress.md`.

4. **Confirm readiness:**
   Report the check results concisely and let the instructor know they can start with **"teach session"** or **"teach topic 1"** (or jump directly via **`teach topic 3`**).
