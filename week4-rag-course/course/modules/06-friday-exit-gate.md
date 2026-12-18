# Friday PM Extended Session — Week 4 Exit Gate

Demonstrate a working deployed RAG system on the selected track (**EV**, **Recruiting**, **Healthcare**, or **Enterprise Knowledge**). Tell the system story in **five minutes**, then answer questions about design choices and evidence.

> **Gate rule:** No invented numeric threshold or pass percentage—the gate is the **demonstrated outcome** and the **candidate's ability to explain it**.

## Exit-Gate Checklist (6 Required Demonstrations)
- [ ] **1. Walk through architecture and failure flow** (`ingest -> retrieve -> generate -> serve -> observe`, plus how empty retrieval / model timeout / parse failure behave).
- [ ] **2. Show retrieval measurements before and after tuning** (baseline vs. hybrid/rerank metrics on known-passage test set; top failure class and fix).
- [ ] **3. Demonstrate a cited answer and abstention when evidence is missing** (plus relevant PII/guardrail and tenant isolation evidence).
- [ ] **4. Diagnose one bad answer using its trace** (inspect retrieved chunks, prompt, model, latency in order).
- [ ] **5. Demonstrate deployment and rollback** (eval gate + timed recovery covering code, model, prompt, and index).
- [ ] **6. State cost per request and your first bottleneck** (from measured trace data and capacity assumptions).

## Suggested Five-Minute Demo Narrative
1. **Minute 1 — Problem & user:** Business problem, track, and system promise.
2. **Minute 2 — Architecture & retrieval:** Ingestion, chunking, retrieval boundaries, and before/after measurements.
3. **Minute 3 — Trust:** Cited answer, abstention when evidence is missing, PII/guardrails, and tenant isolation relevant to your track.
4. **Minute 4 — Operations:** Live trace diagnosis of a bad answer, cost per request, latency, and first bottleneck.
5. **Minute 5 — Release safety:** Deployment, evaluation gate, timed rollback, one honest limitation, and next improvement.

## Templates to Complete
- **Candidate:** Complete and send [Friday Weekly Rollup](../../docs/templates/friday-weekly-rollup.md) after the extended demo.
- **Instructor:** Complete [Instructor Observation Record](../../docs/templates/instructor-observation-record.md) during the session (record only what was demonstrated).

## Weekend
No classes on Saturday or Sunday and no weekend gate or submission deadline. Instructor reviews Daily Reports and Weekly Rollups and sends follow-up notes. Optional catch-up: Tutor re-explains, Practice gives extra tasks, Quiz retests weak areas.
