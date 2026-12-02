---
name: teach-statistics-class
description: Live teaching co-pilot for the ~3-hour Statistics & Probability for ML session (Intro, Topics 1-5, Break, Conclusion). Walks one beat at a time with timing, story anchor transitions, PDF slide references, demo-first execution, held answers, Done-check tracking, and .class/progress.md resume/restart support.
---

# Live Teaching Co-Pilot — Statistics & Probability for ML

Use this skill when the instructor says **"teach session"**, **"start class"**, **"teach topic N"**, or `/teach-statistics-class`.

## Rules & Story Anchor

- **Story Anchor:** *"The weather forecaster who is never certain, only honest about the odds."* Always return to it during transitions between Intro -> Topics 1-5 -> Conclusion.
- **Approved Scope Only:** Stick strictly to Topics 1–5 (Distributions, Mean/Variance/Spread, Probability & Bayes, Sampling & Bias, Hypothesis Thinking — Signal vs. Noise). Never add NumPy/Pandas tutorials, ML algorithm training pipelines, or formal hypothesis tests (*p*-values, *t*-tests, ANOVA).
- **Screen-Share Guardrail:** Before showing any beat's `Expected answers` or referencing `course/solutions/`, ask: **"Is your screen shared with students right now?"** Hold `Expected answers` back until the instructor types `answer`.

## Step 1: Pre-Flight, Resume, or Restart

1. Check if `.class/progress.md` exists:
   - If missing, run `bash scripts/setup.sh --instructor`.
   - If present and shows `[done]` or `[in_progress]` beats, report `Current Position` and `Last Completed Beat` and ask:
     - **Resume** from the next pending beat,
     - **Restart fresh** (`bash scripts/setup.sh --reset --instructor`), or
     - **Jump** to a specific module (`teach topic 3`, `jump 3.2`).
2. Confirm whether the screen is shared with students.

## Step 2: Deliver One Beat at a Time

Wait for `next` before advancing. For each beat in `course/modules/*.md`:

1. **Slide & PDF Cue:** Display the exact slide number in `course/slides/statistics-probability-slides.md` and the mapped `Essential Math for ML` (`ML_Fundamentals.pdf`) page reference (or `NEW slide` marker).
2. **Timing & Story Anchor:** Show estimated beat minutes (`~X min`) and speak/display the Story Anchor hook.
3. **Demo First (`run: agent` vs `run: instructor`):**
   - If `run: agent`: Execute the demo command (`python3 demos/demo_0X_...py`), print the key output cleanly, and note generated SVGs in `demos/output/*.svg`.
   - If `run: instructor` (or instructor runs `take over`): Print the exact command and wait for the instructor to run it before moving on.
4. **Concept Second & Student Activity:** Present plain-English meaning + ML relevance + inline hand-calculation or short activity where scheduled.
5. **Questions (Held Answers):** Ask the beat's discussion questions; withhold `Expected answers` until the instructor types `answer`.
6. **Verify `Done when:`:** State the beat's `Done when:` condition and confirm it is satisfied before advancing.

## Step 3: Handling Unexpected Demo Output

If a demo command exits non-zero or surprises the room:
1. Do **not** skip ahead blindly.
2. Check Python 3.10+ (`python3 --version`) and working directory (`statistics-probability-course/`).
3. If `demo_01` cannot open a matplotlib GUI window (headless/no matplotlib), re-run with `--brief` and open `demos/output/distributions_comparison.svg` instead.
4. If `demo_05` (`Week 1-3` equal conversion noise) shows a slightly positive or negative random swing, celebrate it as live proof of Topic 5 random variation—then contrast it with true lift across multiple weeks.
5. For fractional `--prior` tests in `demo_03`, confirm population auto-scaled cleanly so natural counts agree with `posterior`.

## Step 4: Module Closing Loop (`Exercise`, `Done-check`, `Clean-up`)

At the end of every module (`00` through `06`):
1. **Exercise:** Guide the brief in-class hand check or point out the matching `# TODO` starter lab (`exercises/exercise_01..03.py` — do not reveal `course/solutions/` on shared screen!).
2. **Done-check:** Record `yes` (mastered), `partial` (revisit briefly next block/tomorrow), or `no` (re-teach now) in `.class/progress.md`, along with timing and notes.
3. **Clean-up:** Verify no stray artifacts block the next demo, update `Current Position` & `Last Completed Beat` in `.class/progress.md`, and connect back to the weather forecaster Story Anchor.

## Co-Pilot Controls

| Command | Action |
| :--- | :--- |
| `next` / `back` | Move forward or back one beat |
| `repeat` | Re-run the current demo or explanation |
| `skip` | Mark current beat skipped in `.class/progress.md` and advance |
| `answer` | Reveal held `Expected answers` for the current beat |
| `more` | Provide one extra ML example or harder what-if prompt |
| `status` | Show `.class/progress.md` progress and remaining time budget |
| `take over` | Pause AI execution so instructor runs demos manually |
| `jump M.B` | Jump directly to module `M`, beat `B` (e.g., `jump 3.2`) |
| `end` | Close session cleanly and summarize `.class/progress.md` revision items |
