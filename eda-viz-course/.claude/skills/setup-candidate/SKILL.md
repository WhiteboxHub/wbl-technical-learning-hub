---
name: setup-candidate
description: Set up the student's local EDA + Data Visualization environment, generate all reports and charts, and initialize candidate-state.md.
---

# Setup Candidate Environment (`eda-viz-course`)

1. Run `bash scripts/setup.sh` inside `eda-viz-course/`.
2. Verify that `reports/eda_summary.json`, `reports/group_summary.json`, `reports/anscombe_stats.json`, and all 10 PNGs in `reports/charts/` were created, and that `unittest` passed.
3. Ask the student for their name and Python comfort level (1–5) and help them fill out a local copy of `agents/candidate-state-template.md`.
4. Show them how to open the Chart Gallery: `python3 -m http.server 8080` -> `http://localhost:8080/web/index.html`.
