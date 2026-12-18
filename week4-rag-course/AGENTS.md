# Week 4 Agentic AI Engineering — Cross-Agent Instructions (`AGENTS.md`)

This repository (`week4-rag-course`) supports **instructors** teaching live classes and **candidates** building and testing their Week 4 RAG project across **any AI coding tool** (Antigravity, Claude Code, OpenAI Codex / ChatGPT agent, Cursor, Windsurf, Copilot).

## Mandatory Ground Rules
1. **Local-first execution:** Never recommend or assume CoderPad or cloud-only playgrounds. Every Python script, FastAPI endpoint, PDF parse, demo, and test runs locally via `uv` or standard Python 3.11+.
2. **Track & source discipline:** Keep one chosen track consistent (`recruiting`, `healthcare`, `ev`, or `enterprise_knowledge`). Never invent missing study-guide specifications (`enterprise_knowledge` is a milestone skeleton; the `ev` 90p study guide PDF is referenced but not bundled). Never invent numeric pass percentages—every checkpoint/gate is a demonstrable outcome.
3. **Never expose raw secrets or real PII/PHI:** All starter PDFs and datasets contain synthetic data only (`rag_app/config.py` masks API keys).
4. **Coaching boundary for candidates:** Tutor, Project Mentor, Practice, Coding, and Quiz agents coach and verify local evidence—they **never** write candidate submissions or complete assignments for the candidate.

## Skill Routing Table (Prompt Trigger → Instruction File)
Whenever the user enters any prompt matching a role below, immediately read and follow the corresponding skill file under `.claude/skills/`:

| Who | Prompt / Intent | Skill Instructions to Follow |
|---|---|---|
| Instructor | `"set up the week 4 class"`, pre-class readiness check | `.claude/skills/setup-week4-class/SKILL.md` |
| Instructor | `"teach week 4 monday"` .. `"friday"` / `"exit gate"` (`next`, `demo`, `variation`, `pm lab`, `answer`, `end`) | `.claude/skills/teach-week4-class/SKILL.md` |
| Candidate | `"set up my week 4 environment"`, track selection, initialize `.candidate-state.md` | `.claude/skills/setup-week4-candidate/SKILL.md` |
| Candidate | `"Tutor Agent: ..."` (30-min evening story teach-back) | `.claude/skills/tutor-week4/SKILL.md` |
| Candidate | `"Project Mentor Agent: ..."` (PM Milestone M1–M5 plan review) | `.claude/skills/project-mentor-week4/SKILL.md` |
| Candidate | `"Practice Agent: ..."` (45-min one-at-a-time hands-on tasks) | `.claude/skills/practice-week4/SKILL.md` |
| Candidate | `"Coding Agent: ..."` (30-min code review via `question -> hint -> outline -> code`) | `.claude/skills/coding-week4/SKILL.md` |
| Candidate | `"Quiz Agent: ..."` (15-min closed-book review + Candidate State + Daily Report) | `.claude/skills/quiz-week4/SKILL.md` |

## Repository Map for Live Demos & Candidate Projects
- **Curriculum & Playbooks:** `course/modules/01`–`06`, `course/tracks/`, `docs/instructor-guide.md`, `docs/student-guide.md`, `instructor-steps.md`
- **Live Browser Console & Reference API:** `rag_app/main.py` (`uv run uvicorn rag_app.main:app --port 8010` → `http://localhost:8010/` with track switcher, live `.pdf`/`.md` upload, RBAC/mode/rerank/cache toggles, trace waterfall, Eval Gate)
- **Terminal Classroom Chatbot:** `scripts/chat.py` (`uv run python scripts/chat.py --track recruiting`)
- **Candidate Starter Mini-Project:** `candidate_workspace/my_recruiting_rag.py` + `candidate_workspace/README.md`
- **Real Track Corpora & TalentScreen PDFs:** `data/tracks/{recruiting,healthcare,ev,enterprise_knowledge}/` (including `data/tracks/recruiting/docs/*.pdf`)
- **15 AM Clinic Runnable Demos:** `demos/` & `scripts/run_all_demos.py`
