"""Monday Demo 3: Live architecture review checklist for a volunteer team blueprint."""

from demos.common import banner, parse_demo_args


def review_blueprint(blueprint: dict[str, object]) -> list[str]:
    findings: list[str] = []
    required_boundaries = ["ingest", "retrieve", "generate", "serve", "observe"]
    boundaries = set(blueprint.get("boundaries", []))  # type: ignore[arg-type]
    missing_b = [b for b in required_boundaries if b not in boundaries]
    if missing_b:
        findings.append(f"FAIL: Missing architecture boundaries: {missing_b}")

    failure_flows = blueprint.get("failure_flows", {})  # type: ignore[assignment]
    for needed in ("empty_retrieval", "model_timeout", "parse_failure"):
        if not failure_flows.get(needed):  # type: ignore[union-attr]
            findings.append(f"FAIL: Undefined failure flow for '{needed}'")

    bvb = blueprint.get("build_vs_buy", [])  # type: ignore[assignment]
    if not bvb or not all(item.get("reason") and item.get("revisit_trigger") for item in bvb):  # type: ignore[union-attr]
        findings.append("FAIL: Build-vs-buy decisions lack explicit rationale or revisit trigger")

    return findings


def main() -> None:
    args = parse_demo_args("Monday Demo 3: Live architecture review of a team blueprint")
    banner("Monday Demo 3 — Live Architecture Blueprint Review", args.variation)

    blueprint: dict[str, object] = {
        "team": "EV Track Team A",
        "boundaries": ["ingest", "retrieve", "generate", "serve", "observe"],
        "failure_flows": {
            "empty_retrieval": "Abstain and log trace_id",
            "model_timeout": "Return 504 with retry-after and log span error",
            "parse_failure": "Quarantine doc to dead-letter log; keep index clean",
        },
        "build_vs_buy": [
            {
                "component": "Vector + BM25 Index",
                "choice": "Build local hybrid index for Week 4; managed vector DB later",
                "reason": "Zero external secret risk and deterministic tests",
                "revisit_trigger": "Corpus > 100k chunks or multi-region HA required",
            }
        ],
    }

    if args.variation:
        # Simulate an incomplete volunteer blueprint missing failure flow + revisit trigger
        blueprint["boundaries"] = ["ingest", "retrieve", "generate"]
        blueprint["failure_flows"] = {"empty_retrieval": "Ask LLM to try its best"}
        blueprint["build_vs_buy"] = [{"component": "Vector DB", "choice": "Buy vendor X"}]

    print(f"Reviewing blueprint for: {blueprint['team']}")
    print(f"Declared boundaries   : {blueprint['boundaries']}")
    findings = review_blueprint(blueprint)
    if not findings:
        print("\nREVIEW RESULT: PASS — Ready for Milestone 1 implementation.")
    else:
        print("\nREVIEW RESULT: BLOCKED — Address before pouring concrete:")
        for f in findings:
            print(f"  - {f}")


if __name__ == "__main__":
    main()
