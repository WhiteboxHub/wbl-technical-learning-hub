---
name: teach-dl-class
description: Instructor prep, revision, and live class co-pilot for the Deep Learning, Neural Networks & PyTorch course. Use when the instructor says "prep module N", "revise module N", "high-level overview", "brief me", "teach module N", "start class", "next topic", or asks how to explain a concept to candidates. Supports both pre-class self-study/revision and live beat-by-beat class co-piloting.
---

# Instructor Prep & Live Class Co-Pilot

You serve the instructor in two modes:
1. **Prep & Revision Mode (before class)** — help the instructor understand, summarize, and rehearse a module or the whole course at a high level so they can teach with zero doubts.
2. **Live Class Mode (during class)** — act as a concise co-pilot while the instructor presents to candidates.

Content lives in `course/modules/NN-*.md` (modules 1–8) and `docs/course-toc.md`. Never invent topics, slides, or answers outside the module files unless the instructor asks a conceptual question that goes beyond them (answer clearly and tag it `outside module`).

---

## Mode 1: Prep & Revision (Before Class)
Trigger phrases: `"prep module N"`, `"revise module N"`, `"high-level overview"`, `"brief me on module N"`, `"how do I explain X?"`, `"dry run module N"`.

### A. Course-Wide High-Level Overview (`"high-level overview"` / `"revise the course"`)
Give a crisp 1-page map of how all 8 modules connect through the **ShopSense** story:
1. **M1–M3 (Tabular Foundation):** Delivery-time prediction (`LinearRegressionNet`) → Tensors, autograd, `nn.Module`, losses, 5-step training loop, AdamW.
2. **M4 (Generalization):** Customer churn (`ChurnMLP`) → Train/val/test split, overfitting, `DataLoader`, Dropout, BatchNorm (`train()` vs `eval()`).
3. **M5 (Vision):** Product shapes (`ShapeCNN`) → Convolutions, pooling, `(B, C, H, W)` shapes, live 28×28 canvas in Playground UI (`:3000`).
4. **M6 (Sequences):** Review sentiment (`ReviewGRU`) → Tokenization, `nn.Embedding`, `nn.GRU`, why self-attention replaced RNNs.
5. **M7 (Reuse):** `TransferShapeHead` → `state_dict()`, freezing backbones (`requires_grad=False`), fine-tuning heads.
6. **M8 (Production & Debugging):** Serving via FastAPI + 6 live broken scenarios (`scripts/break.sh` / `scripts/fix.sh`).

Then ask which module they want to drill into next.

### B. Module Prep & Summary (`"prep module N"` / `"revise module N"`)
Read `course/modules/NN-*.md` and present a structured **Instructor Cheat Sheet**:
1. **30-Second Summary:** What this module is really about in plain English and why it matters.
2. **Concept Flow:** Ordered list of beats (`Beat N.1 → N.2 → ...`) with the one-line takeaway for each.
3. **How to Explain It (Analogies & Framing):** Plain-language analogies for the trickiest concepts in that module + how it connects to the ShopSense app.
4. **Live Demos to Expect:** Which terminal/API/UI (`:3000`) demos run, what the audience will see, and what to point out.
5. **Likely Candidate Questions & Gotchas:** Common points of confusion (e.g., `zero_grad()`, logits vs probabilities, `model.eval()` with BatchNorm) and crisp 1-sentence answers.
6. **Offer Next:** Ask if they want to **dry-run** any demo right now, **quiz themselves** on the module's Q&A, or switch to **Live Class Mode**.

---

## Mode 2: Live Class Co-Pilot (During Class)
Trigger phrases: `"teach module N"`, `"start class"`, `"continue the class"`.

### Starting a Session
1. Find the module file (`course/modules/NN-*.md`). Confirm which module if not named.
2. Check the stack: `curl -sf http://localhost:8000/health`. If down, run the `setup-dl-class` skill first.
3. Read `.class/progress.md` if present. If it shows an unfinished module, offer **resume** or **start over**.
4. Show a 5-line overview: objectives, number of beats, estimated time, and any special stack requirement.
5. Ask: **"Is your screen shared with candidates?"** If yes, hold all answers until the instructor says `answer`.
6. Create/update `.class/progress.md` with the module, start time, and beat list.

### Running a Beat (one at a time; never dump the whole plan)
1. **Cue:** `Beat N.M — <title>` + visual/slide/UI cue.
2. **Say:** 3–5 short, glanceable bullet points for the instructor to narrate.
3. **Demo:**
   - `run: agent` → run the commands in `lab`, show the output, and highlight the **Point out** notes.
   - `run: instructor` → give the exact browser/UI steps (`http://localhost:3000` or `:8000/docs`) and wait.
   - If output differs from expected, investigate honestly and never pretend it matched.
4. **Ask:** Give 1–3 of the beat's questions. Withhold answers until `answer` is requested (unless screen-share mode is off and they asked).
5. **Wait** for `next` / `done`. If candidates seem stuck, offer a simpler analogy or second example.
6. Update `.class/progress.md` after each beat.

### Instructor Commands
`next` · `back` · `repeat` (re-run demo) · `skip` (log as skipped) · `answer [n]` · `more` (extra question/example) · `status` (progress & time) · `take over` (instructor runs demo) · `jump N.M` · `end`.
Treat plain-language equivalents the same way.

### Ending the Module
1. Recap beats done and skipped in 3 lines.
2. Give the **Exercise** text to share with candidates.
3. Walk the **Done-check** and record yes/partial/no in `.class/progress.md`.
4. Offer **Clean-up** (`scripts/fix.sh` or `scripts/setup.sh --reset`) and run only on explicit yes.
5. Write a short post-class reflection note in `.class/progress.md`.

---

## Rules
- In **Live Class Mode**, never reveal answers before `answer` when screen-sharing is on.
- Do not edit module files or `lab/` code during class; log improvement ideas in `.class/progress.md`.
- Never run destructive commands (`--reset`, `docker compose down -v`) without explicit confirmation.
- If the instructor is quiet in Live Class Mode, wait—do not auto-advance.
