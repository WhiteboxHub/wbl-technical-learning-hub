"""Thursday Demo 1: Identify top three bottlenecks from real trace span evidence."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest


def main() -> None:
    args = parse_demo_args("Thursday Demo 1: Bottleneck identification from traces")
    banner("Thursday Demo 1 — Top 3 Bottlenecks from Trace Evidence", args.variation)

    tier = "fast" if args.variation else "standard"
    engine = build_seeded_engine(track="ev", model_tier=tier)
    questions = [
        "What is the EV battery pack warranty coverage?",
        "How does thermal preconditioning affect fast charging time?",
        "What does fault code BMS-412 mean?",
    ]

    for i in range(9):
        q = questions[i % len(questions)]
        engine.query(
            QueryRequest(
                question=q,
                tenant_id="tenant-ev-north",
                user_role="engineer",
                track="ev",
                use_cache=False,
            )
        )

    summary = engine.traces.summary()
    span_avgs: dict[str, float] = summary["span_averages_ms"]  # type: ignore[assignment]
    ranked = sorted(span_avgs.items(), key=lambda kv: kv[1], reverse=True)

    print(f"Model tier: {tier} | Requests: {summary['total_requests']} | p95: {summary['p95_latency_ms']} ms")
    print("Top bottlenecks ranked by average span duration:")
    for rank, (span_name, avg_ms) in enumerate(ranked[:3], start=1):
        print(f"  #{rank} {span_name:18s} -> {avg_ms:7.3f} ms avg")


if __name__ == "__main__":
    main()
