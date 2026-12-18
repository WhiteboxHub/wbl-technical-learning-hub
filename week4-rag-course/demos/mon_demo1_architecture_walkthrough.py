"""Monday Demo 1: Reference RAG architecture walk-through across all 5 boundaries."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest


def main() -> None:
    args = parse_demo_args("Monday Demo 1: Reference RAG architecture walk-through")
    banner("Monday Demo 1 — Reference RAG Architecture Walk-through", args.variation)

    mode = "bm25" if args.variation else "hybrid"
    rerank = not args.variation
    engine = build_seeded_engine(track=args.track, retrieval_mode=mode, rerank_enabled=rerank)

    print("Boundaries: [1] Ingest -> [2] Retrieve -> [3] Generate -> [4] Serve -> [5] Observe")
    print(f"Track: {args.track} | Chunks indexed: {len(engine.index.chunks)} | Mode: {mode} | Rerank: {rerank}")

    questions = {
        "ev": ("What is the EV battery pack warranty coverage?", "tenant-ev-north"),
        "recruiting": ("How long do interviewers have to submit feedback?", "tenant-rec-alpha"),
        "healthcare": ("When is lumbar spine MRI approved without 6 weeks therapy?", "tenant-hc-clinicA"),
        "enterprise_knowledge": ("What artifacts are in the Phase 1 source inventory?", "tenant-ek-claims"),
    }
    question, tenant_id = questions[args.track]
    resp = engine.query(QueryRequest(question=question, tenant_id=tenant_id, track=args.track, use_cache=False))
    trace = engine.traces.get(resp.trace_id)

    print(f"\nQuestion : {question}")
    print(f"Answer   : {resp.answer}")
    print(f"Citations: {[c.chunk_id for c in resp.citations]}")
    print(f"Trace ID : {resp.trace_id} | Cost: ${resp.cost_usd:.6f} | Latency: {resp.latency_ms} ms")
    if trace:
        print("Spans    : " + " -> ".join(f"{s.name}({s.duration_ms}ms)" for s in trace.spans))


if __name__ == "__main__":
    main()
