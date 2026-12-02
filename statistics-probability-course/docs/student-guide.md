# Student Guide — Statistics & Probability for ML

Welcome! Use this guide to prepare your laptop, explore the Python demonstrations, practice concepts with your AI coach (`practice-statistics`), and complete the hands-on exercises.

> **Story Anchor:** *"The weather forecaster who is never certain, only honest about the odds."*

---

## 1. What You Will Learn Today

1. Read a distribution plot (Normal, Right-Skewed, Heavy-Tailed) and explain what it implies for an ML model.
2. Explain Bayes' Theorem using a worked `10,000`-case example—no formula memorization.
3. Name three ways a sample can lie and how each is caught.
4. Explain why two datasets with the exact same mean behave totally differently.
5. Distinguish a meaningful pattern (signal) from random variation (noise).

---

## 2. Quick Setup (2 Minutes)

Run inside `statistics-probability-course/`:

```bash
python3 --version          # Python 3.10+ required
bash scripts/setup.sh --student   # Verifies setup and creates .practice/progress.md only
```

Run the interactive demos yourself:

```bash
python3 demos/demo_01_distribution_plotter.py
python3 demos/demo_02_mean_variance_spread.py
python3 demos/demo_03_bayes_calculator.py --scenario medical
python3 demos/demo_04_sampling_bias.py
python3 demos/demo_05_signal_vs_noise.py
```

Open the generated visual charts in `demos/output/*.svg` in any browser or IDE preview.

---

## 3. Study Workflow

1. Read plain-English notes in [students/learning-guide.md](../students/learning-guide.md).
2. Keep [students/scenarios-and-cheat-sheet.md](../students/scenarios-and-cheat-sheet.md) open while solving problems.
3. Implement the `# TODO` labs in [exercises/README.md](../exercises/README.md) (`exercise_01_distributions.py`, `exercise_02_spread_and_bayes.py`, `exercise_03_sampling_and_signal.py`) and run each file directly to pass `run_self_check()`.
4. Test yourself using [students/self-check-quiz.md](../students/self-check-quiz.md) and [students/practice-bank.md](../students/practice-bank.md) (or ask `/practice-statistics` for a 5-question mixed recap or 4-step hints).
5. Check off outcomes, lab status, and quiz scores in `.practice/progress.md`.

