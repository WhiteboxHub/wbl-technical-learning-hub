# Practical Demonstrations Reference (`demos/`)

All demonstrations run on **Python 3.10+ standard library only** (`random`, `statistics`, `argparse`, `dataclasses`, `pathlib`) with **no required third-party packages**. Visual charts export automatically to `demos/output/*.svg` using pure Python SVG generation, and `demo_01_distribution_plotter.py` optionally accepts `--matplotlib` for GUI charts.

Run all commands from the `statistics-probability-course/` root directory.

---

## Demo Inventory

| Demo File | Course Topic | Story Connection | Output Artifacts |
| :--- | :--- | :--- | :--- |
| [demo_01_distribution_plotter.py](demo_01_distribution_plotter.py) | Topic 1: Distributions and Their Shapes *(plus Intro `--brief`)* | Average rainfall hides flash floods; the shape shows surprise frequency. | Terminal histograms + `demos/output/distributions_comparison.svg` |
| [demo_02_mean_variance_spread.py](demo_02_mean_variance_spread.py) | Topic 2: Mean, Variance, and Spread | Two weather models both average 20 min error; one swings wildly. | Number lines, spread stats + `demos/output/same_mean_different_spread.svg` |
| [demo_03_bayes_calculator.py](demo_03_bayes_calculator.py) | Topic 3: Probability, Conditional Probability, and Bayes | Updating forecast / alert odds when new evidence arrives against a low base rate. | Step-by-step natural-frequency Bayes breakdown (`medical`, `pdf`, `fraud`, custom) |
| [demo_04_sampling_bias.py](demo_04_sampling_bias.py) | Topic 4: Sampling, Bias, and Confidence | Placing rain gauges only on sunny hilltops vs. across the whole valley. | Classroom poll comparison, churn regional bias + `demos/output/sampling_bias_comparison.svg` |
| [demo_05_signal_vs_noise.py](demo_05_signal_vs_noise.py) | Topic 5: Hypothesis Thinking – Signal vs Noise | Separating one wet morning (noise) from a real shift (signal). | Small-sample (`n=20`) vs. larger-sample (`n=1,000`) A/B simulation |

---

## Demo 1 — Distribution Plotter (`demo_01_distribution_plotter.py`)

### Purpose
Plot and compare **Normal**, **Right-Skewed**, and **Heavy-Tailed** shapes using synthetic ML telemetry (`n=1,000` points each) so students see why a single average hides tail risk.

### Learning Objective
Students can identify Normal, Right-Skewed, and Heavy-Tailed plots visually, explain why `Mean > Median` in skewed data, and state what each shape implies for feature scaling and ML tail risk.

### Complete Source Code
- Source: [demo_01_distribution_plotter.py](demo_01_distribution_plotter.py)

### Required Dependencies
- **Core:** Python 3.10+ standard library only.
- **Optional GUI:** `matplotlib` (only if passing `--matplotlib`).

### Exact Execution Commands
```bash
python3 demos/demo_01_distribution_plotter.py --brief
python3 demos/demo_01_distribution_plotter.py
python3 demos/demo_01_distribution_plotter.py --no-svg
python3 demos/demo_01_distribution_plotter.py --matplotlib
```

### Expected Terminal Output and Visualization
Observed output of `python3 demos/demo_01_distribution_plotter.py`:
```text
=== Demo 1: Distribution Plotter (n=1,000 per dataset) ===
Weather Anchor: A forecaster cannot just say 'average rain' — the SHAPE tells you how often surprises hit.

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

--- Right-Skewed (Order Value, $) ---
Mean=49.57 | Median=42.24 | Std=31.24 | P95=107.36 | P99=154.52 | Max=211.63
     1.3-  21.2 | #################                (168)
    21.2-  41.0 | ################################ (313)
    41.0-  60.9 | #######################          (226)
    60.9-  80.8 | ###############                  (142)
    80.8- 100.7 | ########                         (75)
   100.7- 120.5 | #####                            (50)
   120.5- 140.4 | #                                (10)
   140.4- 160.3 | #                                (8)
   160.3- 180.1 | #                                (5)
   180.1- 200.0 |                                  (2)
  > 200.0       | *                                (1 extreme tail points)

--- Heavy-Tailed (Error Spike Size) ---
Mean=16.31 | Median=9.60 | Std=39.11 | P95=38.11 | P99=98.44 | Max=828.81
     7.5-  14.8 | ################################ (806)
    14.8-  22.0 | ####                             (97)
    22.0-  29.3 | #                                (26)
    29.3-  36.5 | #                                (15)
    36.5-  43.8 | #                                (14)
    43.8-  51.0 | #                                (13)
    51.0-  58.3 |                                  (5)
    58.3-  65.5 |                                  (2)
    65.5-  72.8 |                                  (4)
    72.8-  80.0 |                                  (2)
  > 80.0       | ****************                 (16 extreme tail points)

=== What These Shapes Mean for an ML Model ===
1. Normal (API Latency): Mean (119.7 ms) ≈ Median (119.7 ms). Standard scaling & Z-scores behave cleanly.
2. Right-Skewed (Order Value): Mean ($49.6) > Median ($42.2). Rare big orders pull the average up; consider log transform.
3. Heavy-Tailed (Error Spikes): Mean (16.3) hides a Max of 828.8. Standard Gaussian assumptions fail on tail risk!
```
Also exports `demos/output/distributions_comparison.svg`.

### Step-by-Step Explanation
1. Generates 1,000 reproducible points per distribution shape (`seed=42`).
2. Normal latency clusters evenly (`Mean=119.73 ≈ Median=119.72`).
3. Right-skewed orders crowd left while high orders pull `Mean=$49.57` above `Median=$42.24`.
4. Heavy-tailed spikes look calm for 806 points (`7.5–14.8`) while 16 points exceed `80` and reach `828.81`, pushing `Std=39.11` over twice the `Mean=16.31`.

### Common Errors and Solutions
- **`[Info] matplotlib is not installed`:** Expected when passing `--matplotlib` in minimal environments; SVG output still renders cleanly.

### Instructor Explanation
Point out that without fitting any ML model, simply plotting the shape prevented crunched Z-scores on skewed columns and blind SLA guarantees on heavy-tailed spikes.

---

## Demo 2 — Same Mean, Different Variance & Spread (`demo_02_mean_variance_spread.py`)

### Purpose
Prove that two models with identical `Mean` (`20.00`) and `Median` (`20.00`) behave completely differently when variance differs, and demonstrate how one outlier distorts the mean.

### Complete Source Code
- Source: [demo_02_mean_variance_spread.py](demo_02_mean_variance_spread.py)

### Exact Execution Command
```bash
python3 demos/demo_02_mean_variance_spread.py
```

### Expected Terminal Output and Visualization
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
```
Also exports `demos/output/same_mean_different_spread.svg`.

### Common Errors and Solutions
- Confusing sample vs. population variance divisor (`n-1` vs. `n`): both show `Model B >> Model A`.

---

## Demo 3 — Step-by-Step Bayes Calculator (`demo_03_bayes_calculator.py`)

### Purpose
Teach Bayes' Theorem via `10,000`-case natural frequencies for both Medical Screening (`19.00%`) and ML Fraud Alerts (`8.27%`).

### Complete Source Code
- Source: [demo_03_bayes_calculator.py](demo_03_bayes_calculator.py)

### Exact Execution Commands
```bash
python3 demos/demo_03_bayes_calculator.py --scenario medical
python3 demos/demo_03_bayes_calculator.py --scenario pdf
python3 demos/demo_03_bayes_calculator.py --scenario fraud
python3 demos/demo_03_bayes_calculator.py --prior 0.30 --sensitivity 0.95 --fpr 0.0409
```

### Expected Terminal Output (`--scenario medical` & `--scenario fraud`)
Observed `--scenario medical`: `100` sick / `9,900` healthy -> `95.0` TP vs `404.9` FP -> `0.1900 (19.00%)`.  
Observed `--scenario fraud`: `20` fraud / `9,980` normal -> `18.0` TP vs `199.6` FP -> `0.0827 (8.27%)`.

### Common Errors and Solutions
- Passing `1` instead of `0.01` for `1%`: probabilities must be in `(0, 1)`.

---

## Demo 4 — Sampling Bias Simulator (`demo_04_sampling_bias.py`)

### Purpose
Compare front-row convenience sampling against whole-classroom random sampling, and illustrate regional churn model bias (`90% Urban / 10% Rural` vs `50/50`).

### Complete Source Code & Command
- Source: [demo_04_sampling_bias.py](demo_04_sampling_bias.py)
```bash
python3 demos/demo_04_sampling_bias.py
```

### Expected Terminal Output
```text
=== Demo 3: Sampling Bias (Classroom Poll) ===
Question: Did the class master today's statistics lesson?

  True Whole Classroom (Rows 1-6)  | n=120 | Mean Score= 69.3% | Ready= 31.7%
  Biased Sample (Front Row Only)   | n= 20 | Mean Score= 87.1% | Ready=100.0%
  Random Sample (Whole Room)       | n= 20 | Mean Score= 75.0% | Ready= 45.0%

  Front-row bias error : +17.8 percentage points (misleads the instructor!)
  Random sample error  : +5.7 percentage points (representative of the room)

=== ML Scenario: Churn Model Regional Sampling Bias ===
  True National Population (50% Urban / 50% Rural): 15.0% churn
  Biased Training Sample   (90% Urban / 10% Rural): 7.0% churn  <-- UNDERESTIMATES RISK!
  Random Balanced Sample   (n=200)                : 13.5% churn  <-- ACCURATE!
  Result: The biased churn model predicts 'almost nobody churns' and fails badly in rural regions.
```
Also exports `demos/output/sampling_bias_comparison.svg`.

---

## Demo 5 — Signal vs. Noise Simulator (`demo_05_signal_vs_noise.py`)

### Purpose
Show why A/B testing `n=20` visitors swings wildly by pure coincidence while `n=1,000` shrinks random variation cleanly so real improvements stand out.

### Complete Source Code & Command
- Source: [demo_05_signal_vs_noise.py](demo_05_signal_vs_noise.py)
```bash
python3 demos/demo_05_signal_vs_noise.py
```

### Expected Terminal Output
Equal-conversion mornings (`n=20`) jump to `-10.0 pts` (`A=25.0% | B=15.0%`); equal-conversion weeks (`n=1,000`) settle to `-1.2`, `-0.1`, `-0.8` pts; true `+6 pt` lift (`10% vs 16%`) delivers `+6.9`, `+4.9`, `+5.7` pts consistently.

