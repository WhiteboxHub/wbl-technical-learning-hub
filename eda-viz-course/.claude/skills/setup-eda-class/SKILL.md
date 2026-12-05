---
name: setup-eda-class
description: Pre-flight check for instructors before teaching EDA + Data Visualization (Week 2 AM Wednesday).
---

# Setup EDA Class (Instructor Pre-Flight)

1. Run `bash scripts/setup.sh` inside `eda-viz-course/` and confirm all 10 PNG charts and 4 `unittest` checks pass.
2. Confirm `web/index.html` can be served locally via `python3 -m http.server 8080`.
3. Present the instructor with:
   - The 5-block session timeline from `docs/instructor-guide.md`.
   - The **5A Opening Hook** from `agents/prompts-bank/instructor-prompts.md` (Anscombe's Quartet + the 3 hidden flaws in `retail_orders.csv`).
