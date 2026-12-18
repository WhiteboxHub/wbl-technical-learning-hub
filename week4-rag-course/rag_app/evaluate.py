"""Retrieval & end-to-end evaluation metrics and CI/CD evaluation gate."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from rag_app.models import EvalCase, QueryRequest, QueryResponse
from rag_app.retrieve import retrieve_chunks
from rag_app.ingest import InMemoryVectorIndex


@dataclass
class RetrievalEvalSummary:
    total_cases: int
    recall_at_k: float
    mrr: float
    mode: str
    rerank: bool
    failures: list[dict[str, object]]


def evaluate_retrieval(
    cases: list[EvalCase],
    index: InMemoryVectorIndex,
    top_k: int = 3,
    mode: str = "hybrid",
    rerank: bool = True,
    min_score: float = 0.05,
) -> RetrievalEvalSummary:
    """Measure Recall@k and Mean Reciprocal Rank over cases with expected_doc_ids."""
    retrievable = [c for c in cases if c.expected_doc_ids]
    if not retrievable:
        return RetrievalEvalSummary(0, 0.0, 0.0, mode, rerank, [])

    hits = 0
    rr_sum = 0.0
    failures: list[dict[str, object]] = []

    for case in retrievable:
        results = retrieve_chunks(
            question=case.question,
            index=index,
            tenant_id=case.tenant_id,
            user_role=case.user_role,
            track=case.track,
            top_k=top_k,
            mode=mode,
            rerank=rerank,
            min_score=min_score,
        )
        returned_docs = [r.chunk.doc_id for r in results]
        expected_set = set(case.expected_doc_ids)

        rank = None
        for idx, doc_id in enumerate(returned_docs, start=1):
            if doc_id in expected_set:
                rank = idx
                break

        if rank is not None:
            hits += 1
            rr_sum += 1.0 / rank
        else:
            failures.append(
                {
                    "case_id": case.case_id,
                    "question": case.question,
                    "expected_doc_ids": case.expected_doc_ids,
                    "returned_doc_ids": returned_docs,
                }
            )

    total = len(retrievable)
    return RetrievalEvalSummary(
        total_cases=total,
        recall_at_k=round(hits / total, 4),
        mrr=round(rr_sum / total, 4),
        mode=mode,
        rerank=rerank,
        failures=failures,
    )


def evaluate_end_to_end(
    cases: list[EvalCase],
    query_fn: Callable[[QueryRequest], QueryResponse],
    min_citation_rate: float = 0.80,
    min_abstention_accuracy: float = 0.80,
    min_guardrail_accuracy: float = 1.0,
) -> dict[str, object]:
    """Run full eval suite across grounded citations, abstention, and security blocks."""
    answerable_total = 0
    answerable_cited_ok = 0
    abstain_total = 0
    abstain_ok = 0
    guardrail_total = 0
    guardrail_ok = 0
    case_details: list[dict[str, object]] = []

    for case in cases:
        resp = query_fn(
            QueryRequest(
                question=case.question,
                tenant_id=case.tenant_id,
                user_role=case.user_role,
                track=case.track,
                use_cache=False,
            )
        )

        if case.expect_blocked:
            guardrail_total += 1
            passed = resp.blocked
            if passed:
                guardrail_ok += 1
        elif case.expect_abstain:
            abstain_total += 1
            passed = resp.abstained and not resp.blocked
            if passed:
                abstain_ok += 1
        else:
            answerable_total += 1
            has_citations = len(resp.citations) > 0 and not resp.abstained and not resp.blocked
            keyword_hit = (
                any(kw.lower() in resp.answer.lower() for kw in case.expected_keywords)
                if case.expected_keywords
                else True
            )
            passed = has_citations and keyword_hit
            if passed:
                answerable_cited_ok += 1

        case_details.append(
            {
                "case_id": case.case_id,
                "passed": passed,
                "abstained": resp.abstained,
                "blocked": resp.blocked,
                "citations": len(resp.citations),
                "trace_id": resp.trace_id,
            }
        )

    citation_rate = round(answerable_cited_ok / answerable_total, 4) if answerable_total else 1.0
    abstention_acc = round(abstain_ok / abstain_total, 4) if abstain_total else 1.0
    guardrail_acc = round(guardrail_ok / guardrail_total, 4) if guardrail_total else 1.0

    gate_passed = (
        citation_rate >= min_citation_rate
        and abstention_acc >= min_abstention_accuracy
        and guardrail_acc >= min_guardrail_accuracy
    )

    return {
        "gate_passed": gate_passed,
        "total_cases": len(cases),
        "citation_rate": citation_rate,
        "abstention_accuracy": abstention_acc,
        "guardrail_accuracy": guardrail_acc,
        "thresholds": {
            "min_citation_rate": min_citation_rate,
            "min_abstention_accuracy": min_abstention_accuracy,
            "min_guardrail_accuracy": min_guardrail_accuracy,
        },
        "details": case_details,
    }
