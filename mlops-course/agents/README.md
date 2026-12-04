# Universal AI Agent Setup (Works on Any AI Platform)

Whether you use **ChatGPT (OpenAI)**, **Grok**, **Claude**, **Antigravity**, **Muse**, **Instinct**, or any other AI chat, you can set up the exact same **4 learning agents** in ~15 minutes.

## The 3-Part Architecture
1. **Master Prompt (`master-prompts/01..04.md`):** The agent's exact job description. Copy it **in full**—never summarize it.
2. **Platform Wrapper:** Where you paste the master prompt:
   - **ChatGPT (OpenAI):** Create 4 Projects (`WBL MLOps - Tutor`, `WBL MLOps - Practice`, `WBL MLOps - Coding`, `WBL MLOps - Quiz`) or 4 Custom GPTs → paste the full master prompt into **Instructions** → attach `candidate-state.md` and `docs/student-guide.md`.
   - **Claude:** Create 4 Projects with the same names → paste into **Project instructions** → upload `candidate-state.md` and `docs/student-guide.md` to Project knowledge.
   - **Grok:** Create 4 Workspaces / Custom Personas (or use the Universal Fallback below) → paste the full master prompt as system instructions.
   - **Antigravity / Muse:** Keep `candidate-state.md` in your `mlops-course/` workspace and paste each master prompt as a separate agent/rule (`WBL MLOps - Tutor`, etc.).
   - **Universal Fallback (works in ANY AI chat):**
     1. Open a fresh chat.
     2. Paste the agent's **full master prompt** as Message 1 + `"Confirm you understand your role in one line, then wait for my Candidate State."`
     3. Paste your `candidate-state.md` as Message 2.
     4. Send the matching starter line from `prompts-bank/candidate-prompts.md`.
3. **Candidate State (`candidate-state-template.md`):** Your portable memory file. Keep **one** `candidate-state.md` on your laptop. Every session ends with an `UPDATED CANDIDATE STATE` block—copy it over your file so the next agent (even on a different platform!) picks up right where you left off.

## The Golden Rule: Keep the 4 Agents Separate
- **Tutor Agent:** Explains with stories & metaphors until you can explain it back.
- **Practice Agent:** Sets hands-on tasks & real-world scenarios, checks your terminal/file evidence.
- **Coding Agent:** Reviews your Python/DVC/FastAPI code and coaches debugging via the **Hint Ladder** (never writes your submission).
- **Quiz & Assessment Agent:** Tests you closed-book (one question at a time), scores at the end, and generates your **Daily Report**.
