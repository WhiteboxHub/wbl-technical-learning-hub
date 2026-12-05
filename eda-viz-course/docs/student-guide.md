# Student Guide — EDA + Data Visualization

Welcome! Today you are stepping into the shoes of a **data detective**. Before you build a machine learning model or pitch a business theory, you must walk the crime scene and actually *look* at the evidence.

## How to Study This Course

1. **Run the pipeline first** so you can see the numbers and charts on your own screen:
   ```bash
   cd eda-viz-course
   bash scripts/setup.sh
   ```
2. **Open the Gallery** in your browser:
   ```bash
   python3 -m http.server 8080
   # Visit http://localhost:8080/web/index.html
   ```
3. **Read Modules 01 through 06 in order.** Each module takes 20–30 minutes and ends with:
   - **Try This Now:** A small command or code tweak to run locally.
   - **Done-Check:** A concrete question you should be able to answer in plain English before moving on.
4. **Use the WBL AI Agents** (`agents/`):
   - **Tutor Agent** to understand concepts using everyday analogies before code.
   - **Practice Agent** for guided drills on NumPy, Pandas, and chart selection.
   - **Coding Agent** when you are writing or debugging your own scripts.
   - **Quiz & Assessment Agent** at the end to test yourself and update your `candidate-state.md`.

## Golden Rules of EDA

- **Never trust averages blindly.** A single `$95,000` typo or a skewed distribution can pull the mean far away from the typical order. Always check `median` alongside `mean`, and plot a histogram or boxplot.
- **Flag outliers before deleting them.** An extreme value might be a data-entry bug (`delivery_days = 29`) OR your most important VIP customer.
- **Correlation is not causation.** Two variables moving together in a heatmap is a *clue*, not a verdict.
- **Plot first, theorise second.** Anscombe's Quartet proves four datasets can have identical `mean`, `std`, and `r = 0.816` while telling completely different visual stories.
