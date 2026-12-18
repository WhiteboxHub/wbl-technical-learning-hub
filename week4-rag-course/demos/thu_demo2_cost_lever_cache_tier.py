"""Thursday Demo 2: Apply a cost/latency lever (cache + model tier) and measure the delta."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest


def run_workload(use_cache: bool, tier: str) -> dict[str, object]:
    engine = build_seeded_engine(track="ev", cache_enabled=use_cache, model_tier=tier)
    queries = [
        "What is the EV battery pack warranty coverage?",
        "How does thermal preconditioning affect fast charging time?",
        "What is the EV battery pack warranty coverage?",
        "What is the EV battery pack warranty coverage?",
        "How does thermal preconditioning affect fast charging time?",
    ]
    for q in queries:
        engine.query(QueryRequest(question=q, tenant_id="tenant-ev-north", track="ev"))
    return engine.traces.summary()


def main() -> None:
    args = parse_demo_args("Thursday Demo 2: Cost lever measurement")
    banner("Thursday Demo 2 — Cost & Latency Lever Measurement", args.variation)

    baseline = run_workload(use_cache=False, tier="standard")
    lever_tier = "fast" if args.variation else "standard"
    lever_name = f"cache=ON + tier={lever_tier}"
    optimized = run_workload(use_cache=True, tier=lever_tier)

    base_cost = float(baseline["total_cost_usd"])  # type: ignore[arg-type]
    opt_cost = float(optimized["total_cost_usd"])  # type: ignore[arg-type]
    savings_pct = ((base_cost - opt_cost) / base_cost * 100.0) if base_cost > 0 else 0.0

    print(f"Baseline (cache=OFF, tier=standard): cost=${base_cost:.6f} | avg={baseline['avg_latency_ms']} ms")
    print(f"With lever ({lever_name}):   cost=${opt_cost:.6f} | avg={optimized['avg_latency_ms']} ms")
    print(f"Cache hit rate: {optimized['cache_hit_rate']} | Cost reduction: {savings_pct:.1f}%")


if __name__ == "__main__":
    main()
