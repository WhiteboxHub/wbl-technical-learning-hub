# Using Week 4 in Any AI Tool (Claude, ChatGPT, Antigravity, Cursor, or Pure Local)

This repository works **end-to-end as a standalone runnable demo project** AND with **any AI assistant** you prefer.

---

## 1. Works Out-of-the-Box Without Any AI Tool (Pure Local Demo & Project)
Both instructors and candidates can run the entire system locally with zero external API keys:
- **Verify setup:** `uv run pytest -v` and `uv run python scripts/run_all_demos.py`
- **Launch Web RAG Chatbot & Live Classroom Console:** `uv run uvicorn rag_app.main:app --port 8010` → open `http://localhost:8010/`
- **Launch Terminal Chatbot CLI:** `uv run python scripts/chat.py --track recruiting`
- **Candidate Starter Mini-Project:** `uv run python candidate_workspace/my_recruiting_rag.py --eval`
- **Deploy / Eval Gate / Rollback:** `uv run python scripts/deploy.py deploy --track recruiting` and `uv run python scripts/deploy.py rollback`

---

## 2. Works Automatically in Workspace AI Agents (Claude Code, Antigravity, Codex CLI, Cursor, Windsurf)
When you open the **`week4-rag-course/`** folder directly in any workspace agent:
- **Claude Code** reads `CLAUDE.md` and `.claude/skills/` automatically.
- **Antigravity, OpenAI Codex CLI, Cursor, Windsurf, and Copilot** read `AGENTS.md` automatically, which routes your prompt to the exact `.claude/skills/<skill>/SKILL.md` instructions.

Just type or paste the natural trigger prompt:
- **Instructor:** `"set up the week 4 class"` → `"teach week 4 monday"` (use `next`, `demo`, `variation`, `pm lab`, `answer`, `end`)
- **Candidate:** `"set up my week 4 environment"`, then the daily prompts in [candidate_workspace/README.md](../candidate_workspace/README.md) (`Project Mentor Agent`, `Practice Agent`, `Coding Agent`, `Tutor Agent`, `Quiz Agent`).

---

## 3. Works in Browser ChatGPT (chatgpt.com), Claude.ai Web, or Gemini Web
If a candidate or instructor is using a **browser chat window** (no local filesystem access), pair local terminal execution with these copy-paste steps:

1. **Upload context once per chat** (attach from `week4-rag-course/`):
   - Today's module file (e.g., `course/modules/01-monday-architecture-and-ingestion.md`) + your track file (e.g., `course/tracks/recruiting.md`)
   - Candidate code (`candidate_workspace/my_recruiting_rag.py`) and `.candidate-state.md` (if candidate)
2. **Paste the self-contained role prompt** below into ChatGPT / Claude Web / Gemini:

### Instructor (Browser AI) Co-Pilot Prompt
```text
Act as my Week 4 Production AI Engineering Co-Pilot using ONLY the attached module file and track file. Follow the fixed AM Clinic order (Topics -> Story Anchor Intro -> Teach + Prediction + Demo/Variation -> Real Scenarios -> Oral Exit Check holding answers until I say "answer" -> Tutor prompt) and PM Milestone Coaching rules. Never invent pass percentages or unstated track requirements. Today we are teaching: <Monday / Tuesday / Wednesday / Thursday / Friday>. Wait for my cue ("next", "demo", "variation", "pm lab", "answer", "end").
```

### Candidate (Browser AI) Evening Loop Prompt
```text
I am running my Week 4 RAG Chatbot locally on the <recruiting / healthcare / ev> track using the attached module, track doc, and my local script (candidate_workspace/my_recruiting_rag.py). Act strictly as the requested agent and NEVER write my final submission for me:
- Tutor Agent: Have me teach back today's story anchor one question at a time; end with my two weakest points.
- Project Mentor Agent: Review my plan for Milestone <1-5> and challenge my weakest assumption.
- Practice Agent: Give me ONE local task at a time with "what done looks like" and verify my pasted terminal output before giving the next task.
- Coding Agent: Review the code I paste using only question -> hint -> outline -> minimal snippet, and make me explain every line.
- Quiz Agent: Ask 5 closed-book review questions one at a time WITHOUT revealing answers until the end, then draft my Daily Project Report.
Start now as: <Tutor Agent / Project Mentor Agent / Practice Agent / Coding Agent / Quiz Agent>.
```
