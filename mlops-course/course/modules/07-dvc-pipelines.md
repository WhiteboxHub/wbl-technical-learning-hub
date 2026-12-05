# Module 7 — DVC Pipelines (`dvc.yaml`)

- **Story Anchor:** *The Automated Assembly Line* — Instead of shouting instructions to three workers in order every morning, you write the blueprint (`dvc.yaml`) once, and the factory only re-runs stations whose inputs changed.
- **Slides (`MLOPs(1).pdf`):** pp. 57, 60–62, 106.
- **Time:** ~75 minutes.

## Objectives
By the end, candidates can read and write `dvc.yaml`, inspect dependencies with `dvc dag`, and explain how `dvc repro` skips unchanged stages.

---

### Beat 7.1 — Anatomy of `dvc.yaml`
- **Say:**
  - Look at [dvc.yaml](../../dvc.yaml):
    - **Stage 1 (`preprocess`):** depends on `data/raw/houses.csv`, `src/preprocess.py`, and `data.*` params → outputs `clean_houses.csv`, `train.csv`, `test.csv`.
    - **Stage 2 (`train`):** depends on `train.csv`, `src/features.py`, `src/train.py`, and `train.*` params → outputs `models/model.pkl`.
    - **Stage 3 (`evaluate`):** depends on `test.csv`, `models/model.pkl`, `src/features.py`, `src/evaluate.py` → outputs `metrics.json`.
    - **Stage 4 (`monitor`):** depends on `houses.csv`, `train.csv`, `models/model.pkl`, `src/monitor.py`, and `monitor.*` params → outputs `drift_report.json` (closing the lifecycle loop back to retraining!).
  - See [ML Lifecycle + DVC Map](../../docs/lifecycle-dvc-map.md) and run `bash scripts/lifecycle_walkthrough.sh` to watch `V1 -> V2 -> V3 (bad + rollback) -> Drift` end-to-end.
- **Demo (run: instructor):**
  ```bash
  dvc dag
  dvc repro
  ```
  **Point out:** First `dvc repro` runs all 3 stages and creates `dvc.lock`. Running `dvc repro` a second time prints `Stage '...' didn't change, skipping`!
- **Ask:**
  - Q: If you only change `train.alpha` in `params.yaml` (not `houses.csv`), which stages does `dvc repro` run? — A: It skips `preprocess` (cached!) and re-runs `train` and `evaluate`.
- **Done when:** Candidates can trace `dvc dag` and predict which stages re-run after a change.

## Exercise
1. Run `dvc dag` and `dvc repro`.
2. Run `dvc repro` again immediately and observe caching.
3. Change `train.alpha` in `params.yaml` from `1.0` to `10.0`, run `dvc repro`, and verify `preprocess` was skipped while `train` and `evaluate` re-ran.

## Done-Check
- Can you explain `dvc.yaml` vs `dvc.lock` and why `dvc repro` saves compute?
