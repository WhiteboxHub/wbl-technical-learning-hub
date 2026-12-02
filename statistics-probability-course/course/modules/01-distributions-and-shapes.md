# Module 01 — Topic 1: Distributions and Their Shapes

**Timing:** `0:15 – 0:45` (30 minutes: Beat 1.1 `10m`, Beat 1.2 `10m`, Beat 1.3 `10m`)  
**Slides:** Slides 5–8 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **p. 108, pp. 184–189** (+ `NEW slide` tags on Slides 5, 7, 8)  
**Primary Demo:** [demo_01_distribution_plotter.py](../../demos/demo_01_distribution_plotter.py)

> **Story Transition (Promise -> Topic 1):** Remember our weather forecaster? City A gets gentle drizzle most days; City B has 350 dry days and 15 severe floods. Both average `"2 mm rain/day,"` yet their **shapes** are totally different. Let's look at three data shapes live.

---

## Beat 1.1 — What Is a Distribution? (Shape Beats a Single Number)

### 1. Beat Number and Title
Beat 1.1 — What Is a Distribution? (Shape Beats a Single Number) (`~10 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slide 5** (`ML_Fundamentals.pdf` **p. 108** Binomial vs. Normal distribution shapes + `NEW slide`: Live Histogram SVG Comparison).

### 2. Learning Objective
Explain what a distribution shows—how often different values occur—and why plotting the whole shape beats reading a lone average.

### 3. Instructor Opening Statement
> "An average gives you one dot. A **distribution** shows the whole skyline—where values crowd together and where rare cliffs appear."

### 4. Technical Definition
A **distribution** describes every value (or bucket) a variable takes and its frequency or probability density across observations.

### 5. Simple Explanation
Sort 1,000 measurements into buckets along a ruler and stack bars upward for how many points fall in each bucket. That skyline is the distribution's shape.

### 6. Real-World Example
Tracking 1,000 coffee-shop wait times: most finish in `2–4 min`, some in `5–7 min`, a few jam at `18 min`. Seeing all bars reveals wait consistency immediately.

### 7. AI/ML Engineering Relevance
Every ML column has a shape. Standard linear scaling and Gaussian assumptions assume features resemble balanced bells—checking shape upfront prevents distorted features and surprises.

### 8. Instructor Talking Points
- Run `demo_01_distribution_plotter.py` **first** before defining terms.
- Open `demos/output/distributions_comparison.svg` on screen and point out X-axis buckets vs. Y-axis counts.

### 9. Practical Demonstration (`run: agent`)
```bash
python3 demos/demo_01_distribution_plotter.py
```

### 10. Expected Output
```text
--- Normal (API Latency, ms) ---
Mean=119.73 | Median=119.72 | Std=15.29 | P95=146.15 | P99=154.26 | Max=176.28
    72.7-  83.0 | #                                (7)
    83.0-  93.4 | ####                             (35)
    93.4- 103.8 | #############                    (108)
   103.8- 114.1 | #########################        (208)
   114.1- 124.5 | ################################ (269)
   124.5- 134.8 | ##########################       (217)
   134.8- 145.2 | ############                     (98)
   145.2- 155.6 | ######                           (52)
   155.6- 165.9 |                                  (3)
   165.9- 176.3 |                                  (3)
...
[Saved visual SVG plot] .../demos/output/distributions_comparison.svg
```

### 11. Common Misconceptions
- *"Binning alters data permanently."* -> It only groups numbers visually to reveal shape.

### 12. Questions to Ask Students
1. Looking at API Latency, where do ~70% of the 1,000 requests sit, and why do `Mean` (`119.73`) and `Median` (`119.72`) almost tie?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Between `103.8 ms` and `134.8 ms` (`208 + 269 + 217 = 694` requests). `Mean ≈ Median` because the bell is symmetric left and right.

### 14. Short Recap & Done Criterion
A distribution displays the whole landscape of frequencies. Next, meet the three classic shapes.  
**Done when:** Students locate the peak, tail, `Mean`, and `Median` on `demos/output/distributions_comparison.svg` for API Latency.

---

## Beat 1.2 — The Three Distribution Personalities: Normal, Skewed, Heavy-Tailed

### 1. Beat Number and Title
Beat 1.2 — The Three Distribution Personalities: Normal, Skewed, Heavy-Tailed (`~10 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slides 6–7** (`ML_Fundamentals.pdf` **p. 184** Gaussian vs. Skewed, **p. 185** Outliers, **p. 186** Box Plot/IQR + `NEW slide`: Heavy-Tailed Error Spikes).

### 2. Learning Objective
Distinguish **Normal**, **Right-Skewed**, and **Heavy-Tailed** shapes using peaks, tails, `Mean`, `Median`, `P99`, and `Max`.

### 3. Instructor Opening Statement
> "Meet the three distribution personalities in almost every AI dataset: **The Balanced Bell (Normal)**, **The Lopsided Crowd (Skewed)**, and **The Calm Surface With Earthquakes (Heavy-Tailed)**."

### 4. Technical Definition
- **Normal:** Symmetric unimodal curve where `Mean ≈ Median` and extremes decay rapidly.
- **Skewed:** Asymmetric distribution with a stretched tail; right-skewed datasets drag `Mean > Median`.
- **Heavy-tailed:** Slow-decaying tails where extreme events far exceed Normal expectations (`Std >> Mean`, `Max` orders of magnitude past `Median`).

### 5. Simple Explanation
- **Normal (API Latency):** Symmetric hill (`119.7` ms center, `Max=176.3`).
- **Right-Skewed (Order Value):** Most orders sit `$20–$60`, rare `$211` orders drag `Mean ($49.57)` past `Median ($42.24)`.
- **Heavy-Tailed (Error Spikes):** `806` out of `1,000` points look tiny (`7.5–14.8`), yet `16` extreme shocks shoot past `80` up to `828.81` (`Std=39.11 >> Mean=16.31`)!

### 6. Real-World Example
Spring drizzle is mildly distributed; hurricane losses are heavy-tailed—one catastrophic storm dwarfs dozens of ordinary years.

### 7. AI/ML Engineering Relevance
Gaussian scaling works cleanly on Normal columns; log transforms or medians protect skewed targets/features; heavy tails break standard SLA promises built on averages.

### 8. Instructor Talking Points
Compare `Max / Median` across all three panels in `demos/output/distributions_comparison.svg`: Normal `~1.5x`, Skewed `~5x`, Heavy-Tailed `~86x`!

### 9. Practical Demonstration
Inspect Panels 2 & 3 of `python3 demos/demo_01_distribution_plotter.py` output already printed on screen.

### 10. Expected Output
```text
--- Right-Skewed (Order Value, $) ---
Mean=49.57 | Median=42.24 | Std=31.24 | P95=107.36 | P99=154.52 | Max=211.63
...
  > 200.0       | *                                (1 extreme tail points)

--- Heavy-Tailed (Error Spike Size) ---
Mean=16.31 | Median=9.60 | Std=39.11 | P95=38.11 | P99=98.44 | Max=828.81
     7.5-  14.8 | ################################ (806)
...
  > 80.0       | ****************                 (16 extreme tail points)
```

### 11. Common Misconceptions
- *"Right-skewed means the tallest bar is on the right."* -> Wrong! Right-skewed means the **tail** stretches right.
- *"Delete tail spikes as noisy glitches."* -> Deleting real extreme events blinds your model to its highest-cost risks.

### 12. Questions to Ask Students
1. Why does `Std=39.11` exceed `Mean=16.31` in the third plot?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Because the 16 extreme points (`>80`, up to `828.81`) sit enormously far from the `16.31` mean, exploding squared distances.

### 14. Short Recap & Done Criterion
Normal (`Mean ≈ Median`), Skewed (`Mean > Median`), Heavy-Tailed (`Std >> Mean`, extreme `Max`). Next: reading a new plot for ML decisions.  
**Done when:** Every student can point to the **right tail** (not the peak!) on a right-skewed plot and contrast `Std` vs `Mean` on heavy-tailed spikes.

---

## Beat 1.3 — Reading Distribution Plots & What Shapes Imply for an ML Model

### 1. Beat Number and Title
Beat 1.3 — Reading Distribution Plots & What Shapes Imply for an ML Model (`~10 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slide 8** (`ML_Fundamentals.pdf` **p. 187** Z-Score Scaling & **p. 189** Log Transformation for right-skewed data + `NEW slide`: Plot-to-ML Decision Guide).

### 2. Learning Objective
Diagnose an unseen plot by inspecting symmetry, tail length, and `Mean` vs. `Median`, stating concrete ML implications (**Outcome 1**).

### 3. Instructor Opening Statement
> "When opening an unseen dataset, ask three questions while staring at its plot: *Symmetric or lopsided? Short tail or heavy tail? What breaks if I pretend this is Normal?*"

### 4. Technical Definition
**Distribution diagnostics** translate visual plot properties (unimodality, skewness, tail weight) into scaling choices, loss/error sensitivity, and tail monitoring.

### 5. Simple Explanation
- Normal -> Z-score scaling behaves predictably.
- Right-skewed -> Standard scaling crams ordinary users near zero while tail points dominate; consider log scaling or tree models.
- Heavy-tailed -> Monitor `P95`/`P99`, keep real extremes, never rely solely on average error.

### 6. Real-World Example
Budgeting cloud autoscaling from *average* request spikes (`16.3`) crashes servers during heavy-tailed bursts hitting `828.8`.

### 7. AI/ML Engineering Relevance
Directly builds **Outcome 1** (*Read a plot and explain what it implies for an ML model*).

### 8. Instructor Talking Points
Show **Slide 8** checklist (`Mean vs. Median`, `P99/Max vs. Median`, real risk vs. sensor bug).

### 9. Practical Demonstration & 3-Minute Student Activity (`run: instructor`)
Run the brief comparison table and ask students (in pairs, 3 minutes) to classify 3 unseen ML columns (**API latency `Mean=120, Median=119, Max=176`**, **Basket `$` `Mean=49, Median=42, Max=212`**, **Spike error `Mean=16, Median=9.6, P99=98, Max=829`**) and pick one ML preprocessing step for each:
```bash
python3 demos/demo_01_distribution_plotter.py --brief
```

### 10. Expected Output
```text
- Normal (API Latency, ms): Mean=119.7, Median=119.7, P99=154.3, Max=176.3
- Right-Skewed (Order Value, $): Mean=49.6, Median=42.2, P99=154.5, Max=211.6
- Heavy-Tailed (Error Spike Size): Mean=16.3, Median=9.6, P99=98.4, Max=828.8
```

### 11. Common Misconceptions
- *"Every column must be forced into a Normal bell."* -> Not needed; inspect shape to pick appropriate scaling/metrics rather than mangling real risk.

### 12. Questions to Ask Students
1. Housing dataset shows `Median=$320k`, `Mean=$510k`, `Max=$8.5M`. Name the shape and what happens to a standard MSE regression loss.

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. **Right-skewed** (with extreme tail). A few `$8.5M` luxury homes inflate squared errors (`MSE`), pulling predictions away from typical `$320k` houses unless addressed.

### 14. Short Recap & Done Criterion
Shape tells us how reality stretches around the center. Next, return to our weather forecaster: what if two forecasts share the **exact same center (`Mean = 20`)**? -> **Topic 2**.  
**Done when:** Students diagnose a right-skewed / heavy-tailed housing summary (`Median=$320k, Mean=$510k, Max=$8.5M`) and explain what breaks if fed blindly into standard MSE / Z-score scaling.

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
After class, students complete `# TODO` starter lab [exercise_01_distributions.py](../../exercises/exercise_01_distributions.py) (`python3 exercises/exercise_01_distributions.py`) to codify the shape classifier and ML advice mapping. *(Instructor reference: `course/solutions/solution_01_distributions.py` — do not display while screen-sharing.)*

### Done-check
Record `yes` / `partial` / `no` in `.class/progress.md` for Beats `1.1`–`1.3` (specifically verify Outcome 1: Plot reading -> ML impact). Flag any confusion between *tail side* vs *peak side* as `partial` to revisit after break.

### Clean-up
Confirm `demos/output/distributions_comparison.svg` rendered cleanly and transition verbally back to the weather story (*20°C average forecast*).

