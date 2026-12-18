"""Monday Demo 2: Failure-flow trace when retrieval returns nothing (abstention vs forced guess)."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest


def main() -> None:
    args = parse_demo_args("Monday Demo 2: Failure-flow trace when retrieval returns nothing")
    banner("Monday Demo 2 — Failure Flow: Empty Retrieval Must Abstain", args.variation)

    # Variation lowers min_retrieval_score dramatically to show noisy weak hits vs clean abstention
    min_score = 0.01 if args.variation else 0.15
    engine = build_seeded_engine(track=args.track, min_retrieval_score=min_score)

    question = "What is the exact price of a commercial passenger airplane wing?"
    tenant_map = {
        "ev": "tenant-ev-north",
        "recruiting": "tenant-rec-alpha",
        "healthcare": "tenant-hc-clinicA",
        "enterprise_knowledge": "tenant-ek-claims",
    }
    resp = engine.query(
        QueryRequest(question=question, tenant_id=tenant_map[args.track], track=args.track, use_cache=False)
    )
    trace = engine.traces.get(resp.trace_id)

    print(f"min_retrieval_score = {min_score}")
    print(f"Question  : {question}")
    print(f"Abstained : {resp.abstained}")
    print(f"Answer    : {resp.answer}")
    print(f"Citations : {[c.chunk_id for c in resp.citations]}")
    if trace:
        print(f"Trace     : id={trace.trace_id}, retrieved={trace.retrieved_chunk_ids}, spans={[(s.name, s.status) for s in trace.spans]}")


if __name__ == "__main__":
    main()
