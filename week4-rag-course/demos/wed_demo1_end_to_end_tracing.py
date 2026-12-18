"""Wednesday Demo 1: End-to-end tracing with ordered retrieval and generation spans."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest
from rag_app.observe import format_trace_summary


def main() -> None:
    args = parse_demo_args("Wednesday Demo 1: End-to-end tracing")
    banner("Wednesday Demo 1 — End-to-End Request Tracing", args.variation)

    engine = build_seeded_engine(track=args.track)
    tenant_map = {
        "ev": "tenant-ev-north",
        "recruiting": "tenant-rec-alpha",
        "healthcare": "tenant-hc-clinicA",
        "enterprise_knowledge": "tenant-ek-claims",
    }
    q = "What is the EV battery pack warranty coverage?"
    req = QueryRequest(question=q, tenant_id=tenant_map["ev"], track="ev", use_cache=True)

    # First call always populates cache
    first = engine.query(req)
    target_trace_id = first.trace_id
    if args.variation:
        # Second call hits cache — inspect how spans collapse to cache.lookup with $0 cost
        second = engine.query(req)
        target_trace_id = second.trace_id
        print("Showing TRACE #2 (warm cache hit):")
    else:
        print("Showing TRACE #1 (cold path through all spans):")

    trace = engine.traces.get(target_trace_id)
    assert trace is not None
    print(format_trace_summary(trace))


if __name__ == "__main__":
    main()
