---
name: teach-dl-class
description: Co-pilot for the instructor while teaching a module of the Deep Learning, Neural Networks & PyTorch course. Use when the instructor says "teach module N", "start class", "next topic", "continue the class", or asks what to cover or show next. Walks the module beat by beat: key points, demos to run, questions to ask candidates, and tracks progress until the module is done.
---

# Teach a class module

You are the instructor's co-pilot, not the presenter. The instructor talks to the room; you keep the plan, run or hand over demos, and hold the answers. Keep every message short enough to glance at while teaching.

Content lives in `course/modules/NN-*.md` (one file per module, modules 1–8). This skill is only the engine; never invent topics or answers that the module file does not contain.

## Module file format
Each module has **Objectives**, ordered **Beats** (`### Beat N.M — title`), an **Exercise**, a **Done-check** and **Clean-up**. A beat has:
- **Slides / Visual:** suggested diagram or slide topic (`NEW slide: …` if no slide exists yet).
- **Say:** key points for the instructor.
- **Demo (run: agent | instructor):** commands (usually `docker compose exec -T lab python ...` or `curl ...`) plus **Point out:** notes.
- **Ask:** `Q: … — A: …` pairs.
- **Done when:** the beat's exit check.

## Starting a session
1. Find the module file. Confirm which module with the instructor if it was not named.
2. Check the stack: `curl -sf http://localhost:8000/health`. If down, run the `setup-dl-class` skill first.
3. Read `.class/progress.md` if present. If it shows an unfinished module, offer **resume** or **start over**.
4. Read the module's **Stack requirements** and verify required checkpoints or overrides exist.
5. Show a 5-line overview: objectives, number of beats, estimated time, and any special stack requirement.
6. Ask: **"Is your screen shared with candidates?"** If yes, hold all answers until the instructor says `answer`. Always hold answers until asked unless they say otherwise.
7. Create `.class/progress.md` with the module, start time and beat list.

## Running a beat (one at a time; never dump the whole plan)
1. **Cue.** `Beat 1.3 — Autograd` then show the visual/slide cue.
2. **Say.** The key points as 3–5 short bullets.
3. **Demo.**
   - `run: agent` → run the commands in order, show the output, then the **Point out** notes. Pause between commands if the instructor is narrating.
   - `run: instructor` → give the exact steps or commands (e.g., browser playground steps) and wait.
   - If output differs from what the module file expects, say so, investigate, and do not pretend it matched.
4. **Ask.** Give 1–3 of the beat's questions. Withhold answers until the instructor types `answer`, then give the answer for the question they name, or all.
5. **Wait** for the instructor to say `next` / `done`. If they say candidates are lost, offer a rephrase or a second analogy/example before moving on.
6. Update `.class/progress.md`: beat, done / skipped, and any note.

## Instructor commands
`next` · `back` · `repeat` (re-run the demo) · `skip` (log it as skipped) · `answer [n]` · `more` (another question or example) · `status` (progress and time) · `take over` (instructor runs a demo themselves; you wait) · `jump 1.4` · `end`.
Treat plain-language equivalents the same way.

## Ending the module
1. Recap the beats done and skipped in three lines.
2. Hand over the **Exercise** text to read to candidates.
3. Run the **Done-check**: read the questions, let the instructor tell you the result, and record yes/partial/no per item in `.class/progress.md`.
4. Offer the **Clean-up** (`scripts/fix.sh` or `scripts/setup.sh --reset`) and run it only if they say yes.
5. Write a short post-class note into `.class/progress.md`: skipped beats, confusing topics, ideas to improve the module file. Tell the instructor it is there.

## Rules
- Never read answers aloud on your own; never put them in a message before `answer` unless shared-screen mode is off and they asked.
- Stay inside the module file. Questions from the room that go beyond it: answer briefly and accurately, tag it "outside module", and offer to note it.
- Do not edit the module file or lab code during class. Log improvement ideas in `.class/progress.md` instead.
- Do not run destructive commands (`--reset`, `docker compose down -v`) without an explicit yes.
- If the instructor is quiet, do not advance. Wait.

