"""Tenant-isolated retrieval: vector (TF-IDF cosine), BM25, hybrid blend, and reranking."""

from __future__ import annotations

import math
from collections import Counter

from rag_app.ingest import InMemoryVectorIndex, tokenize
from rag_app.models import ChunkRecord, RetrievedChunk


def _is_authorized(chunk: ChunkRecord, tenant_id: str, user_role: str, track: str | None) -> bool:
    """Enforce tenant isolation and role authorization at the data/retrieval boundary."""
    if chunk.tenant_id != tenant_id:
        return False
    if track and chunk.track != track:
        return False
    if chunk.access_role == "all":
        return True
    if user_role == "admin":
        return True
    return chunk.access_role == user_role


def _tfidf_cosine(query_tokens: list[str], chunk_tf: Counter[str], index: InMemoryVectorIndex) -> float:
    if not query_tokens or not chunk_tf:
        return 0.0
    q_tf = Counter(query_tokens)
    q_vec = {t: (1.0 + math.log(c)) * index.idf(t) for t, c in q_tf.items()}
    d_vec = {t: (1.0 + math.log(c)) * index.idf(t) for t, c in chunk_tf.items()}

    dot = sum(q_vec[t] * d_vec.get(t, 0.0) for t in q_vec)
    q_norm = math.sqrt(sum(v * v for v in q_vec.values()))
    d_norm = math.sqrt(sum(v * v for v in d_vec.values()))
    if q_norm == 0.0 or d_norm == 0.0:
        return 0.0
    return dot / (q_norm * d_norm)


def _bm25_score(
    query_tokens: list[str],
    chunk_tf: Counter[str],
    doc_len: int,
    index: InMemoryVectorIndex,
    k1: float = 1.5,
    b: float = 0.75,
) -> float:
    if not query_tokens or not chunk_tf:
        return 0.0
    score = 0.0
    avg_len = max(index.avg_doc_len, 1.0)
    for term in set(query_tokens):
        tf = chunk_tf.get(term, 0)
        if tf == 0:
            continue
        idf = index.idf(term)
        denom = tf + k1 * (1.0 - b + b * (doc_len / avg_len))
        score += idf * ((tf * (k1 + 1.0)) / denom)
    # Normalize softly into [0, 1] range for interpretable thresholding
    return score / (score + 2.5) if score > 0 else 0.0


def _rerank_score(query_tokens: list[str], chunk: ChunkRecord, base_score: float) -> float:
    """Heuristic cross-signal reranker favoring exact query term coverage and title matches."""
    if not query_tokens:
        return base_score
    q_set = set(query_tokens)
    body_tokens = set(tokenize(chunk.text))
    title_tokens = set(tokenize(chunk.title))

    body_coverage = len(q_set & body_tokens) / max(len(q_set), 1)
    title_coverage = len(q_set & title_tokens) / max(len(q_set), 1)
    return round(0.55 * base_score + 0.30 * body_coverage + 0.15 * title_coverage, 4)


def retrieve_chunks(
    question: str,
    index: InMemoryVectorIndex,
    tenant_id: str,
    user_role: str = "all",
    track: str | None = None,
    top_k: int = 3,
    mode: str = "hybrid",
    rerank: bool = True,
    min_score: float = 0.12,
) -> list[RetrievedChunk]:
    """Retrieve and rank chunks strictly within the caller's tenant and role boundary."""
    query_tokens = tokenize(question)
    if not query_tokens:
        return []

    q_unique = set(query_tokens)
    candidates: list[RetrievedChunk] = []
    for chunk in index.chunks:
        if not _is_authorized(chunk, tenant_id=tenant_id, user_role=user_role, track=track):
            continue
        tf = index.chunk_tf.get(chunk.chunk_id, Counter())
        overlap_count = len(q_unique & set(tf.keys()))
        min_overlap = 3 if len(q_unique) >= 8 else (2 if len(q_unique) >= 3 else 1)
        if overlap_count < min_overlap:
            continue
        doc_len = len(index.chunk_tokens.get(chunk.chunk_id, []))
        vec = _tfidf_cosine(query_tokens, tf, index)
        bm25 = _bm25_score(query_tokens, tf, doc_len, index)

        if mode == "vector":
            combined = vec
        elif mode == "bm25":
            combined = bm25
        else:
            combined = 0.5 * vec + 0.5 * bm25

        if combined < min_score:
            continue

        rr = _rerank_score(query_tokens, chunk, combined) if rerank else combined
        candidates.append(
            RetrievedChunk(
                chunk=chunk,
                vector_score=round(vec, 4),
                bm25_score=round(bm25, 4),
                combined_score=round(combined, 4),
                rerank_score=round(rr, 4),
            )
        )

    candidates.sort(key=lambda item: item.rerank_score, reverse=True)
    return candidates[:top_k]
