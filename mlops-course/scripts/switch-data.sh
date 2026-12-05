#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

TARGET="${1:-}"
case "$TARGET" in
  jan)
    cp data/seed/houses_jan.csv data/raw/houses.csv
    echo "Switched data/raw/houses.csv -> January baseline (V1)"
    ;;
  feb)
    cp data/seed/houses_feb.csv data/raw/houses.csv
    echo "Switched data/raw/houses.csv -> February improved dataset (V2)"
    ;;
  mar)
    cp data/seed/houses_mar_bad.csv data/raw/houses.csv
    echo "Switched data/raw/houses.csv -> March noisy/corrupted dataset (V3 bad)"
    ;;
  dec)
    cp data/seed/houses_dec_drift.csv data/raw/houses.csv
    echo "Switched data/raw/houses.csv -> December drifted dataset (₹6,500/sqft)"
    ;;
  *)
    echo "Usage: bash scripts/switch-data.sh <jan|feb|mar|dec>"
    exit 1
    ;;
esac
