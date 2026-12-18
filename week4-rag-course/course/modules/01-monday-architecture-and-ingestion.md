# Day 1 (Monday) — AI Architecture for the Project + Milestone 1: Ingestion and Index

**Reference stack:** `rag_app/` (`uv run pytest -q`, `demos/mon_demo*.py`).
**Slides / prep:** Use the website AI Engineering presentation where it covers the day and revisit the RAG presentation.

---

## PART A — AM Instructor Clinic: AI Architecture for the Project (2 hours)

**Story anchor:** *"The architect's blueprint day: nobody pours concrete before the drawings survive questions."*

### Objectives
By the end of the morning clinic, candidates can draw and defend the RAG architecture for their track, name each component's failure mode and system response, and record build-versus-buy decisions with reasons.

### Topics & 5A Teachable Material
1. **Production RAG architecture**
   - *Plain-language:* A RAG system is not "call an LLM with a PDF." It is a pipeline of separate components that turn raw documents into searchable evidence, pick the best evidence for a user's question, ask a model to answer using only that evidence, expose it via an API, and record what happened.
   - *Worked enterprise RAG example:* An EV fleet engineer asks about `BMS-412`. The serving API accepts the query, retrieval fetches the telemetry runbook chunk, generation writes a cited answer, and observability logs the trace ID and latency.
   - *Common misconception:* Treating the vector database and LLM as one black box; if the answer is wrong, nobody knows whether parsing, chunking, retrieval, or prompting failed.
   - *5-minute exercise:* Draw your track's Phase 1 system as five boxes and label the input and output of each box.
2. **Boundaries: ingest, retrieve, generate, serve, observe**
   - *Plain-language:* Each boundary has one job and one contract. `Ingest` prepares and indexes chunks offline/async; `Retrieve` enforces tenant scope and ranks evidence; `Generate` answers strictly from retrieved chunks; `Serve` handles HTTP, auth, and rate limits; `Observe` records traces, tokens, and costs across all four.
   - *Worked enterprise RAG example:* In `rag_app/`, `ingest.py`, `retrieve.py`, `generate.py`, `main.py`, and `observe.py` are separate modules so changing chunk size never forces rewriting the FastAPI routes.
   - *Common misconception:* Running document parsing and embedding inside the synchronous `/query` endpoint.
   - *5-minute exercise:* Name one change you can make behind the `Retrieve` boundary without touching `Serve`.
3. **Data flow and failure flow**
   - *Plain-language:* Happy paths are easy to sketch; production systems fail at boundaries. A complete blueprint draws what happens when a PDF fails to parse, an index is stale, retrieval returns zero chunks, or the model times out.
   - *Worked enterprise RAG example:* When retrieval returns nothing (`mon_demo2_empty_retrieval_failure.py`), the system returns `abstained=True` and logs a trace rather than letting the generator guess.
   - *Common misconception:* "If retrieval returns empty, just let the LLM answer from its training weights."
   - *5-minute exercise:* Write the exact HTTP/system response for three failures: corrupt source doc, empty retrieval, model timeout.
4. **Build-versus-buy decisions; architecture review**
   - *Plain-language:* Build-versus-buy is an engineering trade-off comparing control, security, cost, scale, operating burden, and changeability—never a permanent preference.
   - *Worked enterprise RAG example:* Choosing a local deterministic hybrid index for Week 4 (`InMemoryVectorIndex`) gives reproducible tests and zero external secret risk, with an explicit revisit trigger (`>100k chunks` or HA requirement).
   - *Common misconception:* Picking a managed vendor or custom framework without writing down *when* you would revisit the choice.
   - *5-minute exercise:* Record one build-vs-buy decision for your track with rationale and a concrete revisit trigger.

### 5B Instructor Explanation Guide
- **Exact opening words:** *"Today is the architect's blueprint day: nobody pours concrete before the drawings survive questions. Before we write a single line of ingestion code this afternoon, let's look at a working RAG answer and then trace every boundary that could break it."*
- **Metaphor:** A building blueprint separates plumbing, electrical, and foundation inspections so a leak doesn't require tearing down the roof.
- **Question before answer:** *"If retrieval returns zero chunks for a user's question, what should the generator do?"*
  - *Likely wrong answer:* *"Answer politely using its general knowledge and add a disclaimer."*
  - *Supportive correction:* *"That's tempting—it feels helpful—but in enterprise RAG, guessing without evidence is how hallucinations reach users. The honest response is: abstain and log it."*
- **Two likely confusion points & how to handle them:**
  1. *Ingest vs. Query time:* Candidates mix offline indexing with online retrieval. Draw a vertical dashed line between asynchronous `Ingest` and synchronous `Retrieve -> Generate`.
  2. *Build-vs-buy permanence:* Candidates think choosing a library locks them in forever. Emphasize writing a *revisit trigger* (corpus size, team size, compliance).

---

### Beat 1.1 — Reference RAG Architecture Walk-through (Demo 1)
- **Say:**
  - Show finished output first: a production RAG system is a set of responsibilities with explicit boundaries (`ingest -> retrieve -> generate -> serve -> observe`).
  - Ask candidates to predict which spans will appear and in what order before running.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.mon_demo1_architecture_walkthrough --track ev
  # Live variation (switch hybrid+rerank to bm25 without rerank):
  uv run python -m demos.mon_demo1_architecture_walkthrough --track ev --variation
  ```
  **Point out:** `Citations`, `Trace ID`, `Cost`, and ordered `Spans`. With `--variation`, `Serve` and `Generate` didn't change—only the `Retrieve` boundary changed.
- **Ask:**
  - Q: Why keep `ingest` separate from `serve`? — A: Ingestion parses/chunks/indexes documents asynchronously; serving handles low-latency user queries.
  - Q: Which boundary changed in the live variation? — A: Only `retrieve` (`hybrid` -> `bm25`, `rerank=False`).
- **Done when:** Candidates can name all 5 boundaries and explain what changed in the variation.

### Beat 1.2 — Failure-Flow Trace: Retrieval Returns Nothing (Demo 2)
- **Say:**
  - Draw the failure path as carefully as the happy path: parse failure, stale index, empty retrieval, model timeout, API failure.
  - Ask candidates to predict what happens when an out-of-scope question hits the index.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.mon_demo2_empty_retrieval_failure --track ev
  # Live variation (lowering min_retrieval_score to 0.01 lets weak noise through):
  uv run python -m demos.mon_demo2_empty_retrieval_failure --track ev --variation
  ```
  **Point out:** At `min_retrieval_score=0.15`, retrieval returns nothing, `abstained=True`, and the trace logs `abstained` cleanly. Lowering the threshold too far risks weak noise.
- **Ask:**
  - Q: Retrieval returns nothing. What happens? — A: Abstain and log it; never let the generator improvise over an empty evidence base.
  - Q: Why draw the failure flow? — A: Systems fail at boundaries; the failure flow proves the design anticipated component failures.
- **Done when:** Candidates explain abstention as a deliberate safety boundary rather than a bug.

### Beat 1.3 — Live Architecture Review of a Blueprint (Demo 3)
- **Say:**
  - Build-versus-buy is a recorded decision, not a preference. Compare control, security, cost, scale, operating burden, and changeability.
  - Ask candidates what a reviewer looks for in a volunteer team's blueprint before Milestone 1 starts.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.mon_demo3_blueprint_review
  # Live variation (incomplete blueprint missing observe/serve, failure flows, revisit trigger):
  uv run python -m demos.mon_demo3_blueprint_review --variation
  ```
  **Point out:** A blueprint fails review when failure flows say "ask LLM to try its best" or build-vs-buy lacks a rationale and revisit trigger.
- **Ask:**
  - Q: Why record build-versus-buy reasons? — A: The decision can be revisited when prices, scale, or requirements change.
- **Done when:** Each team names one design decision, one risk, and the evidence they will create in PM.

### AM Oral Exit Check
- **Q:** Why draw the failure flow? — **A:** Systems fail at boundaries; the failure flow proves the design anticipated component failures.
- **Q:** Retrieval returns nothing. What happens? — **A:** Abstain and log it; never let the generator improvise over an empty evidence base.
- **Q:** Why record build-versus-buy reasons? — **A:** The decision can be revisited when prices, scale, or requirements change.

**Tutor Agent Prompt to Assign:**
> `Tutor Agent: Today we covered AI Architecture for the Project. Teach it back using The architect's blueprint day: nobody pours concrete before the drawings survive questions.. Ask one question at a time and wait for my answer. If I am unclear, explain differently and ask me to try again. Do not complete my project task. End with my two weakest points and Updated Candidate State.`

---

## PART B — PM Project Lab: Milestone 1 — Ingestion and Index (2 hours)

**Project story:** *"The library is built before anyone is allowed to ask it a question."*

### Milestone Goal
A working ingestion pipeline: parse, chunk, embed, and index track documents, with metadata and access rules attached.

### Suggested PM Facilitation
- `0:00–0:15` Connect AM clinic to Milestone 1; state goal and show expected evidence.
- `0:15–0:35` Candidate plan review; challenge the weakest assumption and ask how completion will be proved.
- `0:35–1:35` Candidate build time; inspect work, ask questions, record blockers. Do not write candidate code.
- `1:35–1:55` Checkpoint; require live demonstration and inspect artefacts. Record only what was demonstrated.
- `1:55–2:00` Candidate updates `.candidate-state.md` and sends Daily Project Report.

### Build Checklist
- [ ] Map the track's Phase One system onto the AM blueprint (`ingest -> retrieve -> generate -> serve -> observe`).
- [ ] Build `parse -> chunk -> embed -> index`.
- [ ] Attach metadata and `tenant_id` / `access_role` fields at ingestion.
- [ ] Run initial retrieval smoke tests and log results.

### Instructor Checkpoint & Evidence Deliverables
- **Checkpoint:** Instructor inspects the index and **three live retrievals per team**; candidate defends chunking strategy (`size`, `overlap`, rationale).
- **Evidence to save:**
  - [ ] End-to-end ingestion pipeline
  - [ ] Chunking decision note: size, overlap, rationale
  - [ ] Smoke-test retrieval log

### Evening Agent Prompts (Milestone 1)
- **Project Mentor Agent:** `Project Mentor Agent: My milestone is Milestone 1 - Ingestion and Index. Goal: A working ingestion pipeline: parse, chunk, embed and index track documents, with metadata and access rules attached. Review my plan, challenge my weakest assumption and check deliverables. Coach me; do not build it for me.`
- **Practice Agent:** `Practice Agent: Turn Milestone 1 - Ingestion and Index into one-at-a-time hands-on tasks. Tell me what to do, what done looks like and what evidence to show. Check evidence before the next task.`
- **Coding Agent:** `Coding Agent: Review my own code for Milestone 1 - Ingestion and Index. Check runtime, correctness and edge cases, readability and production shape. Use question -> hint -> outline -> code. I must explain every line.`
- **Quiz & Assessment Agent:** `Quiz Agent: Quiz me one question at a time as in a client review on Milestone 1 - Ingestion and Index. Do not reveal answers until the end. Identify weak areas, update Candidate State and prepare my Daily Project Report.`
