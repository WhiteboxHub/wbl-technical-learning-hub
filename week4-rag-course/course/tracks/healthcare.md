# Healthcare Track — Customer Call Center & Medicaid RAG Use Case

- **Week 4 RAG Study Guide:** `RAG Healthcare-Customer CallCenter (81p)` *(or `RAG Healthcare Medicaid Knowledge Assistant 2.0 (79p)`)*
- **Week 4 Reference Repository:** `customer-service-rag-phase-1` / `https://github.com/WhiteboxHub/classroom-customer-service-rag-phase-1`
- **Week 5 Agentic Study Guide (bridge):** `Healthcare Medicaid Agentic AI 2.0 (119p)`
- **Starter Data:** `data/tracks/healthcare/documents.json` & `data/tracks/healthcare/eval_cases.json`
- **Default Tenant IDs in Starter Data:** `tenant-hc-clinicA`, `tenant-hc-clinicB`

## 1. Business Context & Production KPIs (Study Guide Reference)
Call center agents handle claims status, benefits eligibility, billing disputes, and referrals (60–80 calls/day per agent), where manual search drives 8–12 min Average Handle Time (AHT) and 10–15% manual policy errors.
- **Target Latency:** TTFT `< 1.5s`, full response `< 5s`, policy search `< 30s` (driving AHT `< 5 min`)
- **Freshness:** Policy updates reflected within `< 24h` via decoupled offline ingestion
- **POC -> Phase 1 Lesson:** An initial scrappy POC (OpenAI + `MiniLM` + ChromaDB + Streamlit) was rejected for latency, missing evaluation/guardrails, and lack of multi-tenant scale—motivating Phase 1's decoupled Offline Ingestion and Online Query pipelines.

## 2. Production RAG Architecture (Study Guide Reference)
1. **Offline Ingestion Pipeline:**
   - **Connectors & Parsers:** **Confluence API** (preserving page hierarchy), **Firecrawl**, **Apache Tika** (simple PDFs), **Docling** (complex PDFs and structured tables to avoid the *"Table Trap"* where flattened tables lose benefit co-pay columns), and **AWS Textract** (scanned forms).
   - **Storage & PII Scrubbing:** **Amazon S3** partitioned as `Tenant/DocType/Date`; **Microsoft Presidio** PII/PHI redaction + **spaCy** sentence segmentation; **PostgreSQL/MySQL** + **AWS Glue Data Catalog**.
2. **Embeddings & Vector Store Selection:**
   - Replaced `all-MiniLM-L6-v2` (384-dim, missed nuanced clinical phrasing like *"Skilled Nursing Facility"* vs *"Custodial Care"*) with **`e5-base-v2`** (768-dim, explicit `"query: "` and `"passage: "` prefixes, strict `<= 512` token chunks so Exclusions at policy bottoms are never truncated).
   - Selected **Milvus** over ChromaDB/Pinecone/Weaviate/Qdrant for **per-tenant collections**, **HNSW** indexes on hot active policies, and **IVF_FLAT / IVF_SQ8** on cold policy archives.
3. **Query Normalization, Hybrid Retrieval & Fallback:**
   - **Pre-retrieval:** **SymSpell** spell check, **Presidio** query PII masking, `langdetect`, intent classification, **LangChain** query rewrite, and **Claude Haiku Multi-Query** expansion (3–5 queries).
   - **Hybrid Search:** **Milvus** dense (`e5-base-v2`) + **BM25** sparse (exact CPT/ICD/rejection codes like `CPT 99213` or `CO-50`) + **Neo4j Knowledge Graph** entity/relation lookup merged via **RRF**.
   - **Reranking & Abstention Thresholds:** Cross-encoder (`ms-marco-MiniLM-L-6-v2`, ~15% MRR uplift), cosine cutoff (`< 0.3` discarded), cross-encoder threshold, dynamic `K = 5..10`, and strict abstention fallback (*"Information not found in policy documents"*, e.g. threshold `0.7`) when evidence is insufficient.
4. **Generation, Caching, Guardrails, Observability & Eval:**
   - **Context & LLM:** 10-turn sliding window in MySQL, Role/Few-Shot/CoT prompting, **Claude Sonnet** primary / **Haiku** fallback with SSE streaming.
   - **Redis Caching:** Embedding cache, retrieval cache (1h TTL), prompt cache, and API response cache.
   - **Guardrails:** **Presidio** PHI/PII detector/redactor + compliance topic classifier (refusing medical diagnosis, treatment advice, or legal advice).
   - **Observability:** **Langfuse** + **CloudWatch** + **Prometheus/Grafana** + **OpenTelemetry**.
   - **Evaluation & Deployment:** Precision@K, Recall@K, Accuracy@K, F1, BERTScore, **DeepEval**, **RAGAS**, Custom Hallucination checks, and Human-in-the-Loop (HITL) review; **FastAPI** + **Celery** + **API Gateway** + **React/TS** deployed with **Terraform**, **Helm**, and **ArgoCD GitOps** on **Amazon EKS**.
   - *Note from Study Guide:* Sections 6–10 (Drift Measuring, Multi-Tenancy architectural note, Multimodal CLIP/Whisper, Multi-Language `paraphrase-multilingual-MiniLM-L12-v2`, and Personalization) are marked **Nice to Have** after core RAG stability.

## 3. Milestone Mapping in This Repository
- **M1 (Ingestion & Index):** Keep policy exclusions intact alongside benefits; parse structured medical/claims guidelines cleanly with `tenant_id` metadata.
- **M2 (Retrieval Quality):** Combine BM25 exact billing/CPT/rejection code matching (`CO-50`, `CPT 99213`) with semantic retrieval and cross-encoder reranking; isolate `tenant-hc-clinicA` and `tenant-hc-clinicB`.
- **M3 (Grounded Generation):** Redact synthetic MRN/SSN/phone/email PHI (`MRN-482910`, `123-45-6789`), cite exact `[doc_id]`, and trigger abstention fallback on unsupported questions (no clinical diagnosis).
- **M4 (Service, Observability, Scale):** Log TTFT/stage timings, cache hits, and tenant filter propagation across FastAPI requests.
- **M5 (Evaluation & Deployment):** Verify `/evaluate/healthcare` and container health checks cleanly.
