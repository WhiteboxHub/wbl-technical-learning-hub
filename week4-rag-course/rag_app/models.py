"""Pydantic schemas across ingest, retrieve, guardrails, generate, and observe."""

from __future__ import annotations

from typing import Any, Literal
from pydantic import BaseModel, Field


class DocumentInput(BaseModel):
    doc_id: str
    title: str
    text: str
    tenant_id: str = "default"
    track: str = "ev"
    access_role: str = "all"
    source_uri: str = ""
    metadata: dict[str, Any] = Field(default_factory=dict)


class ChunkRecord(BaseModel):
    chunk_id: str
    doc_id: str
    title: str
    text: str
    tenant_id: str
    track: str
    access_role: str
    chunk_index: int
    pii_redacted_count: int = 0
    injection_flagged: bool = False
    metadata: dict[str, Any] = Field(default_factory=dict)


class RetrievedChunk(BaseModel):
    chunk: ChunkRecord
    vector_score: float = 0.0
    bm25_score: float = 0.0
    combined_score: float = 0.0
    rerank_score: float = 0.0


class Citation(BaseModel):
    chunk_id: str
    doc_id: str
    title: str
    score: float
    excerpt: str


class QueryRequest(BaseModel):
    question: str
    tenant_id: str = "default"
    user_role: str = "all"
    track: str | None = None
    top_k: int = 3
    mode: Literal["vector", "bm25", "hybrid"] | None = None
    rerank: bool | None = None
    model_tier: Literal["standard", "fast"] | None = None
    use_cache: bool | None = None


class SpanRecord(BaseModel):
    name: str
    duration_ms: float
    status: Literal["ok", "blocked", "abstained", "error"] = "ok"
    attributes: dict[str, Any] = Field(default_factory=dict)


class TraceRecord(BaseModel):
    trace_id: str
    timestamp_utc: str
    tenant_id: str
    feature: str = "rag_query"
    model_name: str
    prompt_version: str
    index_version: str
    cache_hit: bool = False
    abstained: bool = False
    blocked_reason: str | None = None
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    total_latency_ms: float = 0.0
    retrieved_chunk_ids: list[str] = Field(default_factory=list)
    spans: list[SpanRecord] = Field(default_factory=list)


class QueryResponse(BaseModel):
    answer: str
    abstained: bool = False
    blocked: bool = False
    blocked_reason: str | None = None
    citations: list[Citation] = Field(default_factory=list)
    trace_id: str
    cache_hit: bool = False
    model_name: str
    cost_usd: float = 0.0
    latency_ms: float = 0.0


class EvalCase(BaseModel):
    case_id: str
    question: str
    tenant_id: str = "default"
    user_role: str = "all"
    track: str = "ev"
    expected_doc_ids: list[str] = Field(default_factory=list)
    expected_keywords: list[str] = Field(default_factory=list)
    expect_abstain: bool = False
    expect_blocked: bool = False
