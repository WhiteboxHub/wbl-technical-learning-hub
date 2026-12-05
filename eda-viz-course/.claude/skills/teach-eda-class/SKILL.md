---
name: teach-eda-class
description: Live co-pilot for instructors teaching Week 2 AM Wednesday EDA + Data Visualization.
---

# Teach EDA Class (Live Co-Pilot)

Use `docs/instructor-guide.md` and `agents/prompts-bank/instructor-prompts.md` (5B–5D) to assist the instructor during live class:

- **Concept mode:** Deliver 45-second plain-English analogies (Mean vs. Median, IQR vs. Std, Anscombe's Quartet) tied to `reports/charts/`.
- **Demo mode:** Point to exact runnable commands (`src/eda_inspector.py`, `src/clean_and_group.py`, `src/visualize_matplotlib.py`, `src/visualize_seaborn.py`, `src/anscombe_demo.py`).
- **Debug mode:** Help students diagnose missing-value, duplicate, date-parsing, or outlier-distortion bugs without giving away the answer immediately.
- **Wrap-up mode (5D):** Generate the 3-bullet recap, homework drill, and `DAILY REPORT` template.
