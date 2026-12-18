# Day 5 (Friday) — End-to-End Deployment + Milestone 5: Evaluation and Deployment

**Reference stack:** `scripts/deploy.py`, `rag_app/evaluate.py`, `docker-compose.yml`, `demos/fri_demo*.py`.
**Slides / prep:** Use the website MLOps presentation, applied to the project deployment.

---

## PART A — AM Instructor Clinic: End-to-End Deployment (2 hours)

**Story anchor:** *"Opening day: the system leaves the workshop and opens its doors, with a way back if the day goes wrong."*

### Objectives
By the end of the morning clinic, candidates can deploy the project to staging, intentionally fail an evaluation gate, and execute and time a rollback.

### Topics & 5A Teachable Material
1. **Deployment topology: services, data and secrets**
   - *Plain-language:* A deployment topology names every running service, where indexes/data live, how secrets are injected at runtime (never baked into images or git), and which ports/networks are exposed.
   - *Worked enterprise RAG example:* `docker-compose.yml` separates `rag-api` (`:8010`) and `rag-staging` (`:8011`), injecting version env vars (`RAG_CODE_VERSION`, `RAG_MODEL_TIER`, `RAG_PROMPT_VERSION`, `RAG_INDEX_VERSION`) cleanly.
   - *Common misconception:* Treating "it runs on my laptop with `uvicorn`" as a complete deployment topology.
   - *5-minute exercise:* List the 4 versioned artefacts in your release manifest (code, model, prompt, index).
2. **CI/CD for AI: tests, evaluation gates and staged rollout**
   - *Plain-language:* Conventional unit tests verify code syntax and HTTP status codes; an **evaluation gate** verifies AI behaviour (citation rate, abstention accuracy, guardrail block accuracy) before a release is promoted.
   - *Worked enterprise RAG example:* `scripts/deploy.py` runs `evaluate_end_to_end()` during deploy; if `gate_passed` is `False`, it returns `BLOCKED_BY_EVAL_GATE` (`fri_demo2_eval_gate.py --variation`).
   - *Common misconception:* Assuming `pytest` HTTP 200 checks guarantee answer quality didn't regress after a prompt edit.
   - *5-minute exercise:* Name one change that passes all unit tests yet breaks AI answer quality.
3. **Dev, staging and production discipline**
   - *Plain-language:* Staging rehearses deployment, config, and smoke/eval checks in an environment mirroring production so production is never the first attempt.
   - *Worked enterprise RAG example:* Deploying first with `--env staging` in `fri_demo1_deploy_clean_env.py` validates the manifest and eval gate before touching `prod`.
   - *Common misconception:* Editing prompts or chunk sizes directly in production.
   - *5-minute exercise:* Write the 3-step promotion order from local dev -> staging -> production for your track.
4. **Rollback for code, model, prompts and indexes**
   - *Plain-language:* In an AI system, a bad change can come from code, model version, prompt template, OR document index. Rollback must restore all four together—and be rehearsed and timed before launch.
   - *Worked enterprise RAG example:* `run_rollback()` in `scripts/deploy.py` restores the prior release's `code_version`, `model_tier`, `prompt_version`, `index_version`, and `min_retrieval_score`, re-runs the eval suite, and prints `elapsed_ms`.
   - *Common misconception:* `git revert` on application code alone when the regression came from a bad prompt or re-indexed corpus.
   - *5-minute exercise:* Explain what breaks if you roll back code to `v1.2` while leaving an incompatible `v2` index active.
5. **Honest go-live checklist**
   - *Plain-language:* Before opening the doors, verify what is actually tested and proven—never invent pass percentages or hide open risks.
   - *Worked enterprise RAG example:* Every release record in `deployments/release_state.json` stores exact measured `citation_rate`, `abstention_accuracy`, and `guardrail_accuracy`.
   - *Common misconception:* Writing `"99% accurate"` on a slide without a fixed, unedited evaluation run behind it.
   - *5-minute exercise:* Draft your 5-item go-live checklist for this afternoon's Exit Gate.

### 5B Instructor Explanation Guide
- **Exact opening words:** *"Opening day: the system leaves the workshop and opens its doors, with a way back if the day goes wrong. Passing unit tests isn't enough for AI—and rolling back code alone isn't enough if a bad prompt or index caused the outage."*
- **Metaphor:** Opening a theater show: dress rehearsal (staging) catches missing props before opening night (production), and the stage manager knows exact cues to drop the curtain (rollback) if lighting fails.
- **Question before answer:** *"Our CI pipeline passed all unit tests. Why do we still need an evaluation gate before deploying?"*
  - *Likely wrong answer:* *"To make sure the server starts up fast enough."*
  - *Supportive correction:* *"Startup checks catch crashes, but code tests can pass 100% while a prompt edit ruins citation grounding or abstention. The evaluation gate measures AI behaviour before release."*
- **Two likely confusion points & how to handle them:**
  1. *Code-only rollback:* Candidates only think about `git revert`. Show all 4 fields in `restored_release` during `fri_demo3_rollback.py`.
  2. *Editing eval questions after seeing failures:* Warn explicitly: never tune the exam questions to game a metric; record honest results.

---

### Beat 5.1 — Deploy End to End to a Clean Environment (Demo 1)
- **Say:**
  - Deployment topology identifies services, data stores, and secret boundaries. Keep dev, staging, and production distinct.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.fri_demo1_deploy_clean_env
  # Live variation (deploy v1.3.0 with prompt-grounded-v3):
  uv run python -m demos.fri_demo1_deploy_clean_env --variation
  ```
  **Point out:** Clean release manifest logs `code_version`, `model_tier`, `prompt_version`, `index_version`, and measured `eval_summary`.
- **Ask:**
  - Q: How does staging help? — A: It rehearses deployment until predictable; production should not be the first attempt.
- **Done when:** Candidates list all four versioned components of a RAG deployment.

### Beat 5.2 — Wire an Evaluation Gate into Deployment (Demo 2)
- **Say:**
  - An AI CI/CD pipeline tests code AND AI behaviour. Evaluation gates block a release even when conventional tests pass.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.fri_demo2_eval_gate
  # Live variation (bad config regression fails eval gate and blocks promotion):
  uv run python -m demos.fri_demo2_eval_gate --variation
  ```
  **Point out:** Baseline promotes (`DEPLOYED`); `--variation` (`min_score=0.95`) fails citation recall and returns `BLOCKED_BY_EVAL_GATE` before touching active state.
- **Ask:**
  - Q: Why an evaluation gate in CI/CD? — A: Code tests can pass while answer quality regresses; the gate measures AI behaviour before release.
- **Done when:** Candidates show an intentional gate failure blocking a bad release.

### Beat 5.3 — Execute and Time a Rollback (Demo 3)
- **Say:**
  - Rollback must include versioned code, model, prompt, and index artefacts where relevant. Rehearse and time recovery.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.fri_demo3_rollback
  # Live variation (rollback from fast-tier rc1 back to standard baseline):
  uv run python -m demos.fri_demo3_rollback --variation
  ```
  **Point out:** `elapsed_ms`, `rolled_from`, `restored_release` (all 4 version fields restored), and `post_rollback_eval_passed: true`.
- **Ask:**
  - Q: What must rollback cover? — A: Code, model version, prompts, and index; any can introduce a bad change.
- **Done when:** Candidates execute and time a rollback end to end.

### AM Oral Exit Check
- **Q:** Why an evaluation gate in CI/CD? — **A:** Code tests can pass while answer quality regresses; the gate measures AI behaviour before release.
- **Q:** What must rollback cover? — **A:** Code, model version, prompts, and index; any can introduce a bad change.
- **Q:** How does staging help? — **A:** It rehearses deployment until predictable; production should not be the first attempt.

**Tutor Agent Prompt to Assign:**
> `Tutor Agent: Today we covered End-to-End Deployment. Teach it back using Opening day: the system leaves the workshop and opens its doors, with a way back if the day goes wrong.. Ask one question at a time and wait for my answer. If I am unclear, explain differently and ask me to try again. Do not complete my project task. End with my two weakest points and Updated Candidate State.`

---

## PART B — PM Project Lab: Milestone 5 — Evaluation and Deployment (2 hours)

**Project story:** *"The exam board sits, then the doors open."*

### Milestone Goal
A measured system is deployed: evaluation suite run, results recorded, deployment and rollback demonstrated.

### Build Checklist
- [ ] Assemble an evaluation set for retrieval and answer quality (`eval_cases.json`).
- [ ] Run the suite and record results **without editing questions afterwards**.
- [ ] Deploy end to end and demonstrate timed rollback.
- [ ] Prepare the five-minute system story for the extended demo.

### Instructor Checkpoint & Evidence Deliverables
- **Checkpoint:** Instructor **signs the evaluation record**, **watches rollback**, and **questions the demo run-through**.
- **Evidence to save:**
  - [ ] Evaluation results record
  - [ ] Deployed system with rollback demonstrated
  - [ ] Five-minute demo script

### Evening / Pre-Gate Agent Prompts (Milestone 5)
- **Project Mentor Agent:** `Project Mentor Agent: My milestone is Milestone 5 - Evaluation and Deployment. Goal: A measured system is deployed: evaluation suite run, results recorded, deployment and rollback demonstrated. Review my plan, challenge my weakest assumption and check deliverables. Coach me; do not build it for me.`
- **Practice Agent:** `Practice Agent: Turn Milestone 5 - Evaluation and Deployment into one-at-a-time hands-on tasks. Tell me what to do, what done looks like and what evidence to show. Check evidence before the next task.`
- **Coding Agent:** `Coding Agent: Review my own code for Milestone 5 - Evaluation and Deployment. Check runtime, correctness and edge cases, readability and production shape. Use question -> hint -> outline -> code. I must explain every line.`
- **Quiz & Assessment Agent:** `Quiz Agent: Quiz me one question at a time as in a client review on Milestone 5 - Evaluation and Deployment. Do not reveal answers until the end. Identify weak areas, update Candidate State and prepare my Daily Project Report.`
