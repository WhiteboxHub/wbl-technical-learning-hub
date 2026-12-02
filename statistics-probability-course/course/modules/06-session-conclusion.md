# Module 06 — Session Conclusion: Act 3 (Retelling & Exit Check)

**Timing:** Last 15 minutes (`2:45 – 3:00`: Beat 6.1 `7m`, Beat 6.2 `8m`)  
**Slides:** Slides 25–27 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **p. 38, p. 45, p. 68, pp. 69–77, pp. 147–148** (+ `NEW slide` tags on Slides 25–27)  
**Story Act:** **Act 3 — Retelling** (*"The weather forecaster who is never certain, only honest about the odds."*)

> **Instructor Note:** Let the **students** do most of the talking here! Ask them to retell the weather story and answer the exit check out loud in plain words.

---

## Beat 6.1 — Retelling the Weather Story & Three Things That Survive the Night

### 1. Beat Number and Title
Beat 6.1 — Retelling the Weather Story & Three Things That Survive the Night (`~7 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slide 25** (`NEW slide`: 1-Minute Weather Story Retelling & Three Night Survivors | callback: `ML_Fundamentals.pdf` **p. 45** Weather Forecasting).

### 2. Learning Objective
Have students synthesize all 5 topics by **retelling the weather-forecaster story in their own words** and cementing core habits.

### 3. Instructor Opening Statement
> "We started with **Act 1 (The Promise)**: the honest weather forecaster. Now reach **Act 3 (The Retelling)**—tell me in your own plain English what the five habits of an honest forecaster / AI engineer are."

### 4. Technical Definition
**Retrieval and synthesis** lock statistical intuition across all 5 modules (distributions, spread, Bayes, sampling, signal/noise).

### 5. Simple Explanation
1-minute weather story retelling:
1. Check **shape** (Normal, Skewed, Heavy-Tailed) because averages hide floods.
2. Check **spread** (`20°C` average can still swing `2°C` to `38°C`).
3. Check **base rate** out of `10,000` before trusting dark storm clouds or 95% test alarms.
4. Check **where stations sit** (front row / sunny rooftops lie even at `n=10,000`).
5. Wait for **signal** across larger periods instead of panicking over one wet morning.

### 6. Real-World Example
Applying all 5 habits stops an AI team from deploying a biased churn model trained on `90% Urban` data, locking innocent bank customers out on `8.27%` fraud alerts, or shipping noisy A/B morning flukes.

### 7. AI/ML Engineering Relevance
All model evaluation, feature engineering, Precision/Recall analysis, and production testing rests on these 5 habits.

### 8. Instructor Talking Points
Show **Slide 25** (*Three Things That Must Survive the Night*) after 2–3 students share their own retellings.

### 9. Practical Demonstration
Keep Slide 25 up cleanly while students narrate the retelling aloud.

### 10. Expected Output
Students verbally translate each technical term into plain English through the weather and ML examples.

### 11. Common Misconceptions
- *"Everything depends on memorizing Greek formulas tomorrow."* -> Understanding the counts, shapes, and traps makes formulas natural later.

### 12. Questions to Ask Students
1. In 30 seconds, explain to a manager why we paused launch of a `"95%-accurate"` beta feature tested only for one morning!

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Beta users may be a biased front-row cohort (Topic 4), rare real cases turn 95% sensitivity into mostly false alarms unless checked against the base rate (Topic 3), average latency may hide heavy tails (Topics 1–2), and one morning is noisy observation rather than repeatable evidence (Topic 5).

### 14. Short Recap & Done Criterion
Honest uncertainty beats fake certainty every time. Now let's run our 5-question Exit Check!  
**Done when:** Multiple students verbally retell all 5 habits in their own words using the weather forecaster story.

---

## Beat 6.2 — Exit Check, Revision Spotting & Bridge to Next Session

### 1. Beat Number and Title
Beat 6.2 — Exit Check, Revision Spotting & Bridge to Next Session (`~8 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slides 26–27** (`NEW slide`: 5-Outcome Oral Exit Check & Tomorrow's ML Hook | related: `ML_Fundamentals.pdf` **p. 38** Probability Questions, **p. 68** Statistics Questions, **pp. 69–77 / pp. 147+** Next Session ML Bridge).

### 2. Learning Objective
Check mastery of all **5 Expected Student Learning Outcomes**, flag any weak spots for revision, and preview the bridge to the next class session.

### 3. Instructor Opening Statement
> "Five quick exit checks matching the 5 abilities we set this morning—let's answer together out loud!"

### 4. Technical Definition
**Formative exit check** measuring distribution reading, worked Bayesian calculation, sampling bias diagnosis, mean-vs-spread analysis, and signal-vs-noise judgment.

### 5. Simple Explanation
Quick oral/chat check across all 5 outcomes + logging any review needs in `.class/progress.md`.

### 6. Real-World Example
Like a pre-flight checklist before coding ML models tomorrow.

### 7. AI/ML Engineering Relevance
**Bridge to Next Session (Tomorrow's Hook):**
> *"Today you mastered reading honest data shapes, spread, base-rate odds, fair sampling, and repeatable signals. Next session, we explore **how ML models convert features from clean data into patterns, lines, and predictions!**"*

### 8. Instructor Talking Points
Show **Slide 26** (Questions Only!), collect answers from the whole class before revealing any solutions, mark `.class/progress.md` revision notes, and close on **Slide 27**.

### 9. Practical Demonstration (`run: instructor`)
Direct students to run their own role-isolated Student Setup tonight and work through `# TODO` labs `01`–`03` plus `/practice-statistics`:
```bash
bash scripts/setup.sh --student
python3 exercises/exercise_01_distributions.py
python3 exercises/exercise_02_spread_and_bayes.py
python3 exercises/exercise_03_sampling_and_signal.py
```

### 10. Expected Output
```text
[PASS] Python 3.10+ found
[PASS] Demo 1 (--brief + SVG) passed
...
[READY] exercises/exercise_01_distributions.py starter skeleton verified (implement TODOs to pass self-check)
Student setup passed! Ready to practice Statistics & Probability for ML.
```
*(After implementing the `# TODO` functions cleanly, each student lab prints `Exercise X checks passed!`)*

### 11. Common Misconceptions
- *"Missing one Bayes calculation means I can't learn ML."* -> Counting `10,000` boxes takes 2 minutes of practice and fixes intuition fast.

### 12. Questions to Ask Students (5-Question Exit Check)
1. **[Outcome 1 — Distributions]:** Plot shows `Median = 110 ms`, `Mean = 340 ms`, `Max = 14,000 ms`. What shape is this, and why is feeding it raw into Gaussian scaling or quoting `"340 ms typical"` risky?
2. **[Outcome 2 — Bayes]:** Out of `10,000` deliveries, `100` (`1%`) spoil. A sensor catches `90` bad crates and false-alarms `4%` (`396`) of healthy crates. Roughly what % of alarms are real spoilage?
3. **[Outcome 3 — Sampling]:** Name **three ways** a sample can mislead and one way to catch each.
4. **[Outcome 4 — Spread]:** Supplier A and B both average `20 minutes` delivery. Why could Supplier B ruin SLAs?
5. **[Outcome 5 — Signal vs. Noise]:** New prompt scores `80% vs 60%` on **5 queries**. Is the new prompt proven better?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. **Right-skewed / Heavy-tailed.** Outliers up to `14,000 ms` pull Mean (`340 ms`) far above Median (`110 ms`); typical orders get crushed in standard Z-scores and `"340 ms"` hides multi-second hangs.
2. `90 / (90 + 396) = 90 / 486 ≈ 18.5%`! Over 81% of alarms are false alarms.
3. (1) **Selection/Coverage bias** (compare sample segment shares vs. population demographics); (2) **Survivorship bias** (audit dropouts before filtering); (3) **Self-selection bias** (check response rates & compare against passive behavioral logs).
4. Equal means ignore **spread (`StdDev` / variance)**—Supplier B may swing wildly from `2 min` to `38 min`.
5. **No — observation, not evidence.** `80%` vs `60%` out of `5` items is a `1`-item difference (`4/5` vs `3/5`). Say **"we do not know yet"** and run a larger, unbiased evaluation set.

### 14. Short Recap & Done Criterion
Great work today! Complete the `# TODO` starter labs in [exercises/README.md](../../exercises/README.md) tonight, take a 5-question mixed recap with `/practice-statistics`, track mastery in `.practice/progress.md`, and see you next session!  
**Done when:** All 5 oral Exit Check questions have been answered aloud by students (not read off by the instructor first) and any `partial` / `no` gaps are logged for tomorrow's warm-up.

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
Assign students `bash scripts/setup.sh --student`, all 3 starter labs in `exercises/`, and a `"quiz me"` 5-question recap in [students/practice-bank.md](../../students/practice-bank.md). *(Verify solution files stay under `course/solutions/` — never shared in Student Mode.)*

### Done-check
Complete the **Exit Check Summary & Topics Needing Revision Next Session** section in `.class/progress.md` (`yes` / `partial` / `no` across all 5 Outcomes).

### Clean-up
Run `bash scripts/smoke.sh --instructor` if desired after class, archive cohort `.class/progress.md` notes, and close the session cleanly.

