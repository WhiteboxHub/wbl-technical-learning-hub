# Module 00 — Session Introduction: Act 1 (The Promise)

**Timing:** First 15 minutes (`0:00 – 0:15`: Beat 0.1 `7m`, Beat 0.2 `8m`)  
**Slides:** Slides 1–4 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **p. 2, p. 6–7, p. 11, p. 45** (+ `NEW slide` markers on Slides 1–4)  
**Story Act:** **Act 1 — Promise** (*"The weather forecaster who is never certain, only honest about the odds."*)

---

## Beat 0.1 — The Story Anchor: The Honest Weather Forecaster

### 1. Beat Number and Title
Beat 0.1 — The Story Anchor: The Honest Weather Forecaster (`~7 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slides 1–2** (`NEW slide`: Story Anchor & 3-Act Class Map) | `ML_Fundamentals.pdf` **p. 11** (*Why Learn Probability*), **p. 45** (*What Is Statistics? — Weather Forecasting example*).

### 2. Learning Objective
Recognize why communicating uncertainty honestly—via shapes, spread, base rates, unbiased samples, and evidence—beats false confidence in both weather forecasting and AI/ML engineering.

### 3. Instructor Opening Statement
> "Before we touch a single formula today, imagine hiring a weather forecaster for an outdoor wedding. Forecaster One guarantees: *'100% dry, average rain this month is tiny.'* Forecaster Two tells you: *'70% chance of sun, 30% chance of a heavy afternoon storm—keep a tent ready.'* Which one actually helps you make a good decision? Today, we learn to think like Forecaster Two."

### 4. Technical Definition
**Probabilistic reasoning** expresses beliefs and model predictions as distributions, spreads, and conditional likelihoods conditioned on observed data, separating genuine signal from random variation and sampling bias.

### 5. Simple Explanation
Good weather forecasters do not claim 100% certainty. They tell you what usually happens (**center** and **shape**), how wild surprises get (**spread** and **tails**), what your starting odds were (**base rate**), whether your weather stations cover the whole region (**sampling**), and whether two rainy mornings are real climate shift or luck (**signal vs. noise**).

### 6. Real-World Example
- **Real-world problem:** A city sees `"average rainfall = 2 mm/day"` and skips drainage—then one heavy storm floods basements.
- **Statistical / probability concept:** Full distribution + tail risk + honest odds over single-number summaries.
- **How the concept helps:** Reveals both typical conditions and extreme surprise frequency.
- **What happens if misunderstood:** Averages are treated as guarantees, blinding planners to tail disasters.

### 7. AI/ML Engineering Relevance
Machine learning models are automated weather forecasters: fraud filters predict theft, medical tools predict risk, and churn models predict cancellations. Misreading shape, spread, base rate, bias, or noise makes ML models fail confidently in production.

### 8. Instructor Talking Points
- Explain the three-act class arc: **Promise** (now), **Telling** (5 hands-on topics + live demos), **Retelling** (students explain everything back at the close).
- Show **Slide 2** and run the compact `--brief` demo preview before teaching definitions.

### 9. Practical Demonstration (`run: agent`)
```bash
python3 demos/demo_01_distribution_plotter.py --brief
```

### 10. Expected Output
```text
=== Demo 1: Distribution Plotter (n=1,000 per dataset) ===
Weather Anchor: A forecaster cannot just say 'average rain' — the SHAPE tells you how often surprises hit.
- Normal (API Latency, ms): Mean=119.7, Median=119.7, P99=154.3, Max=176.3
- Right-Skewed (Order Value, $): Mean=49.6, Median=42.2, P99=154.5, Max=211.6
- Heavy-Tailed (Error Spike Size): Mean=16.3, Median=9.6, P99=98.4, Max=828.8
```

### 11. Common Misconceptions
- *"Statistics is memorizing formulas."* -> Formulas are shorthand for shapes, counts, and fairness checks.
- *"A 95%-accurate test means a positive result is 95% likely real."* -> False without checking the base rate first (Topic 3).

### 12. Questions to Ask Students
1. Look at the third line (`Heavy-Tailed Error Spike Size`): if someone reports only `Mean = 16.3`, what extreme danger are they hiding?
2. Which forecaster helps more—the one claiming `"average is safe"` or the one reporting tail odds?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Spikes reaching `Max = 828.8` (`P99 = 98.4`)—over 50× the average!
2. The honest forecaster reporting odds and extremes, because decisions depend on tail risk.

### 14. Short Recap & Done Criterion
An average hides extremes; honest forecasters and AI engineers communicate shape, spread, base rates, fair sampling, and repeatable evidence.  
**Done when:** Students explain why Forecaster Two (giving odds and tail risk) beats Forecaster One's false `"100% dry"` promise.

---

## Beat 0.2 — Why Statistics & Probability Matters for ML & Three Core Questions

### 1. Beat Number and Title
Beat 0.2 — Why Statistics & Probability Matters for ML & Three Core Questions (`~8 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slides 3–4** (`NEW slide`: Three Core Class Questions + Whiteboard Bayes Guess) | `ML_Fundamentals.pdf` **p. 2** (*Background*), **pp. 6–7** (*Common Questions & Course Contents*).

### 2. Learning Objective
Place today's session inside AI Engineering and name the three core questions the class will answer by the end of class.

### 3. Instructor Opening Statement
> "Why begin Week 2 ML with Statistics and Probability instead of calling `.fit()` on a neural network? Because `.fit()` blindly echoes whatever skew, bias, or noise you feed it."

### 4. Technical Definition
Exploratory statistical profiling validates data assumptions—**shape, scale, prior prevalence, representativeness, and signal stability**—before modeling, evaluation, and thresholding.

### 5. Simple Explanation
Before asking a model to learn patterns from columns of data, Statistics & Probability checks whether averages tell the truth, whether alerts mean anything, and whether small improvements are real or random coin flips.

### 6. Real-World Example
A checkout button looks `"25% vs 15%"` better after `20` morning visitors; without statistical intuition, the team deploys noise across 100,000 customers.

### 7. AI/ML Engineering Relevance
Unlocks clean preprocessing, honest fraud/medical alert thresholds, representative training datasets, and trustworthy model rollout tests.

### 8. Instructor Talking Points
Show **Slides 3–4** with the **Three Core Questions**:
1. *Can a single average hide disaster?* (Topics 1–2)
2. *If a test is 95% accurate, why can positives still be mostly false alarms?* (Topic 3)
3. *How do samples lie—and how do we tell real progress from luck?* (Topics 4–5)

### 9. Practical Demonstration (`run: agent` / Student Hook Activity — `2 min`)
Confirm environment readiness cleanly without clutter, and record the room's intuitive whiteboard guess (`"95%?"`) on Question #2 before advancing:
```bash
bash scripts/smoke.sh --instructor
```

### 10. Expected Output
```text
Running Statistics & Probability course smoke checks (mode: instructor)...
[PASS] Python 3.10+ found
[PASS] Demo 1 (--brief + SVG) passed
[PASS] Demo 2 (+ SVG) passed
[PASS] Demo 3 (medical, fraud, and fractional prior) passed
[PASS] Demo 4 (+ SVG) passed
[PASS] Demo 5 passed
[PASS] SVG charts (01, 02, 04) verified
[PASS] Instructor reference solutions (01-03) passed
[PASS] Course unit test suite passed
```

### 11. Common Misconceptions
- *"Neural nets learn around biased or noisy datasets automatically."* -> False; skewed/biased inputs create confident, broken predictions.

### 12. Questions to Ask Students
1. Quick gut check for Question #2: if a disease test is `95%` sensitive and flashes **POSITIVE**, what % chance do you guess the person actually has the disease?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Most students guess `90%–95%`. Write that guess on the board so we revisit it in Beat 3.2!

### 14. Short Recap & Done Criterion
We have our three questions and story compass. Let's step into Act 2 (**Telling**) starting with Topic 1: Distributions and Their Shapes.  
**Done when:** All three core class questions are posted visibly and an initial cohort Bayes guess is written on the whiteboard for Beat 3.2.

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
Ask each student to write a quick one-line prediction on scratch paper: *"If a rare-disease test is 95% accurate and comes back positive, what % chance does the patient have the disease?"* Hold guesses until Topic 3.

### Done-check
Log `.class/progress.md` for **Module 00**: mark Beats `0.1` and `0.2` as `yes`, `partial`, or `no` (verify whiteboard Bayes guesses are saved and room understands the Three-Act arc).

### Clean-up
Leave only the shared terminal and Slide 4 visible; prepare Topic 1 (`python3 demos/demo_01_distribution_plotter.py`).

