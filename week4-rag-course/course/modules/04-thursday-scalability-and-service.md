# Day 4 (Thursday) — Scalability + Cost + Milestone 4: Service, Observability, Scale

**Reference stack:** `rag_app/cache.py`, `rag_app/config.py`, `rag_app/main.py`, `demos/thu_demo*.py`.
**Slides / prep:** No dedicated scalability presentation is identified in the source guide; generate topic material and teach from the demos.

---

## PART A — AM Instructor Clinic: Scalability + Cost (2 hours)

**Story anchor:** *"The bridge and its toll: built for the traffic you have, priced for the traffic you want."*

### Objectives
By the end of the morning clinic, candidates can switch cache on and observe latency/cost changes, compare two model tiers on the same query, and find the project's first bottleneck from traces.

### Topics & 5A Teachable Material
1. **Scaling retrieval: indexing, caching and read paths**
   - *Plain-language:* Retrieval and generation scale differently. Retrieval scales with index structure, metadata pre-filtering (tenant first), and query/embedding caching.
   - *Worked enterprise RAG example:* `RagCache` keys responses by `(question, tenant_id, user_role, track, mode, rerank, model_tier, index_version, prompt_version)` so repeated tenant-safe queries return in `<1 ms` at `$0` generation cost.
   - *Common misconception:* Caching by `question` alone—causing cross-tenant data leaks or stale answers after an index update.
   - *5-minute exercise:* List every field that must be part of your cache key so cache hits never violate tenant isolation or staleness.
2. **Scaling generation: model choice, batching and streaming**
   - *Plain-language:* Generation is usually the slowest and costliest span. Scaling it means choosing the right model tier, streaming tokens for perceived latency, and batching offline jobs.
   - *Worked enterprise RAG example:* Switching `standard` (`42 ms` base, `$0.003/1k in`) to `fast` (`14 ms` base, `$0.0005/1k in`) slashes both cost and generation latency (`thu_demo2_cost_lever_cache_tier.py`).
   - *Common misconception:* Always picking the cheapest model without checking if groundedness or citation quality drops.
   - *5-minute exercise:* Compare `standard` vs `fast` on one complex multi-part query in your track.
3. **Cost levers: model tiering, caching, chunk/context discipline**
   - *Plain-language:* The three fastest cost levers are (1) route simple queries to a smaller model tier, (2) cache frequent tenant-scoped answers, and (3) trim `top_k` / chunk size so you don't pay to send irrelevant context.
   - *Worked enterprise RAG example:* `ModelTierConfig.max_context_chunks` caps context at 3 chunks on `fast` vs 4 on `standard`, cutting input tokens alongside per-token price.
   - *Common misconception:* Stuffing `top_k=20` chunks into every prompt "just in case."
   - *5-minute exercise:* Estimate token reduction if you move from `top_k=8` (500-char chunks) to `top_k=3` (320-char chunks).
4. **Load thinking: what breaks first and how to know**
   - *Plain-language:* Adding web servers does not fix a bottleneck inside LLM rate limits, retrieval I/O, or database connections. Measure spans first to see what actually breaks first.
   - *Worked enterprise RAG example:* `thu_demo1_bottleneck_evidence.py` ranks `span_averages_ms` so candidates see `generate` dominating latency before optimizing the wrong layer.
   - *Common misconception:* Scaling FastAPI replicas when the real bottleneck is upstream LLM latency or uncached generation.
   - *5-minute exercise:* Given `retrieve=2ms` and `generate=42ms`, explain why doubling retrieval speed only improves total latency by `~2%`.
5. **Capacity honesty: design for stated load**
   - *Plain-language:* Capacity planning is honest only when you state measurable workload assumptions: concurrency, requests/second (RPS), target p95 latency, and resource/cost limits.
   - *Worked enterprise RAG example:* `thu_demo3_capacity_honesty.py` uses Little's Law (`max_rps = (1000 / latency_ms) * concurrency`) to show `50 req/s` is healthy (`3.3x` headroom) while `150 req/s` at `65 ms` is overloaded (`0.82x` headroom).
   - *Common misconception:* Saying *"our API handles high traffic"* without stating RPS, concurrency, or p95 latency targets.
   - *5-minute exercise:* Write a 3-line capacity statement for your track (target RPS, concurrency, p95 target, daily cost).

### 5B Instructor Explanation Guide
- **Exact opening words:** *"The bridge and its toll: built for the traffic you have, priced for the traffic you want. You don't build a six-lane suspension bridge for ten cars—and you don't open a toll road without knowing what breaks first when traffic triples."*
- **Metaphor:** A bridge has lanes (concurrency), toll booths (rate limits/generation), and an E-ZPass fast lane (cache). Adding more asphalt before the toll booth doesn't speed up the toll booth.
- **Question before answer:** *"If our RAG API gets slow under load, will adding more API server containers fix it?"*
  - *Likely wrong answer:* *"Yes, horizontal scaling always increases throughput."*
  - *Supportive correction:* *"Only if the API server CPU was the bottleneck! If generation, database I/O, or upstream rate limits are the bottleneck, more API replicas just send more requests into the same traffic jam."*
- **Two likely confusion points & how to handle them:**
  1. *Cache safety:* Candidates forget `tenant_id` or `index_version` in cache keys. Walk `RagCache.make_key()` line by line.
  2. *Cheapest = best:* Candidates switch everything to `fast` tier without re-running Tuesday's retrieval/citation checks.

---

### Beat 4.1 — Bottleneck Identification from Traces (Demo 1)
- **Say:**
  - Scale retrieval and generation separately: indexing, cache hit rate, and read paths vs. model tier, batching, and streaming.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.thu_demo1_bottleneck_evidence
  # Live variation (switch to fast model tier and watch span rank & p95 shift):
  uv run python -m demos.thu_demo1_bottleneck_evidence --variation
  ```
  **Point out:** Ranked span averages prove `generate` is bottleneck #1, `retrieve` #2, `guardrail` #3—from actual trace numbers, not guesses.
- **Ask:**
  - Q: Does adding servers solve every bottleneck? — A: No; identify whether the bottleneck is retrieval, generation, concurrency, network, storage, or rate limits.
- **Done when:** Candidates cite actual span millisecond numbers to name the top bottleneck.

### Beat 4.2 — Apply a Cost Lever & Measure Its Effect (Demo 2)
- **Say:**
  - Cost optimization must preserve required quality. Compare the same workload across cache/tier levers and measure both quality and cost.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.thu_demo2_cost_lever_cache_tier
  # Live variation (combine cache=ON with model_tier=fast):
  uv run python -m demos.thu_demo2_cost_lever_cache_tier --variation
  ```
  **Point out:** Baseline vs. cache-ON (`60%` hit rate here) vs. cache-ON + `fast` tier shows exact USD savings and latency drop.
- **Ask:**
  - Q: Why compare quality and cost for model tiers? — A: The cheapest model is not automatically suitable; choose the least costly tier that meets task quality needs.
- **Done when:** Candidates compute cost reduction percentage from observed workload totals.

### Beat 4.3 — Honest Capacity Plan in Numbers (Demo 3)
- **Say:**
  - Capacity starts with an honest workload: concurrency, request rate, latency objective, and resource assumptions.
- **Demo (run: agent):**
  ```bash
  uv run python -m demos.thu_demo3_capacity_honesty
  # Live variation (3x traffic spike with cold cache p95=65ms -> OVERLOADED):
  uv run python -m demos.thu_demo3_capacity_honesty --variation
  ```
  **Point out:** Steady-state `50 req/s` has `3.33x` headroom; `150 req/s` drops to `0.82x` (`OVERLOADED`), requiring scaling or caching.
- **Ask:**
  - Q: What makes capacity planning honest? — A: State measurable workload assumptions such as concurrency, requests/second, latency, and resource limits.
- **Done when:** Candidates state their project's designed load in numbers.

### AM Oral Exit Check
- **Q:** Does adding servers solve every bottleneck? — **A:** No; identify whether the bottleneck is retrieval, generation, concurrency, network, storage, or rate limits.
- **Q:** Why compare quality and cost for model tiers? — **A:** The cheapest model is not automatically suitable; choose the least costly tier that meets task quality needs.
- **Q:** What makes capacity planning honest? — **A:** State measurable workload assumptions such as concurrency, requests/second, latency, and resource limits.

**Tutor Agent Prompt to Assign:**
> `Tutor Agent: Today we covered Scalability + Cost. Teach it back using The bridge and its toll: built for the traffic you have, priced for the traffic you want.. Ask one question at a time and wait for my answer. If I am unclear, explain differently and ask me to try again. Do not complete my project task. End with my two weakest points and Updated Candidate State.`

---

## PART B — PM Project Lab: Milestone 4 — Service, Observability, Scale (2 hours)

**Project story:** *"The library opens to the public - with a front desk, a logbook and a queue."*

### Milestone Goal
The RAG system is served as an API, traced end to end, with cost and caching work from the AM clinics applied.

### Build Checklist
- [ ] Expose the complete RAG path through the project API (`/query`, `/ingest`, `/traces`, `/metrics`).
- [ ] Instrument request-level traces across retrieval and generation.
- [ ] Apply a caching or cost lever and measure its effect.
- [ ] Use evidence to identify the first bottleneck.

### Instructor Checkpoint & Evidence Deliverables
- **Checkpoint:** Instructor selects **a bad answer at random** and asks the team to **explain it from the trace, live**.
- **Evidence to save:**
  - [ ] API serving the full RAG path
  - [ ] Trace of one diagnosed bad answer
  - [ ] Cost/scale lever and its measurement

### Evening Agent Prompts (Milestone 4)
- **Project Mentor Agent:** `Project Mentor Agent: My milestone is Milestone 4 - Service, Observability, Scale. Goal: The RAG system is served as an API, traced end to end, with cost and caching work from the AM clinics applied. Review my plan, challenge my weakest assumption and check deliverables. Coach me; do not build it for me.`
- **Practice Agent:** `Practice Agent: Turn Milestone 4 - Service, Observability, Scale into one-at-a-time hands-on tasks. Tell me what to do, what done looks like and what evidence to show. Check evidence before the next task.`
- **Coding Agent:** `Coding Agent: Review my own code for Milestone 4 - Service, Observability, Scale. Check runtime, correctness and edge cases, readability and production shape. Use question -> hint -> outline -> code. I must explain every line.`
- **Quiz & Assessment Agent:** `Quiz Agent: Quiz me one question at a time as in a client review on Milestone 4 - Service, Observability, Scale. Do not reveal answers until the end. Identify weak areas, update Candidate State and prepare my Daily Project Report.`
