#!/usr/bin/env bash
# Train (or re-train) all 4 ShopSense baseline checkpoints inside the lab container.
set -e
cd "$(dirname "$0")/.."
docker compose exec -T lab python -m dl_lab.train --task all

