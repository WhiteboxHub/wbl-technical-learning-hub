# Recruiting Track — RAG TalentScreen Use Case

- **Week 4 RAG Study Guide:** `RAG TalentScreen Use Case (90p)`
- **Week 4 Reference Repository:** `https://github.com/WhiteboxHub/project-talentscreen-rag`
- **Week 5 Agentic Study Guide (bridge):** `Talent Management Agentic AI 2.0 (84p, LangGraph)` (`https://github.com/WhiteboxHub/classroom-recruiter-agentic-ai.git`)
- **Starter Data:** `data/tracks/recruiting/documents.json` & `data/tracks/recruiting/eval_cases.json`
- **Default Tenant IDs in Starter Data:** `tenant-rec-alpha`, `tenant-rec-beta`

## 1. Domain Problem & Knowledge Sources
TalentScreen supports recruiters and hiring managers with role-to-candidate matching, policy/compliance lookup, and interview guidance across six core document families:
1. **Candidate Resumes:** Summary, Skills, Work Experience, Education, Certifications, Projects
2. **Job Descriptions (JDs):** Mandatory skills, preferred skills, seniority level, role responsibilities
3. **Interview Guidelines:** Structured rubrics, evaluation scorecards, competency questions
4. **Hiring Policies:** Background checks, approval tiers, fairness/compliance rules
5. **Recruitment SOPs:** Pipeline SLAs, recruiter handoff workflows, candidate feedback steps
6. **Internal Knowledge Docs:** Role leveling guides, domain definitions, onboarding checklists

## 2. Production RAG Architecture (Study Guide Reference)
1. **Offline Ingestion Pipeline:**
   - Upload source documents to **Amazon S3** (source of truth), triggered via **AWS Lambda**.
   - Parse with **Docling** (structure-aware parsing across PDFs/DOCX, preserving sections like Skills/Experience vs boilerplate).
   - **Semantic Chunking + Overlap** with structured metadata extraction (`document_id`, `doc_type`, `candidate_name`, `skills`, `experience`, `education`, `job_role`, `timestamp`).
   - Generate dense embeddings with Sentence Transformers (`all-MiniLM-L6-v2` / `E5-large-v2` per architecture diagram) and upsert into **Milvus** (**HNSW** index + metadata filtering).
2. **Online Hybrid Retrieval & Reranking:**
   - **BM25 Lexical Search:** Exact keyword matching for technical skills and tools (e.g., `AWS`, `Snowflake`, `Kubernetes`, `Python`, `Spark`).
   - **Milvus Vector Search:** Semantic synonym/concept matching (e.g., `Machine Learning Engineer` vs `AI/NLP/Deep Learning Engineer`).
   - **Reciprocal Rank Fusion (RRF)** merges dense + sparse candidates, followed by a **BGE Cross-Encoder Reranker** (narrowing top 20 candidates to top 5 high-precision chunks).
3. **Context Building, Caching & Generation:**
   - **Context Builder** injects document provenance and structured attributes for grounded generation via **Claude 3.7/4 Sonnet on Amazon Bedrock**.
   - **Redis Cache** layers (Query, Retrieval, Response, and Session caches) + **PostgreSQL** (document registry, chat history, audit records).
4. **Security, Observability, Evaluation & Deployment:**
   - **Security:** Authentication, **RBAC** (`Recruiter`, `Hiring Manager`, `Admin` tenant/role scoping), candidate **PII protection** (redacting personal email/phone/address before LLM egress or logs), and secure API boundaries.
   - **Observability:** **Langfuse** (traces, prompt versions, latency, token spend) + **Amazon CloudWatch** (infrastructure metrics & alarms).
   - **Evaluation:** Four-layer evaluation across **Retrieval** (Recall@K/MRR), **RAG** (faithfulness & context relevance), **Generation** (citation & groundedness), and **Human** review.
   - **Deployment:** **FastAPI** + **Docker** + **Amazon EKS** + CI/CD.

## 3. Milestone Mapping in This Repository
- **M1 (Ingestion & Index):** Normalize and chunk JDs, resumes, interview rubrics, and SOPs with `doc_type`, `skills`, and `tenant_id` metadata.
- **M2 (Retrieval Quality):** Combine BM25 exact-skill matching + semantic vector retrieval + cross-encoder reranking; verify tenant isolation (`tenant-rec-alpha` vs `tenant-rec-beta`).
- **M3 (Grounded Generation):** Enforce synthetic PII redaction (phones, emails) on offer approvals/resumes and require `[doc_id]` citations; refuse fabricated candidate facts.
- **M4 (Service, Observability, Scale):** Track retrieval/generation timings, request traces, and cache hit latency across FastAPI endpoints.
- **M5 (Evaluation & Deployment):** Run `/evaluate/recruiting` and smoke checks cleanly via `rag_app` and Docker.

## 4. Week 5 Agentic Bridge (Look-Ahead Only)
Once Week 4's Recruiting RAG system passes the Friday Exit Gate, Week 5 (`Agentic AI XYZ Recruiting Platform 2.0`, LangGraph + MCP + DeepEval) extends this retrieval foundation into 8 specialized agents: *Triage & Routing*, *Resume Analysis & Candidate Intelligence*, *Interview Planning & Scheduling*, *Evaluation & Decision Support*, *Candidate Lifecycle Management*, *Policy & Compliance*, *Escalation*, and *Memory & Context*. Week 4 keeps focus strictly on reliable RAG engineering first.
