"""Versioned runtime configuration and secret-masking helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass, field


def mask_secret(value: str | None, visible_tail: int = 4) -> str:
    """Mask secrets by default; never return raw API keys in logs or API payloads."""
    if not value:
        return "<unset>"
    if len(value) <= visible_tail:
        return "*" * len(value)
    return f"{'*' * (len(value) - visible_tail)}{value[-visible_tail:]}"


@dataclass
class ModelTierConfig:
    name: str
    input_cost_per_1k: float
    output_cost_per_1k: float
    base_latency_ms: float
    max_context_chunks: int


MODEL_TIERS: dict[str, ModelTierConfig] = {
    "standard": ModelTierConfig(
        name="rag-grounded-standard-v1",
        input_cost_per_1k=0.0030,
        output_cost_per_1k=0.0090,
        base_latency_ms=42.0,
        max_context_chunks=4,
    ),
    "fast": ModelTierConfig(
        name="rag-grounded-fast-v1",
        input_cost_per_1k=0.0005,
        output_cost_per_1k=0.0015,
        base_latency_ms=14.0,
        max_context_chunks=3,
    ),
}


@dataclass
class RagConfig:
    """Explicit versioned configuration covering code, model, prompt, and index."""

    code_version: str = os.getenv("RAG_CODE_VERSION", "v1.2.0")
    prompt_version: str = os.getenv("RAG_PROMPT_VERSION", "prompt-grounded-v2")
    index_version: str = os.getenv("RAG_INDEX_VERSION", "idx-2026w4-v1")
    model_tier: str = os.getenv("RAG_MODEL_TIER", "standard")
    chunk_size: int = int(os.getenv("RAG_CHUNK_SIZE", "320"))
    chunk_overlap: int = int(os.getenv("RAG_CHUNK_OVERLAP", "60"))
    min_retrieval_score: float = float(os.getenv("RAG_MIN_SCORE", "0.12"))
    retrieval_mode: str = os.getenv("RAG_RETRIEVAL_MODE", "hybrid")  # vector | bm25 | hybrid
    rerank_enabled: bool = os.getenv("RAG_RERANK", "true").lower() == "true"
    cache_enabled: bool = os.getenv("RAG_CACHE_ENABLED", "true").lower() == "true"
    redact_pii_on_ingest: bool = os.getenv("RAG_REDACT_PII_INGEST", "true").lower() == "true"
    redact_pii_on_output: bool = os.getenv("RAG_REDACT_PII_OUTPUT", "true").lower() == "true"
    api_key: str | None = field(
        default_factory=lambda: os.getenv("RAG_API_KEY", "wbl-dev-only-key-9f8e7d")
    )
    trace_log_path: str = os.getenv("RAG_TRACE_LOG", "logs/traces.jsonl")

    def tier_spec(self) -> ModelTierConfig:
        return MODEL_TIERS.get(self.model_tier, MODEL_TIERS["standard"])

    def safe_summary(self) -> dict[str, object]:
        """Return config safe for health/status endpoints (secrets always masked)."""
        return {
            "code_version": self.code_version,
            "model_tier": self.model_tier,
            "model_name": self.tier_spec().name,
            "prompt_version": self.prompt_version,
            "index_version": self.index_version,
            "chunk_size": self.chunk_size,
            "chunk_overlap": self.chunk_overlap,
            "retrieval_mode": self.retrieval_mode,
            "rerank_enabled": self.rerank_enabled,
            "cache_enabled": self.cache_enabled,
            "api_key_masked": mask_secret(self.api_key),
        }
