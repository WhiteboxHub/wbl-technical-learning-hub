"""Thursday Demo 3: Honest capacity planning stated in measurable workload numbers."""

from demos.common import banner, parse_demo_args


def capacity_table(rps: float, concurrency: int, latency_ms: float, cost_per_req: float) -> None:
    max_rps_single_worker = (1000.0 / latency_ms) * concurrency
    headroom = max_rps_single_worker / rps if rps > 0 else 0.0
    daily_requests = int(rps * 86400)
    daily_cost = daily_requests * cost_per_req
    status = "HEALTHY" if headroom >= 1.25 else "OVERLOADED (needs scaling or caching)"

    print(f"Target RPS           : {rps}")
    print(f"Worker concurrency   : {concurrency}")
    print(f"Measured p95 latency : {latency_ms:.1f} ms")
    print(f"Theoretical max RPS  : {max_rps_single_worker:.1f} req/s (Little's Law)")
    print(f"Headroom ratio       : {headroom:.2f}x -> {status}")
    print(f"Daily volume / cost  : {daily_requests:,} req/day | ${daily_cost:,.2f}/day")


def main() -> None:
    args = parse_demo_args("Thursday Demo 3: Capacity honesty in numbers")
    banner("Thursday Demo 3 — Honest Capacity Plan in Numbers", args.variation)

    if args.variation:
        print("Scenario: Traffic spikes 3x with cold cache (p95 = 65 ms)")
        capacity_table(rps=150.0, concurrency=8, latency_ms=65.0, cost_per_req=0.00085)
    else:
        print("Scenario: Designed steady-state load (50 req/s, 8 workers, p95 = 48 ms)")
        capacity_table(rps=50.0, concurrency=8, latency_ms=48.0, cost_per_req=0.00045)


if __name__ == "__main__":
    main()
