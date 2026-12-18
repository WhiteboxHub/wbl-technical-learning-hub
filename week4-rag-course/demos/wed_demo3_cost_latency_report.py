"""Wednesday Demo 3: Report per-request, per-tenant, and tail cost/latency from trace data."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest


def main() -> None:
    args = parse_demo_args("Wednesday Demo 3: Cost and latency reporting")
    banner("Wednesday Demo 3 — Per-Request & Per-Tenant Cost/Latency Report", args.variation)

    tier = "fast" if args.variation else "standard"
    engine = build_seeded_engine(track="ev", model_tier=tier)

    workload = [
        ("tenant-ev-north", "What is the EV battery pack warranty coverage?"),
        ("tenant-ev-north", "How does thermal preconditioning affect fast charging time?"),
        ("tenant-ev-north", "What is the EV battery pack warranty coverage?"),  # repeat -> cache hit
        ("tenant-ev-south", "What is the South Region fleet partner rebate schedule in USD?"),
    ]

    for tenant, q in workload:
        r = engine.query(QueryRequest(question=q, tenant_id=tenant, track="ev"))
        print(
            f"tenant={tenant:15s} | cache_hit={str(r.cache_hit):5s} | "
            f"cost=${r.cost_usd:.6f} | latency={r.latency_ms:6.2f}ms | trace={r.trace_id}"
        )

    print(f"\nModel tier: {tier}")
    print("Aggregated Summary:", engine.traces.summary())


if __name__ == "__main__":
    main()
