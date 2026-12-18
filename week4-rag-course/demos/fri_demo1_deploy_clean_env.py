"""Friday Demo 1: Deploy end-to-end to a clean staging environment with versioned manifest."""

import json
import tempfile
from pathlib import Path

from demos.common import banner, parse_demo_args
from scripts.deploy import run_deploy


def main() -> None:
    args = parse_demo_args("Friday Demo 1: Deploy to clean staging environment")
    banner("Friday Demo 1 — Clean Staging Deployment", args.variation)

    code_ver = "v1.3.0" if args.variation else "v1.2.0"
    prompt_ver = "prompt-grounded-v3" if args.variation else "prompt-grounded-v2"
    with tempfile.TemporaryDirectory() as tmpdir:
        state_file = Path(tmpdir) / "release_state.json"
        ok, result = run_deploy(
            environment="staging",
            track=args.track,
            code_version=code_ver,
            model_tier="standard",
            prompt_version=prompt_ver,
            index_version="idx-2026w4-v1",
            state_file=state_file,
        )
        print(f"Deploy succeeded: {ok}")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
