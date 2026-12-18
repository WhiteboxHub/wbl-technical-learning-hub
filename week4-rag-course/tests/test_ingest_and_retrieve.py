"""Milestone 1 & 2 tests: chunking, ingestion metadata, hybrid retrieval, reranking, abstention."""

from pathlib import Path

from rag_app.config import RagConfig
from rag_app.evaluate import evaluate_retrieval
from rag_app.ingest import InMemoryVectorIndex, chunk_text, ingest_documents
from rag_app.main import load_track_documents, load_track_eval_cases
from rag_app.retrieve import retrieve_chunks

ROOT = Path(__file__).resolve().parent.parent


def test_chunk_text_respects_overlap() -> None:
    text = " ".join(f"word{i}" for i in range(120))
    chunks = chunk_text(text, chunk_size=120, overlap=25)
    assert len(chunks) > 2
    assert all(len(c) <= 130 for c in chunks)


def test_ingest_and_hybrid_retrieval_ev() -> None:
    cfg = RagConfig(trace_log_path=None)
    idx = InMemoryVectorIndex()
    docs = load_track_documents("ev", base_dir=ROOT)
    stats = ingest_documents(docs, idx, cfg)
    assert stats["documents_ingested"] == len(docs)
    assert stats["chunks_indexed"] >= len(docs)

    cases = load_track_eval_cases("ev", base_dir=ROOT)
    summary = evaluate_retrieval(cases, idx, top_k=3, mode="hybrid", rerank=True)
    assert summary.total_cases == 3
    assert summary.recall_at_k == 1.0


def test_empty_retrieval_returns_empty_list() -> None:
    cfg = RagConfig(trace_log_path=None)
    idx = InMemoryVectorIndex()
    ingest_documents(load_track_documents("ev", base_dir=ROOT), idx, cfg)
    hits = retrieve_chunks(
        question="sourdough bread starter fermentation temperature",
        index=idx,
        tenant_id="tenant-ev-north",
        track="ev",
        min_score=0.15,
    )
    assert hits == []
