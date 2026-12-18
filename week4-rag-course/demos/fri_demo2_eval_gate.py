"""Friday Demo 2: Wire an evaluation gate into the deployment path (pass vs intentional fail)."""

import json
import tempfile
from pathlib import Path

from demos.common import banner, parse_demo_args
from scripts.deploy import run_deploy


def main() -> None:
    args = parse_demo_args("Friday Demo 2: Evaluation gate in CI/CD")
    banner("Friday Demo 2 — CI/CD Evaluation Gate (Pass vs Intentional Fail)", args.variation)

    # Variation sets an overly strict min_score=0.95 that breaks recall & blocks release!
    min_score = 0.95 if args.variation else 0.12
    prompt_ver = "prompt-broken-strict" if args.variation else "prompt-grounded-v2"

    with tempfile.TemporaryDirectory() as tmpdir:
        state_file = Path(tmpdir) / "release_state.json"
        ok, result = run_deploy(
            environment="staging",
            track=args.track,
            code_version="v1.3.1" if args.variation else "v1.3.0",
            model_tier="standard",
            prompt_version=prompt_ver,
            index_version="idx-2026w4-v1",
            min_score=min_score,
            state_file=state_file,
        )
        print(f"Gate config: min_retrieval_score={min_score}, prompt={prompt_ver}")
        print(f"Release promoted: {ok}")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
