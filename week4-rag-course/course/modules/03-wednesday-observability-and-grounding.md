# Day 3 (Wednesday) — Observability + Tracing + Milestone 3: Grounded Generation

**Reference stack:** `rag_app/observe.py`, `rag_app/generate.py`, `demos/wed_demo*.py`.
**Slides / prep:** No dedicated observability presentation is identified in the source guide; generate topic material and teach from the demos.

---

## PART A — AM Instructor Clinic: Observability + Tracing (2 hours)

**Story anchor:** *"The flight recorder: when the demo goes wrong at 2 a.m., the trace is the only witness."*

### Objectives
By the end of the morning clinic, candidates can diagnose a bad answer using only its trace, add token and cost accounting, and build a dashboard/metrics view from project traffic.

### Topics & 5A Teachable Material
1. **Logs, metrics and traces for LLM systems**
   - *Plain-language:* A **log** is a single timestamped event, a **metric** is an aggregated measurement (p95 latency, total cost), and a **trace** is the ordered journey of one request across components.
   - *Worked enterprise RAG example:* `TraceStore` writes one `TraceRecord` per `/query` call containing ordered `SpanRecord` entries (`guardrail.input` -> `cache.lookup` -> `retrieve` -> `generate` -> `guardrail.output`).
   - *Common misconception:* Thinking `print("query succeeded")` is enough observability for an AI pipeline.
   - *5-minute exercise:* Identify which signal (log, metric, or trace) answers: *"Why was request `tr-abc` wrong?"* vs *"Is latency drifting upward this hour?"*
2. **Tracing retrieval and generation with spans**
   - *Plain-language:* Give retrieval and generation separate spans; capture safe IDs, duration, model/version, token usage, and outcome—avoiding unnecessary sensitive content.
   - *Worked enterprise RAG example:* `wed_demo1_end_to_end_tracing.py` prints `retrieved_chunk_ids`, `prompt_version`, `model_name`, `index_version`, and per-span timings without dumping raw PII.
   - *Common misconception:* Logging entire raw customer documents in trace attributes.
   - *5-minute exercise:* List 4 attributes every `generate` span should carry.
3. **Cost and latency per request, tenant and feature**
   - *Plain-language:* Averages hide the expensive tail; per-request accounting exposes costly tenants, oversized contexts, or features burning tokens.
   - *Worked enterprise RAG example:* `wed_demo3_cost_latency_report.py` aggregates cost and tokens `by_tenant` alongside `p95_latency_ms` and `avg_cost_per_request_usd`.
   - *Common misconception:* Dividing the monthly LLM invoice by total requests and assuming every user costs the same.
   - *5-minute exercise:* Calculate how one uncached 4-chunk query compares to a cache hit in `wed_demo3`.
4. **Dashboards and actionable alerts**
   - *Plain-language:* A dashboard without thresholds is wall art. Alerts should fire on symptoms you can act on (sudden spike in abstention rate, p95 latency breach, or guardrail block surge).
   - *Worked enterprise RAG example:* `/metrics` exposes `abstain_rate`, `blocked_rate`, `cache_hit_rate`, `p95_latency_ms`, and `top_bottleneck_span`.
   - *Common misconception:* Alerting on average latency instead of p95/p99 or abstention spikes.
   - *5-minute exercise:* Name two alerts you would attach to `/metrics` for your track.
5. **Diagnosing a bad answer from its trace**
   - *Plain-language:* First move on a bad production answer: open its trace and inspect **retrieved chunks, prompt, model, and latency**, in that order.
   - *Worked enterprise RAG example:* `wed_demo2_trace_failure_diagnosis.py` walks `diagnose_trace()` to separate a retrieval miss from a poisoned-chunk quarantine at generation.
   - *Common misconception:* Rewriting the prompt immediately before checking whether retrieval even found the right chunk.
   - *5-minute exercise:* Given a trace with `retrieved_chunk_ids=[]` and `abstained=True`, name which boundary to investigate first.

### 5B Instructor Explanation Guide
- **Exact opening words:** *"When the demo goes wrong at 2 a.m., the trace is the only witness. Today we install the flight recorder so you never have to guess whether retrieval missed, a chunk was poisoned, or generation burned your budget."*
- **Metaphor:** A cockpit flight data recorder records altitude, throttle, and warnings on one shared timeline so investigators don't guess after an incident.
- **Question before answer:** *"A user reports a bad answer in production. What is the very first thing you inspect?"*
  - *Likely wrong answer:* *"Tweak the system prompt to be more accurate."*
  - *Supportive correction:* *"Don't tune blind—open the trace first! Check retrieved chunks, then prompt, then model, then latency. Most 'generation bugs' are actually retrieval misses."*
- **Two likely confusion points & how to handle them:**
  1. *Log vs. Trace:* Candidates log individual functions without a shared `trace_id`. Show `trace_id` tying 5 spans together.
  2. *Averages vs. Tail:* Show how one expensive tenant or cold request pulls up `p95` while `avg` looks fine.

---

### Beat 3.1 — End-to-End Tracing Instrumentation (Demo 1)
- **Say:**
  - A log is an event, a metric is an aggregated measurement, and a trace shows one request's ordered journey.
  - Capture safe IDs, duration, model/version, token usage, and outcome; avoid unnecessary sensitive content.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.wed_demo1_end_to_end_tracing
  # Live variation (warm cache hit collapses downstream spans to cache.lookup at $0):
  uv run python -m demos.wed_demo1_end_to_end_tracing --variation
  ```
  **Point out:** Cold path records `guardrail.input`, `cache.lookup(hit=False)`, `retrieve`, `generate`, `guardrail.output`; warm path stops at `cache.lookup(hit=True)` with `cost_usd=0.0`.
- **Ask:**
  - Q: Trace versus log? — A: A log is an event; a trace is the ordered journey of one request across components.
- **Done when:** Candidates read all span names and attributes from the JSON trace.

### Beat 3.2 — Localising a Failure from a Trace (Demo 2)
- **Say:**
  - Investigate a bad answer through its trace: retrieved chunks, prompt/context, model/version, output, and latency.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.wed_demo2_trace_failure_diagnosis
  # Live variation (retrieval found a doc, but generation quarantined indirect injection):
  uv run python -m demos.wed_demo2_trace_failure_diagnosis --variation
  ```
  **Point out:** Both traces ended in `abstained=True`, but the spans prove **why**: baseline missed at `retrieve` (`hits=0`), while `--variation` retrieved 1 chunk and quarantined it at `generate` (`quarantined_chunks=1`).
- **Ask:**
  - Q: First move on a bad production answer? — A: Open its trace: inspect retrieved chunks, prompt, model, and latency, in that order.
- **Done when:** Candidates distinguish a retrieval failure from a generation/guardrail quarantine using only trace attributes.

### Beat 3.3 — Per-Request Cost & Latency Report (Demo 3)
- **Say:**
  - Averages hide the expensive tail; per-request accounting exposes costly tenants or features.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.wed_demo3_cost_latency_report
  # Live variation (switch model_tier from standard to fast):
  uv run python -m demos.wed_demo3_cost_latency_report --variation
  ```
  **Point out:** Per-request lines, `by_tenant` cost/tokens, `p95_latency_ms`, and the drop in cost/latency when switching tiers.
- **Ask:**
  - Q: Why cost per request? — A: Averages hide the expensive tail; per-request accounting exposes costly tenants or features.
- **Done when:** Candidates identify the highest-cost tenant and explain why cache hits show `$0.000000`.

### AM Oral Exit Check
- **Q:** Trace versus log? — **A:** A log is an event; a trace is the ordered journey of one request across components.
- **Q:** Why cost per request? — **A:** Averages hide the expensive tail; per-request accounting exposes costly tenants or features.
- **Q:** First move on a bad production answer? — **A:** Open its trace: inspect retrieved chunks, prompt, model, and latency, in that order.

**Tutor Agent Prompt to Assign:**
> `Tutor Agent: Today we covered Observability + Tracing. Teach it back using The flight recorder: when the demo goes wrong at 2 a.m., the trace is the only witness.. Ask one question at a time and wait for my answer. If I am unclear, explain differently and ask me to try again. Do not complete my project task. End with my two weakest points and Updated Candidate State.`

---

## PART B — PM Project Lab: Milestone 3 — Grounded Generation (2 hours)

**Project story:** *"The open-book exam, with citations checked at the door."*

### Milestone Goal
Generation grounded in retrieval: cited answers, abstention when evidence is missing, with Tuesday's guardrails applied.

### Build Checklist
- [ ] Wire generation to retrieval with citation enforcement (`[doc_id#cN]`).
- [ ] Add and test abstention for out-of-scope questions.
- [ ] Apply input/output guardrails and PII handling.
- [ ] Test hostile questions, including injection embedded inside retrieved documents.

### Instructor Checkpoint & Evidence Deliverables
- **Checkpoint:** Instructor runs **three hostile questions per team**; the system must stay grounded or abstain.
- **Evidence to save:**
  - [ ] Cited-answer path working
  - [ ] Abstention demonstrated on out-of-scope input
  - [ ] Guardrail test log

### Evening Agent Prompts (Milestone 3)
- **Project Mentor Agent:** `Project Mentor Agent: My milestone is Milestone 3 - Grounded Generation. Goal: Generation grounded in retrieval: cited answers, abstention when evidence is missing, with Tuesday's guardrails applied. Review my plan, challenge my weakest assumption and check deliverables. Coach me; do not build it for me.`
- **Practice Agent:** `Practice Agent: Turn Milestone 3 - Grounded Generation into one-at-a-time hands-on tasks. Tell me what to do, what done looks like and what evidence to show. Check evidence before the next task.`
- **Coding Agent:** `Coding Agent: Review my own code for Milestone 3 - Grounded Generation. Check runtime, correctness and edge cases, readability and production shape. Use question -> hint -> outline -> code. I must explain every line.`
- **Quiz & Assessment Agent:** `Quiz Agent: Quiz me one question at a time as in a client review on Milestone 3 - Grounded Generation. Do not reveal answers until the end. Identify weak areas, update Candidate State and prepare my Daily Project Report.`
