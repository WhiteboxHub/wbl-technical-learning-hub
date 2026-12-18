# Candidate Mini-Project Workspace (`candidate_workspace/`)

Use this folder to **build, experiment with, and test your own RAG Chatbot locally** while keeping `rag_app/` intact as the reference architecture.

By default, this starter loads all **6 TalentScreen Recruiting PDFs** from `../data/tracks/recruiting/docs/`:
- **Candidate Resumes:** `resume_alex_rivera.pdf`, `resume_priya_nair.pdf`
- **Job Descriptions (JDs):** `jd_senior_ml_engineer.pdf`
- **Interview Guidelines:** `interview_guidelines_rubric.pdf`
- **Hiring Policies:** `hiring_policies_offer_approvals.pdf`
- **Recruitment SOPs:** `recruitment_sops_pipeline.pdf`
- **Internal Recruitment Knowledge Docs:** `internal_recruiting_kb_levels.pdf`

---

## Quick Start (Run Your Starter Mini-Project)
From `week4-rag-course/`:
```bash
uv run python candidate_workspace/my_recruiting_rag.py --question "Which candidate matches REQ-ML-402?"
```
Or launch the interactive CLI / Reference Browser Console to compare side-by-side:
- Browser UI + PDF Upload + Trace Waterfall: `uv run uvicorn rag_app.main:app --port 8010` -> `http://localhost:8010/`
- Interactive Terminal Chatbot: `uv run python scripts/chat.py --track recruiting`

---

## Exact Prompts to Run Each Step (Copy & Paste in Your AI Session)

### Step 1: Initialize Environment (Before Monday)
```text
set up my week 4 environment
```

### Step 2: PM Project Mentor (Before Starting Any Milestone M1–M5)
```text
Project Mentor Agent: My milestone is Milestone 1 - Ingestion and Index. Goal: parse all Recruiting PDFs in data/tracks/recruiting/docs/ inside candidate_workspace/my_recruiting_rag.py, redact PII, chunk with overlap, and verify 3 live retrievals. Review my plan, challenge my weakest assumption and check deliverables. Coach me; do not build it for me.
```

### Step 3: Practice Agent (45 min Evening Hands-On Tasks)
```text
Practice Agent: Turn Milestone 1 into one-at-a-time hands-on tasks using candidate_workspace/my_recruiting_rag.py and the Recruiting PDFs in data/tracks/recruiting/docs/. Tell me what to do, what done looks like and what evidence to show. Check evidence before the next task.
```
*(Swap `Milestone 1` for `Milestone 2`, `Milestone 3`, `Milestone 4`, or `Milestone 5` each day.)*

### Step 4: Coding Agent (30 min Code Review)
```text
Coding Agent: Review my own code for Milestone 1 in candidate_workspace/my_recruiting_rag.py. Check runtime, correctness and edge cases, readability and production shape. Use question -> hint -> outline -> code. I must explain every line.
```

### Step 5: Tutor Agent (30 min Teach-Back)
```text
Tutor Agent: Today we covered AI Architecture for the Project. Teach it back using The architect's blueprint day. Ask one question at a time and wait for my answer. If I am unclear, explain differently and ask me to try again. Do not complete my project task. End with my two weakest points and Updated Candidate State.
```

### Step 6: Quiz & Assessment Agent (15 min Closed-Book Check + Daily Report)
```text
Quiz Agent: Quiz me one question at a time as in a client review on Milestone 1. Do not reveal answers until the end. Identify weak areas, update Candidate State and prepare my Daily Project Report.
```
