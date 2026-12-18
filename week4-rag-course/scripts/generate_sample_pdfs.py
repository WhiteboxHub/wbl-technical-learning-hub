"""Generate real, synthetic multi-page/structured PDFs across track docs/ folders."""

from __future__ import annotations

import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _pdf_escape(line: str) -> str:
    safe = line.encode("latin-1", errors="replace").decode("latin-1")
    return safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def write_text_pdf(dest: Path, title: str, lines: list[str], lines_per_page: int = 44) -> Path:
    """Create a valid PDF 1.4 document with standard Helvetica fonts and readable layout."""
    wrapped: list[str] = [title, "=" * min(len(title), 72), ""]
    for raw_line in lines:
        if not raw_line.strip():
            wrapped.append("")
        else:
            wrapped.extend(textwrap.wrap(raw_line, width=88, break_long_words=False))

    pages = [wrapped[i : i + lines_per_page] for i in range(0, max(len(wrapped), 1), lines_per_page)]
    objects: list[bytes] = []

    # 1 = Catalog, 2 = Pages, 3 = Font
    page_obj_ids = [4 + idx * 2 for idx in range(len(pages))]
    kids_ref = " ".join(f"{pid} 0 R" for pid in page_obj_ids)
    objects.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
    objects.append(f"2 0 obj\n<< /Type /Pages /Kids [ {kids_ref} ] /Count {len(pages)} >>\nendobj\n".encode("ascii"))
    objects.append(b"3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n")

    for idx, page_lines in enumerate(pages):
        page_id = 4 + idx * 2
        content_id = page_id + 1
        stream_cmds = ["BT", "/F1 10.5 Tf", "50 750 Td", "14 TL"]
        for line in page_lines:
            stream_cmds.append(f"({_pdf_escape(line)}) Tj T*")
        stream_cmds.append("ET")
        stream_bytes = "\n".join(stream_cmds).encode("latin-1")

        objects.append(
            f"{page_id} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 3 0 R >> >> /Contents {content_id} 0 R >>\nendobj\n".encode("ascii")
        )
        objects.append(
            f"{content_id} 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
            + stream_bytes
            + b"\nendstream\nendobj\n"
        )

    out = bytearray(b"%PDF-1.4\n")
    offsets: list[int] = [0]
    for obj in objects:
        offsets.append(len(out))
        out.extend(obj)

    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(bytes(out))
    return dest


RECRUITING_PDFS: list[tuple[str, str, list[str]]] = [
    (
        "resume_alex_rivera.pdf",
        "Candidate Resume — Alex Rivera (Senior Machine Learning Engineer)",
        [
            "Candidate Name: Alex Rivera",
            "Desired Position: Senior Machine Learning Engineer / AI Engineer",
            "Synthetic Contact (for PII Redaction Demo): alex.rivera@example.test | Phone: 555-201-4490",
            "",
            "PROFESSIONAL SUMMARY",
            "6 years of production experience building end-to-end RAG pipelines, distributed training workflows, and Kubernetes microservices.",
            "",
            "TECHNICAL SKILLS",
            "Languages & ML: Python, PyTorch, HuggingFace Transformers, SentenceTransformers (e5-base-v2, all-MiniLM-L6-v2), Cross-Encoders",
            "Data & Vector Systems: Snowflake, Milvus, BM25 Hybrid Search, PostgreSQL, Redis",
            "Cloud & MLOps: AWS (S3, Lambda, Bedrock, EKS), Docker, FastAPI, Langfuse, CloudWatch",
            "",
            "EXPERIENCE",
            "Lead ML Engineer, CloudScale AI (2022–Present):",
            "- Designed multi-tenant Hybrid RAG retrieval combining Milvus HNSW dense vectors with BM25 lexical matching and BGE reranking.",
            "- Reduced median query latency from 2.8s to 640ms using Redis retrieval caching and async FastAPI endpoints on AWS EKS.",
            "ML Software Engineer, DataPulse Labs (2020–2022):",
            "- Built Snowflake feature pipelines and PyTorch NLP classifiers deployed via Docker containers.",
            "",
            "EDUCATION & CERTIFICATIONS",
            "M.S. Computer Science (Machine Learning Specialization); AWS Certified Machine Learning - Specialty.",
        ],
    ),
    (
        "resume_priya_nair.pdf",
        "Candidate Resume — Priya Nair (Staff Data & Cloud Platform Engineer)",
        [
            "Candidate Name: Priya Nair",
            "Desired Position: Staff Data Platform Engineer",
            "Synthetic Contact (for PII Redaction Demo): priya.nair@example.test | Phone: 555-309-7712",
            "",
            "PROFESSIONAL SUMMARY",
            "8 years building petabyte-scale batch/streaming ingestion pipelines, Snowflake warehouses, and Kubernetes infrastructure.",
            "",
            "TECHNICAL SKILLS",
            "Data Engineering: Apache Spark, Kafka, Airflow, Snowflake, dbt, PostgreSQL, Docling ETL",
            "Infrastructure & Cloud: AWS (EKS, S3, Glue, Lambda, IAM), Terraform, Helm, ArgoCD",
            "",
            "EXPERIENCE",
            "Staff Data Engineer, Horizon FinTech (2021–Present):",
            "- Architected S3 -> Lambda -> Docling ingestion pipeline processing 1.2M PDFs per week into partitioned Snowflake tables.",
            "- Enforced Microsoft Presidio PII masking and tenant row-level isolation across multi-org schemas.",
        ],
    ),
    (
        "jd_senior_ml_engineer.pdf",
        "Job Description — REQ-ML-402 Senior Machine Learning Engineer (TalentScreen)",
        [
            "Requisition ID: REQ-ML-402",
            "Title: Senior Machine Learning Engineer (Semantic Equivalents: AI Engineer, NLP Engineer, Deep Learning Engineer)",
            "Department: Applied AI Platform | Tenant: tenant-rec-alpha | Compensation Band: P50–P75",
            "",
            "MANDATORY TECHNICAL SKILLS",
            "- Python (5+ years production backend/ML engineering)",
            "- AWS (S3, Lambda, Bedrock, or EKS)",
            "- Snowflake analytical data warehouse integration",
            "- Kubernetes (Docker orchestration & production scaling)",
            "- PyTorch and modern RAG architectures (Hybrid BM25 + Vector Search, Cross-Encoder Reranking)",
            "",
            "RESPONSIBILITIES",
            "- Own offline document ingestion (Docling parsing, semantic chunking with overlap, PII redaction).",
            "- Deliver grounded LLM generation with citations, Langfuse tracing, and automated RAG evaluation gates.",
        ],
    ),
    (
        "interview_guidelines_rubric.pdf",
        "TalentScreen Interview Guidelines & Structured Scoring Rubric",
        [
            "Document Type: Interview Guidelines | Tenant: tenant-rec-alpha | Access: all",
            "",
            "1. ANCHORED 1-TO-4 RUBRIC",
            "Score 1 (No Hire): Missing core production concepts or cannot debug failing examples.",
            "Score 2 (Weak): Understands theory but lacks live implementation, observability, or safety depth.",
            "Score 3 (Hire): Solid implementation, cites trade-offs, handles edge cases and tenant boundaries.",
            "Score 4 (Strong Hire): Production-grade systems thinking across cost, latency, guardrails, and evaluation.",
            "",
            "2. ANTI-ANCHORING FEEDBACK RULE",
            "Interviewers must submit independent written rubric evidence within 24 hours of the interview before viewing peer notes.",
            "",
            "3. REQUIRED LOOP COVERAGE",
            "Round 1: Data & RAG Ingestion Architecture. Round 2: Coding & Retrieval Debugging. Round 3: Security, PII & Cost Trade-offs.",
        ],
    ),
    (
        "hiring_policies_offer_approvals.pdf",
        "TalentScreen Hiring Policies — Offer Approvals & PII Compliance",
        [
            "Document Type: Hiring Policy | Tenant: tenant-rec-alpha | Access Role: recruiter",
            "",
            "1. COMPENSATION APPROVAL TIERS",
            "- Offers within the P50 to P75 compensation band require Hiring Manager + Finance Partner sign-off.",
            "- Any offer exception above P75 requires written market benchmark justification and VP People approval.",
            "",
            "2. CANDIDATE PII & FAIRNESS GOVERNANCE",
            "- Candidate emails, phone numbers, home addresses, and SSNs must be redacted before appearing in shared RAG summaries or telemetry logs.",
            "- All hiring decisions must map directly to documented rubric evidence; demographics and protected attributes are strictly excluded from scoring.",
        ],
    ),
    (
        "recruitment_sops_pipeline.pdf",
        "TalentScreen Recruitment SOPs — Pipeline SLAs & Handoff",
        [
            "Document Type: Recruitment SOP | Tenant: tenant-rec-alpha | Access: all",
            "",
            "1. CANDIDATE RESPONSE SLAS",
            "- Resume screen disposition must be sent within 3 business days of application.",
            "- Hiring Manager feedback on technical screen packets is due within 48 hours.",
            "- Onsite final loop debrief and candidate notification must complete within 48 hours of last interview.",
            "",
            "2. ATS HANDOFF WORKFLOW",
            "Sourcer tags requisition ID (e.g., REQ-ML-402) and candidate track -> Recruiter verifies rubric completeness -> Hiring Manager finalizes offer band.",
        ],
    ),
    (
        "internal_recruiting_kb_levels.pdf",
        "TalentScreen Internal Recruitment Knowledge Base — Leveling & RBAC",
        [
            "Document Type: Internal Recruitment Knowledge Document | Tenant: tenant-rec-alpha | Access: all",
            "",
            "1. ENGINEERING LEVELING GUIDE",
            "- L4 (Mid-Level): Implements scoped modules with mentorship; owns unit/integration tests.",
            "- L5 (Senior, e.g., REQ-ML-402): Owns end-to-end production services, SLOs, observability, and design reviews.",
            "- L6 (Staff): Sets multi-team data/AI architecture standards and tenant isolation guarantees.",
            "",
            "2. TALENTSCREEN RAG RBAC MATRIX",
            "- Role 'all': Access to JDs, Interview Guidelines, Recruitment SOPs, and Internal Leveling Docs.",
            "- Role 'recruiter': Full access to Compensation Bands, Hiring Policy exceptions, and Offer Approval workflows.",
            "- Tenant Boundary: Queries scoped to one organization never retrieve confidential roles belonging to sibling organizations.",
        ],
    ),
]

HEALTHCARE_PDFS: list[tuple[str, str, list[str]]] = [
    (
        "healthcare_prior_auth_policy.pdf",
        "Healthcare Policy — Outpatient Prior Authorization & Red-Flag Criteria",
        [
            "Tenant: tenant-hc-clinicA | Document Type: Policy Guideline",
            "Lumbar Spine MRI Prior Authorization requires 6 weeks of documented conservative care (physical therapy or NSAID regimen) unless immediate red-flag neurological deficits (progressive motor weakness or cauda equina syndrome) are present.",
            "Claims appealed under denial code CO-50 require clinical progress notes, imaging orders, and CPT modifier 59 documentation within 60 calendar days of the remittance advice date.",
        ],
    ),
    (
        "healthcare_claims_snf_policy.pdf",
        "Healthcare Call Center Benefit Guide — Skilled Nursing vs Custodial Care",
        [
            "Tenant: tenant-hc-clinicA | Document Type: Benefit Policy",
            "Covered Skilled Nursing Facility (SNF) rehabilitation visits (CPT 99213 outpatient follow-up) require active skilled nursing or physical therapy goals.",
            "Benefit Exclusions: Custodial care, routine personal bathing assistance without skilled therapy, and cosmetic procedures remain strictly excluded across member tiers.",
        ],
    ),
]

EV_PDFS: list[tuple[str, str, list[str]]] = [
    (
        "ev_warranty_and_fast_charge.pdf",
        "EV Customer Care Guide — Battery Warranty, Preconditioning & DTC Telemetry",
        [
            "Tenant: tenant-ev-north | Document Type: EV Customer Care KB",
            "Battery Warranty: 8 years or 100,000 miles against capacity drop below 70 percent State of Health (SoH).",
            "DC Fast Charge Preconditioning: Navigation-triggered thermal management warms packs to 32–38 Celsius prior to arrival.",
            "Telemetry Code BMS_u029: High-voltage isolation fault requiring immediate park-safe inspection and Roadside Assistance dispatch.",
        ],
    ),
]


def main() -> None:
    specs: list[tuple[str, str, str, list[str]]] = []
    for fname, title, lines in RECRUITING_PDFS:
        specs.append(("recruiting", fname, title, lines))
    for fname, title, lines in HEALTHCARE_PDFS:
        specs.append(("healthcare", fname, title, lines))
    for fname, title, lines in EV_PDFS:
        specs.append(("ev", fname, title, lines))

    for track, fname, title, lines in specs:
        out_path = ROOT / "data" / "tracks" / track / "docs" / fname
        write_text_pdf(out_path, title, lines)
        print(f"Wrote {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
