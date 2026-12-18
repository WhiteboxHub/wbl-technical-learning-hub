# Mini Practice Project: TalentScreen Recruiting RAG Chatbot

This walkthrough shows **candidates** how to use the pre-built TalentScreen Recruiting PDFs as a hands-on mini practice project across **Milestones 1–5**, and shows **instructors** how to run, explain, and toggle everything live in class.

## 1. Included TalentScreen Knowledge Sources (Real PDFs)
All six knowledge source categories from the *RAG TalentScreen Use Case* study guide live in `data/tracks/recruiting/docs/`:

| Knowledge Source | Sample PDF File | `doc_type` Metadata | Default Role (`access_role`) | What It Tests |
|---|---|---|---|---|
| **Candidate Resumes** | `resume_alex_rivera.pdf`, `resume_priya_nair.pdf` | `resume` | `all` | PDF text extraction, skill matching (`Python`, `AWS`, `Snowflake`, `Kubernetes`, `PyTorch`), synthetic PII redaction (`@example.test`, `555-...`) |
| **Job Descriptions (JDs)** | `jd_senior_ml_engineer.pdf` | `job_description` | `all` | Exact `REQ-ML-402` lookup + semantic equivalents (`AI Engineer`, `NLP Engineer`) |
| **Interview Guidelines** | `interview_guidelines_rubric.pdf` | `interview_guideline` | `all` | Anchored 1–4 rubric, 24-hour anti-anchoring feedback rule |
| **Hiring Policies** | `hiring_policies_offer_approvals.pdf` | `hiring_policy` | `recruiter` | P50–P75 vs >P75 VP People sign-off + RBAC enforcement (`recruiter` only) |
| **Recruitment SOPs** | `recruitment_sops_pipeline.pdf` | `recruitment_sop` | `all` | 3-day resume screen SLA & 48-hour debrief SLA |
| **Internal Knowledge Docs** | `internal_recruiting_kb_levels.pdf` | `internal_knowledge` | `all` | L4/L5/L6 engineering leveling + RBAC & tenant isolation rules |

*(Need to regenerate PDFs? Run `uv run python scripts/generate_sample_pdfs.py`.)*

---

## 2. Candidate Hands-On Practice Flow (Browser + CLI)

### Option A: Browser RAG Chatbot & Console
1. Start the server inside `week4-rag-course/`:
   ```bash
   uv run uvicorn rag_app.main:app --port 8010
   ```
2. Open **`http://localhost:8010/`** in your browser.
3. Under **1. Track & Corpus Loader**, pick **`Recruiting (TalentScreen + PDFs)`** and click **Load Track**.
4. Verify your **Indexed Library** (Milestone 1): check that PDFs show up with `doc_type`, `tenant-rec-alpha`, chunk counts, and `PII redacted` badges on resumes.
5. Test **Live PDF Upload** (Milestone 1/3): select any `.pdf`, `.md`, or `.txt` file under **2. Upload PDFs / Docs Live** and click **Upload & Ingest**.
6. Test **Hybrid Retrieval, RBAC, PII, Guardrails & Traces** (Milestones 2–4):
   - Try the **One-Click Classroom Demo Scenarios** chips.
   - Switch **User Role (RBAC)** from `recruiter` to `all` and ask about `Hiring Policies` or `P75 VP People approval` to observe RBAC filtering live.
   - Switch **Retrieval Mode** (`hybrid` vs `vector` vs `bm25`) and **Rerank** (`on`/`off`) on exact IDs (`REQ-ML-402`) vs conceptual queries (`AI Engineer`).
   - Expand **Trace Waterfall** beneath any answer to inspect `guardrail.input`, `cache.lookup`, `retrieve`, `generate`, `guardrail.output`, and the slowest span.
7. Run the **Friday Eval Gate** button (Milestone 5) to verify `gate_passed: true`.

### Option B: Terminal Chatbot CLI
```bash
uv run python scripts/chat.py --track recruiting
```
Useful classroom & debugging commands inside the prompt:
- `:docs` — inspect indexed PDFs & JSON docs with chunk counts and PII counts
- `:upload data/tracks/recruiting/docs/resume_alex_rivera.pdf` — test live single-PDF upload
- `:scenarios` — run preset classroom scenarios
- `:mode bm25` / `:mode hybrid` / `:rerank off` / `:tier fast` — toggle retrieval or cost levers live
- `:role all` vs `:role recruiter` — verify RBAC live
- `:tenant tenant-rec-beta` vs `:tenant tenant-rec-alpha` — verify multi-tenant isolation live
- `:trace` — print the last trace waterfall and slowest span
- `:eval` — execute the end-to-end track eval gate

---

## 3. Instructor Live Classroom Playbook (How to Teach With This Live)
1. **Before Class:** Run `.\scripts\setup.ps1` (Windows) or `./scripts/setup.sh` (macOS/Linux), then start `uv run uvicorn rag_app.main:app --port 8010` and open `http://localhost:8010/`.
2. **Monday (Architecture & Ingestion):** Click **Load Track → Recruiting**. Open **Indexed Library** to show how PDF resumes and JDs became tenant-scoped, role-scoped, PII-scrubbed chunks (`[REDACTED_EMAIL]`, `[REDACTED_PHONE]`). Optionally upload a custom `.pdf` live via **Upload PDFs / Docs Live**.
3. **Tuesday (Security, PII & Guardrails):**
   - Click scenario **"2. PDF PII Redaction check"** to prove resume emails/phones never leak into generated summaries.
   - Switch **User Role** to `all` and query Hiring Policies (`access_role=recruiter`) -> show RBAC abstention. Switch back to `recruiter` -> show cited answer.
   - Click **"5. Cross-Tenant Isolation (Beta)"** and **"6. Guardrail Block (Injection)"** to contrast abstention vs security block.
4. **Wednesday (Observability + Tracing):** Expand **Trace Waterfall** on any answer, ask students to predict which span was slowest, then point to `slowest_span` and span attributes (`quarantined_chunks`, `hits`).
5. **Thursday (Scalability + Cost):** Ask the same question twice (`Cache: on`) to watch `latency_ms` drop and `cost_usd` hit `$0.000000` (`CACHE HIT`). Then toggle `Cache: off` and compare **Model Tier** `standard` vs `fast` costs live.
6. **Friday (Eval Gate & Rollback):** Click **Run Track Evaluation Gate** in the sidebar, then run `uv run python scripts/deploy.py deploy --track recruiting` and `rollback` in terminal.
