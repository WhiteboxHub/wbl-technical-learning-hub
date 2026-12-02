# Class-Day Quickstart (5-Minute Instructor Setup)

## 1. Verify Environment
```bash
cd statistics-probability-course
bash scripts/setup.sh --instructor
```

## 2. Smoke Check Live Demos
```bash
python3 demos/demo_01_distribution_plotter.py --brief
python3 demos/demo_02_mean_variance_spread.py
python3 demos/demo_03_bayes_calculator.py --scenario medical
python3 demos/demo_04_sampling_bias.py
python3 demos/demo_05_signal_vs_noise.py
```

## 3. Window Separation
- **Shared:** Terminal, `demos/output/*.svg`, [course/slides/statistics-probability-slides.md](../course/slides/statistics-probability-slides.md).
- **Private (Instructor Only):** [course/modules/00-session-intro.md](../course/modules/00-session-intro.md) through `06-session-conclusion.md`, [course/solutions/](../course/solutions/README.md), and `.class/progress.md`.

