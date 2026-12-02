# Module 02 — Topic 2: Mean, Variance, and Spread

**Timing:** `0:45 – 1:15` (30 minutes: Beat 2.1 `15m`, Beat 2.2 `15m`) + **10-minute Break (`1:15 – 1:25`)**  
**Slides:** Slides 9–12 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **pp. 21–23, pp. 54–66, p. 185** (+ `NEW slide` tags on Slides 9, 11, 12)  
**Primary Demo:** [demo_02_mean_variance_spread.py](../../demos/demo_02_mean_variance_spread.py)

> **Story Transition (Topic 1 -> Topic 2):** Two weather models both promise an **average temperature of 20°C**. Model A hovers calmly between `18°C` and `22°C`; Model B swings from `2°C` freezing to `38°C` heatwaves! Identical average, totally different **spread**.

---

## Beat 2.1 — Center vs. Spread: Variance and Standard Deviation Intuition

### 1. Beat Number and Title
Beat 2.1 — Center vs. Spread: Variance and Standard Deviation Intuition (`~15 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slide 9** (`ML_Fundamentals.pdf` **pp. 54–65** Mean, Median, Range, Variance, Standard Deviation, Deviation; **p. 66** *"Why We Care"* spread example + `NEW slide`: Equal Mean `20`, `129x` Different Variance SVG).

### 2. Learning Objective
Explain **mean**, **variance**, and **standard deviation** simply, and show how two equal-mean datasets behave completely differently (**Outcome 4**).

### 3. Instructor Opening Statement
> "The mean tells you where the center of mass sits. Variance and standard deviation tell you how violently values scatter around that center."

### 4. Technical Definition
- **Mean ($\mu$):** Sum of values divided by count.
- **Variance ($\sigma^2$):** Average of squared deviations $(x_i - \mu)^2$.
- **Standard Deviation ($\sigma$):** Square root of variance, returning spread to the original unit.

### 5. Simple Explanation
Why square `(value - mean)`? Because `(18 - 20) = -2` and `(22 - 20) = +2` add to zero! Squaring makes every deviation positive (`4 + 4`), and taking the square root brings units back from `minutes²` to plain `minutes`.

### 6. Real-World Example
- **Problem:** Medicine spoilage occurs outside `15°C–25°C` during transit; both Model A and Model B average `20.00°C`.
- **Concept:** Mean + Variance / Standard Deviation.
- **How it helps:** `StdDev=1.20` (Model A) stays safe every trip vs. `StdDev=13.62` (Model B) spoils cargo repeatedly.
- **What happens if misunderstood:** Choosing suppliers by average performance hides SLA disasters.

### 7. AI/ML Engineering Relevance
Tells engineers whether cross-validation scores (`84% ± 1%` vs `84% ± 14%`) or prediction latencies are reliable across deployments.

### 8. Instructor Talking Points
Run `demo_02_mean_variance_spread.py` first, then inspect `demos/output/same_mean_different_spread.svg`. Point out Model A and Model B tie on **both** `Mean=20.00` AND `Median=20.00`!

### 9. Practical Demonstration (`run: agent`)
```bash
python3 demos/demo_02_mean_variance_spread.py
```

### 10. Expected Output
```text
=== Topic 2 Demo: Same Mean, Different Variance & Spread ===
Scenario: Two delivery / forecast-error models both promise an 'average' of 20 minutes.

  Model A (Steady)  0 |..................**#**..................| 40   values=[18, 19, 20, 20, 20, 21, 22]
  Model B (Erratic) 0 |..*..*....*.........#.........*....*..*..| 40   values=[2, 5, 10, 20, 30, 35, 38]

Metric Comparison:
  Model A -> Mean=20.00 | Median=20.00 | Range=4.0 | Variance=1.43 | StdDev=1.20
  Model B -> Mean=20.00 | Median=20.00 | Range=36.0 | Variance=185.43 | StdDev=13.62

=== When the Average Lies (Outlier Trap, $k) ===
  5 engineers : Mean=$54.0k | Median=$54.0k
  +1 executive: Mean=$153.3k | Median=$55.0k
  Takeaway: One extreme outlier tripled the mean, while the median barely moved!

[Saved visual SVG plot] .../demos/output/same_mean_different_spread.svg
```

### 11. Common Misconceptions
- *"If Mean and Median are equal, the two datasets behave the same."* -> Both equal `20.00` here yet Variance explodes `129x` higher (`185.43` vs `1.43`).

### 12. Questions to Ask Students
1. Your SLA promises delivery under 25 minutes. How often do Model A and Model B fail that SLA?
2. Why square distances instead of just summing `(x - mean)`?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Model A fails `0/7` times; Model B fails `3/7` times (`30, 35, 38` minutes—over 42% failure rate!).
2. Positive and negative differences cancel cleanly to `0`.

### 14. Short Recap & Done Criterion
Center without spread leaves you half-blind. Next: how one outlier tricks the mean by itself.  
**Done when:** Students explain why Model A and Model B share `Mean=20.00` AND `Median=20.00` while Model B fails SLAs `3/7` times (`StdDev=13.62` vs `1.20`).

---

## Beat 2.2 — When the Average Lies: The Outlier Trap

### 1. Beat Number and Title
Beat 2.2 — When the Average Lies: The Outlier Trap (`~15 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slides 10–11** (`ML_Fundamentals.pdf` **pp. 58–59, p. 185** Mean vs. Median Outlier Sensitivity + `NEW slide`: `$650k` Executive Trap & Spread Sketch Activity).

### 2. Learning Objective
Explain how a single extreme outlier distorts the arithmetic mean while the median stays steady, and choose the right summary for a given question.

### 3. Instructor Opening Statement
> "Watch how adding **one** `$650k` executive to a room of 5 engineers makes the 'average' triple overnight while every engineer still earns the exact same paycheck."

### 4. Technical Definition
The arithmetic **mean** is non-robust to extreme **outliers** (values distant from the main cluster), whereas the **median** resists outlier leverage because it depends only on rank ordering.

### 5. Simple Explanation
Five engineers earn `$50k–$58k` (`Mean=$54.0k`, `Median=$54.0k`). One executive (`$650k`) enters: `Mean` shoots to `$153.3k`, while `Median` edges only to `$55.0k`.

### 6. Real-World Example
If 29 days have `0 mm` rain and Day 30 gets a `300 mm` cloudburst, saying `"10 mm/day average"` describes neither desert days nor flood day.

### 7. AI/ML Engineering Relevance
Reporting average inference latency hides user-facing `P99` freezes; corrupted sensor spikes (`999999`) distort standard-scaler means and shrink normal values together.

### 8. Instructor Talking Points
Highlight the salary block from Demo 2 and ask when Mean *still* wins (total payroll budget) vs. when Median wins (what a typical employee earns).

### 9. Practical Demonstration & 3-Minute Hand Activity (`run: instructor`)
Highlight the salary block printed by `python3 demos/demo_02_mean_variance_spread.py`, then give students **3 minutes** on paper: invent a 5-number dataset with `Mean = 10` and tiny spread, and another 5-number dataset with `Mean = 10` where at least two numbers sit far away (`>= 20` or `<= 0`). Have two volunteers read theirs aloud!

### 10. Expected Output
```text
=== When the Average Lies (Outlier Trap, $k) ===
  5 engineers : Mean=$54.0k | Median=$54.0k
  +1 executive: Mean=$153.3k | Median=$55.0k
  Takeaway: One extreme outlier tripled the mean, while the median barely moved!
```

### 11. Common Misconceptions
- *"Throw away the mean everywhere!"* -> Total payroll or server cost still depends on the mean (`sum = count × mean`); use median for typical cases and mean + spread for totals/risk.

### 12. Questions to Ask Students
1. To budget total team payroll for those 6 people, do you multiply 6 by the `Mean ($153.3k)` or `Median ($55.0k)`? To tell a new engineer what peers typically earn, which one?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Total payroll needs `Mean` (`6 × $153.3k = $920k`); typical peer salary needs `Median ($55.0k)` plus spread.

### 14. Short Recap & Done Criterion
Always pair centers with spread, and watch Mean vs. Median for outlier distortion.  
**Done when:** Students compute/compare `Mean` vs `Median` before vs after an outlier and explain when `Mean` still matters (total budget `count × mean`).

> **Mid-Session Break (`1:15 – 1:25`, 10 minutes):** Keep **Slide 12** displayed while students stretch. Next up: Bayes!

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
After class, students complete Part 1 (`compare_spread`) in `# TODO` starter lab [exercise_02_spread_and_bayes.py](../../exercises/exercise_02_spread_and_bayes.py). *(Instructor reference: `course/solutions/solution_02_spread_and_bayes.py` — do not display while screen-sharing.)*

### Done-check
Log `yes` / `partial` / `no` in `.class/progress.md` for Beats `2.1` and `2.2` (Outcome 4: explaining why equal-mean datasets behave differently).

### Clean-up
Confirm `demos/output/same_mean_different_spread.svg` is saved and transition into the 10-minute break (`Slide 12`).

