"""Run all 15 AM clinic demos (baseline + variation) and report timings."""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMOS = [
    "demos/mon_demo1_architecture_walkthrough.py",
    "demos/mon_demo2_empty_retrieval_failure.py",
    "demos/mon_demo3_blueprint_review.py",
    "demos/tue_demo1_prompt_injection.py",
    "demos/tue_demo2_pii_redaction.py",
    "demos/tue_demo3_tenant_isolation.py",
    "demos/wed_demo1_end_to_end_tracing.py",
    "demos/wed_demo2_trace_failure_diagnosis.py",
    "demos/wed_demo3_cost_latency_report.py",
    "demos/thu_demo1_bottleneck_evidence.py",
    "demos/thu_demo2_cost_lever_cache_tier.py",
    "demos/thu_demo3_capacity_honesty.py",
    "demos/fri_demo1_deploy_clean_env.py",
    "demos/fri_demo2_eval_gate.py",
    "demos/fri_demo3_rollback.py",
]


def main() -> None:
    failures = 0
    env = {**os.environ, "PYTHONPATH": str(ROOT)}
    for rel in DEMOS:
        for extra in ([], ["--variation"]):
            t0 = time.perf_counter()
            proc = subprocess.run(
                [sys.executable, str(ROOT / rel), *extra],
                cwd=str(ROOT),
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            dt = time.perf_counter() - t0
            label = f"{rel} {' '.join(extra)}".strip()
            if proc.returncode == 0:
                print(f"PASS  {label} ({dt:.2f}s)")
            else:
                print(f"FAIL  {label} (exit {proc.returncode})\n{proc.stderr}")
                failures += 1
    if failures:
        sys.exit(1)
    print(f"\nALL {len(DEMOS) * 2} DEMO RUNS PASSED.")


if __name__ == "__main__":
    main()
