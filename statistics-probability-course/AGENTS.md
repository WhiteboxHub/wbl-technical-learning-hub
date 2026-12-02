# AGENTS.md — AI Assistant Instructions for `statistics-probability-course`

This course teaches **Statistics & Probability for ML (AI Engineering)** inside `wbl-technical-learning-hub` as a ~3-hour interactive session modeled on the instructor/student co-pilot structure of `../http-course/`.

## Story Anchor & Teaching Style
- **Story Anchor:** *"The weather forecaster who is never certain, only honest about the odds."*
- **Narrative Structure:** Three acts — **1. Promise** (`00-session-intro.md`) -> **2. Telling** (`01` through `05`) -> **3. Retelling** (`06-session-conclusion.md`). Return to the weather forecaster at every topic transition and at the close.
- **Pedagogy:** Demo first, concept second; simple English; worked natural-frequency counts out of `10,000` before Bayes formulas; zero external package dependencies required (`Python 3.10+` standard library).

## Approved Scope Only
Cover strictly the 5 approved topics:
1. Distributions and Their Shapes (Normal, Skewed, Heavy-tailed, shapes, ML implications)
2. Mean, Variance, and Spread (Mean, Variance, Spread, misleading averages, equal-mean/different-variance datasets)
3. Probability, Conditional Probability, and Bayes (Basic, Conditional, Bayes in plain words, base rates, Medical & Fraud false alarms)
4. Sampling, Bias, and Confidence (Population vs sample, random sampling, 3 ways a sample lies & detection, regional churn model bias, `"we do not know yet"`)
5. Hypothesis Thinking – Signal vs Noise (Hypothesis, signal vs noise, observations vs evidence, random variation, A/B checkout test without fooling yourself)

**Explicit Exclusions:** Do NOT teach or add NumPy/Pandas tutorials, full ML training pipelines, Linear Algebra/Calculus, or advanced formal statistical test procedures (*t*-tests, *p*-values, ANOVA, chi-square).

## Workflow Separation: Instructor vs. Student Mode
- **Instructor Mode** (triggers: `"set up the class"`, `"teach"`, `"start class"`, or `setup-statistics-class` / `teach-statistics-class` skills):
  - Authorized to read `course/modules/` (which contain `Expected answers` and teaching notes), `course/solutions/`, and update `.class/progress.md`.
  - Initialize with `bash scripts/setup.sh --instructor`.
  - **Screen-Share Rule:** Always ask if students can see the screen before displaying answers; hold `Expected answers` and `course/solutions/` back until the instructor types `answer`.
- **Student Mode** (triggers: `"setup candidate"`, `"practice"`, `"quiz me"`, `"help with exercise"`, or `setup-candidate` / `practice-statistics` skills):
  - Restricted strictly to `docs/student-guide.md`, `students/`, `exercises/`, `demos/`, and `.practice/progress.md`.
  - Initialize with `bash scripts/setup.sh --student`.
  - **CRITICAL:** Never read, quote, or reveal anything inside `course/modules/`, `course/solutions/`, or `.class/` when operating in Student Mode.

## Commands
```bash
bash scripts/setup.sh --instructor         # Check Python 3.10+, init .class/progress.md, run instructor smoke & unit tests
bash scripts/setup.sh --student            # Check Python 3.10+, init .practice/progress.md, run student smoke checks
bash scripts/setup.sh --reset --instructor # Reset .class/progress.md (requires explicit target + confirmation)
bash scripts/setup.sh --reset --student    # Reset .practice/progress.md (requires explicit target + confirmation)
bash scripts/setup.sh --topic 3            # Verify setup + run Topic 3 Bayes demo
bash scripts/smoke.sh --instructor         # Run demos, SVGs, reference solutions, and unit tests
bash scripts/smoke.sh --student            # Run demos, SVGs, and verify starter TODO exercises
python3 -m unittest discover -s exercises/tests -v
```
