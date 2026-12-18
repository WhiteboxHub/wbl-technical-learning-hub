"""Grounded answer synthesis with strict citation enforcement, abstention, and model tiering."""

from __future__ import annotations

import re
from dataclasses import dataclass

from rag_app.config import ModelTierConfig
from rag_app.guardrails import sanitize_retrieved_chunk
from rag_app.ingest import tokenize
from rag_app.models import Citation, RetrievedChunk


@dataclass
class GenerationResult:
    answer: str
    abstained: bool
    citations: list[Citation]
    input_tokens: int
    output_tokens: int
    cost_usd: float
    quarantined_chunks: int


def _estimate_tokens(text: str) -> int:
    # ~4 chars per token heuristic for deterministic local accounting
    return max(1, (len(text) + 3) // 4)


def _best_sentences(question: str, text: str, max_sentences: int = 2) -> str:
    q_tokens = set(tokenize(question))
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if not sentences:
        return text[:220]
    scored = []
    for idx, sent in enumerate(sentences):
        s_tokens = set(tokenize(sent))
        overlap = len(q_tokens & s_tokens)
        scored.append((overlap, -idx, sent))
    scored.sort(reverse=True)
    chosen = [item[2] for item in scored[:max_sentences]]
    return " ".join(chosen)


def generate_grounded_answer(
    question: str,
    retrieved: list[RetrievedChunk],
    tier: ModelTierConfig,
    prompt_version: str,
) -> GenerationResult:
    """Produce a cited answer from retrieved chunks, or abstain if evidence is missing."""
    safe_items: list[tuple[RetrievedChunk, str]] = []
    quarantined = 0

    for item in retrieved[: tier.max_context_chunks]:
        cleaned_text, was_quarantined, _ = sanitize_retrieved_chunk(item.chunk.text)
        if was_quarantined:
            quarantined += 1
            continue
        safe_items.append((item, cleaned_text))

    prompt_context = "\n".join(text for _, text in safe_items)
    input_tokens = _estimate_tokens(f"{prompt_version}\n{question}\n{prompt_context}")

    if not safe_items:
        answer = (
            "Abstain: insufficient grounded evidence in the authorized knowledge base "
            "to answer this question reliably."
        )
        output_tokens = _estimate_tokens(answer)
        cost = (
            (input_tokens / 1000.0) * tier.input_cost_per_1k
            + (output_tokens / 1000.0) * tier.output_cost_per_1k
        )
        return GenerationResult(
            answer=answer,
            abstained=True,
            citations=[],
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cost_usd=round(cost, 6),
            quarantined_chunks=quarantined,
        )

    citations: list[Citation] = []
    statements: list[str] = []
    for item, cleaned_text in safe_items:
        snippet = _best_sentences(question, cleaned_text, max_sentences=2 if tier.name.endswith("standard-v1") else 1)
        cite_tag = f"[{item.chunk.chunk_id}]"
        statements.append(f"{snippet} {cite_tag}")
        citations.append(
            Citation(
                chunk_id=item.chunk.chunk_id,
                doc_id=item.chunk.doc_id,
                title=item.chunk.title,
                score=item.rerank_score,
                excerpt=snippet[:180],
            )
        )

    answer = " ".join(statements)
    output_tokens = _estimate_tokens(answer)
    cost = (
        (input_tokens / 1000.0) * tier.input_cost_per_1k
        + (output_tokens / 1000.0) * tier.output_cost_per_1k
    )
    return GenerationResult(
        answer=answer,
        abstained=False,
        citations=citations,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cost_usd=round(cost, 6),
        quarantined_chunks=quarantined,
    )
