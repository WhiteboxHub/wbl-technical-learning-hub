# EV Track — EV Customer Call Center Use Case

- **Week 4 RAG Study Guide:** `RAG EV-Customer Call Center UseCase (90p)` *(referenced in Week 4 Overview; full PDF is supplied separately by your Whitebox instructor)*
- **Week 5 Agentic Study Guide (bridge):** `EV Customer Care Agentic AI 2.0 (86p)`
- **Starter Data:** `data/tracks/ev/documents.json` & `data/tracks/ev/eval_cases.json`
- **Default Tenant IDs in Starter Data:** `tenant-ev-north`, `tenant-ev-south`

> **Source Discipline Note:** Because the `RAG EV-Customer Call Center UseCase (90p)` PDF is not bundled directly inside this starter repo, use your cohort's official PDF for exact schema/entity extensions and **do not** invent undisclosed customer policies. The synthetic corpus in `data/tracks/ev/` provides safe, runnable starter data covering all five Week 4 milestones.

## 1. Starter Domain Corpus Scenarios (`data/tracks/ev/`)
1. **Battery Warranty & State-of-Health (SoH):** 8-year / 100,000-mile warranty eligibility, SoH threshold rules, and thermal-runaway exclusions (`ev-warranty-policy`).
2. **DC Fast Charging Preconditioning:** Navigation-triggered battery pre-heating targets and cold-weather SoC charging curves (`ev-fast-charge-guide`).
3. **Fleet Telemetry Fault Codes:** Exact DTC code lookup (`BMS_u029`, `BMS_f104`) paired with customer contact escalation (`ev-fleet-telemetry`).
4. **Partner Rebate Schedules (Multi-Tenant Isolation):** Partner/regional rebate rules isolated across `tenant-ev-north` and `tenant-ev-south` (`ev-north-rebate`, `ev-south-rebate`).

## 2. Milestone Mapping in This Repository
- **M1 (Ingestion & Index):** Ingest EV warranty, charging, telemetry, and rebate documents with `tenant_id`, `doc_type`, and fault-code metadata.
- **M2 (Retrieval Quality):** Verify hybrid retrieval pairs exact DTC fault codes (BM25) with semantic warranty/charging concepts (dense similarity + rerank), and enforces strict `tenant-ev-north` vs `tenant-ev-south` isolation.
- **M3 (Grounded Generation):** Redact synthetic customer PII before prompt assembly/logs, require `[doc_id]` citations, and abstain when warranty/rebate evidence is missing.
- **M4 (Service, Observability, Scale):** Track retrieval/generation latency, cache hit speedup, and structured telemetry traces.
- **M5 (Evaluation & Deployment):** Pass `/evaluate/ev` and containerized FastAPI smoke checks cleanly.
