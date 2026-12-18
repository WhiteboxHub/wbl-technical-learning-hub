"""Friday Demo 3: Execute and time a full rollback (code, model, prompt, index)."""

import json
import tempfile
from pathlib import Path

from demos.common import banner, parse_demo_args
from scripts.deploy import run_deploy, run_rollback


def main() -> None:
    args = parse_demo_args("Friday Demo 3: Execute and time a rollback")
    banner("Friday Demo 3 — Timed Rollback Across Code, Model, Prompt & Index", args.variation)

    with tempfile.TemporaryDirectory() as tmpdir:
        state_file = Path(tmpdir) / "release_state.json"
        # Step 1: Deploy known-good baseline v1.2.0
        ok1, _ = run_deploy(
            environment="prod",
            track=args.track,
            code_version="v1.2.0",
            model_tier="standard",
            prompt_version="prompt-grounded-v2",
            index_version="idx-2026w4-v1",
            state_file=state_file,
        )
        # Step 2: Deploy v1.3.0 (simulated bad config/index change)
        target_tier = "fast" if args.variation else "standard"
        ok2, _ = run_deploy(
            environment="prod",
            track=args.track,
            code_version="v1.3.0-rc1",
            model_tier=target_tier,
            prompt_version="prompt-experimental-v3",
            index_version="idx-2026w4-v2",
            state_file=state_file,
        )
        print(f"Baseline deployed: {ok1} | Candidate v1.3.0-rc1 deployed: {ok2}")

        # Step 3: Execute and time rollback
        rb_ok, rb_payload = run_rollback(state_file=state_file)
        print(f"Rollback succeeded: {rb_ok}")
        print(json.dumps(rb_payload, indent=2))


if __name__ == "__main__":
    main()
