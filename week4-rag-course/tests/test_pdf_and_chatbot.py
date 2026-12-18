"""Tests for real PDF ingestion, TalentScreen knowledge sources, live upload, Chatbot UI, and CLI."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from rag_app.config import RagConfig
from rag_app.main import RagEngine, create_app, load_track_documents
from rag_app.models import QueryRequest
from scripts.chat import run_chat

ROOT = Path(__file__).resolve().parent.parent


def test_recruiting_pdf_knowledge_sources_and_pii_redaction() -> None:
    docs = load_track_documents("recruiting", base_dir=ROOT)
    doc_types = {d.metadata.get("doc_type") for d in docs}
    expected_types = {
        "resume",
        "job_description",
        "interview_guideline",
        "hiring_policy",
        "recruitment_sop",
        "internal_knowledge",
    }
    assert expected_types.issubset(doc_types)

    engine = RagEngine(RagConfig(trace_log_path=None))
    stats = engine.ingest(docs)
    assert stats["pii_redactions"] >= 2

    alex_chunks = [c for c in engine.index.chunks if c.doc_id == "file-resume-alex-rivera"]
    assert alex_chunks
    full_alex_text = " ".join(c.text for c in alex_chunks)
    assert "alex.rivera@example.test" not in full_alex_text
    assert "555-201-4490" not in full_alex_text
    assert "[REDACTED_EMAIL]" in full_alex_text
    assert "[REDACTED_PHONE]" in full_alex_text

    # Hybrid match across resume + JD PDFs
    res = engine.query(
        QueryRequest(
            question="Which candidate has Python, AWS, Snowflake, Kubernetes, and PyTorch?",
            tenant_id="tenant-rec-alpha",
            user_role="recruiter",
            track="recruiting",
            mode="hybrid",
        )
    )
    assert res.abstained is False
    assert res.citations
    assert "alex" in res.answer.lower() or any("alex" in c.doc_id for c in res.citations)

    # RBAC check: hiring_policies PDF has access_role='recruiter'
    blocked_role = engine.query(
        QueryRequest(
            question="What is the EEOC and VP People governance rule in Hiring Policies?",
            tenant_id="tenant-rec-alpha",
            user_role="all",
            track="recruiting",
        )
    )
    assert all(c.doc_id != "file-hiring-policies-offer-approvals" for c in blocked_role.citations)


def test_chatbot_ui_documents_and_pdf_upload_endpoint() -> None:
    app = create_app(seed_track="recruiting")
    client = TestClient(app)

    ui = client.get("/")
    assert ui.status_code == 200
    assert "Week 4 RAG Chatbot" in ui.text

    docs_res = client.get("/documents")
    assert docs_res.status_code == 200
    doc_ids = {d["doc_id"] for d in docs_res.json()}
    assert "file-resume-alex-rivera" in doc_ids
    assert "file-jd-senior-ml-engineer" in doc_ids

    # Verify UI trace waterfall payload keys match rag_app/ui.py expectations
    q = client.post(
        "/query",
        json={"question": "What does REQ-ML-402 require?", "tenant_id": "tenant-rec-alpha", "track": "recruiting"},
    )
    assert q.status_code == 200
    tr = client.get(f"/traces/{q.json()['trace_id']}")
    assert tr.status_code == 200
    assert tr.json()["ordered_spans"][0]["span"] == "guardrail.input"

    starter = client.get("/tracks/recruiting/starter-info")
    assert starter.status_code == 200
    assert len(starter.json()["scenarios"]) >= 4

    sample_pdf = ROOT / "data" / "tracks" / "recruiting" / "docs" / "resume_priya_nair.pdf"
    with sample_pdf.open("rb") as fh:
        up = client.post(
            "/ingest/upload",
            data={"tenant_id": "tenant-rec-alpha", "track": "recruiting", "access_role": "recruiter"},
            files={"files": ("resume_priya_nair_copy.pdf", fh, "application/pdf")},
        )
    assert up.status_code == 200
    payload = up.json()
    assert payload["documents_ingested"] == 1
    assert payload["pii_redactions"] >= 2
    assert payload["files"][0]["page_count"] >= 1


def test_cli_chat_single_question_recruiting() -> None:
    exit_code = run_chat(
        track="recruiting",
        single_question="What skills does REQ-ML-402 require?",
    )
    assert exit_code == 0


def test_candidate_workspace_mini_project_runs_cleanly() -> None:
    from candidate_workspace.my_recruiting_rag import build_candidate_engine

    engine, stats = build_candidate_engine(track="recruiting")
    assert stats["documents_ingested"] >= 7
    assert stats["pii_redactions"] >= 2
    res = engine.query(
        QueryRequest(
            question="Who approves offer exceptions above P75 compensation band?",
            tenant_id="tenant-rec-alpha",
            user_role="recruiter",
            track="recruiting",
        )
    )
    assert res.abstained is False
    assert any("hiring-policies" in c.doc_id for c in res.citations)
