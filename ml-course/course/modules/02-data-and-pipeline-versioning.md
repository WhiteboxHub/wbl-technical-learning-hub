# Module 2 (Day 2 — Tuesday) — DVC + Data and Pipeline Versioning

Teach-skill content file. Format is described in `.claude/skills/teach-ml-class/SKILL.md`.
Deck: `MLops` (222-page PDF). *Slide gap note:* the deck only mentions DVC conceptually on slides `30, 56–57, 102, 105, 218–219` and lacks `dvc add`/`dvc repro` walkthroughs—teach Beats 2.2–2.4 directly from `Say`, `dvc.yaml`, and the live demos.
**Story anchor:** *The time machine for data: Git remembers the code; DVC remembers the world the code ran on.*
Time: about 90–120 minutes with demos and questions.

## Objectives
Explain why Git cannot version large datasets, use DVC `.dvc` pointers and remotes to roll data back byte-for-byte, run declarative incremental pipelines (`dvc.yaml` + `dvc repro`), detect silent data edits via hashes, and enforce training-serving feature parity.

## Stack requirements
- Local `.venv` (with `git` and `dvc` installed) or Docker container (`docker compose exec fraud-api ...`).
- Files in repo: `dvc.yaml`, `dvc.lock`, `params.yaml`, `fraud_system/data_gen.py`, `fraud_system/features.py`.

---

### Beat 2.1 — Why Git Alone Cannot Version Data
- **Slides:** 30, 102, 105, 218 · NEW slide: "Git vs DVC: code vs large data blobs"
- **Say:**
  - Git stores full compressed snapshots of every modified file in `.git/objects` forever. Putting 500 MB CSVs or parquet files into Git bloats every clone and slows every commit.
  - Git also knows nothing about **pipeline DAGs**—it cannot tell you which stage outputs are stale when a parameter changes.
  - Rule of thumb: **Git tracks code, config, and tiny `.dvc` pointer files; DVC tracks large datasets and model blobs in a remote store (S3, GCS, local cache).**
- **Demo (run: agent):** compare the size of `data/transactions.csv` against `dvc.lock` / a `.dvc` pointer.
  ```bash
  ls -lh data/transactions.csv dvc.yaml dvc.lock
  head -n 25 dvc.lock                     # PowerShell: Get-Content dvc.lock -Head 25
  ```
  **Point out:** `artifacts/` and extra files under `data/` stay in `.gitignore`; only the tiny `69 KB` `data/transactions.csv` starter snapshot is committed here so cloned laptops can start immediately (`cache: false` in `dvc.yaml`), whereas in real production large datasets stay out of Git and only `dvc.yaml`, `dvc.lock`, and `.dvc` pointer files go into Git.
- **Ask:**
  - Q: Why not just commit a 500 MB training CSV into Git? — A: Every historical version stays in `.git` forever, bloating clones and giving no pipeline dependency tracking.
  - Q: If you run `git push` after `dvc add data/transactions.csv`, did your CSV upload to GitHub? — A: No; only the tiny `.dvc` receipt went to GitHub. `dvc push` uploads the actual data to the DVC remote.
- **Done when:** candidates can explain why `.dvc` pointers go in Git while CSVs stay in `.gitignore`.

### Beat 2.2 — DVC Remotes, `.dvc` Files, `checkout` and `pull`
- **Slides:** 56, 218–219 · NEW slide: "DVC workflow: `dvc add` / `push` / `checkout` / `pull`"
- **Say:**
  - `dvc add` hashes the dataset (MD5), stores the blob in `.dvc/cache`, adds the raw path to `.gitignore`, and writes a small `<file>.dvc` YAML pointer.
  - `dvc push` sends cached blobs to a remote (S3 or shared storage); `git checkout <commit>` + `dvc checkout` (or `dvc pull`) restores the exact historical bytes.
  - Think of Git as the **library card catalog** and DVC remote as the **warehouse storing the heavy boxes**.
- **Demo (run: agent):** create an isolated Git + DVC repo, commit `v1` (`1000` rows), update to `v2` (`2500` rows), then roll back to `v1` and prove a byte-for-byte SHA-256 match.
  ```bash
  python demos/m02_01_dvc_version_rollback.py
  python demos/m02_01_dvc_version_rollback.py --rows-v2 3500
  ```
  **Point out:** `byte_match_v1=True` proves that `git checkout HEAD~1 transactions.csv.dvc` + `dvc checkout` restores the exact v1 bytes without storing two CSVs in Git.
- **Ask:**
  - Q: Why are `git checkout` and `dvc checkout` a two-step pair when rolling back data? — A: Git restores the old `.dvc` pointer file; `dvc checkout` swaps the actual data file from the DVC cache to match that pointer.
- **Done when:** they can narrate `v1 -> v2 -> rollback to v1`.

### Beat 2.3 — Pipelines as Code (`dvc.yaml` and `dvc repro`)
- **Slides:** 57 · NEW slide: "Declarative ML pipelines: deps, params, outs, `dvc repro`"
- **Say:**
  - `dvc.yaml` defines each pipeline stage (`prepare -> train -> evaluate`) with explicit `cmd`, `deps`, `params`, and `outs`.
  - `dvc repro` hashes every dependency and parameter in `dvc.lock` and **only reruns stages whose inputs changed**—skipping unchanged upstream work.
  - Never hand-edit `dvc.lock`; let `dvc repro` regenerate it deterministically.
- **Demo (run: agent):** inspect the Fraud pipeline in `dvc.yaml` and run the incremental `dvc repro` demo.
  ```bash
  cat dvc.yaml                            # PowerShell: Get-Content dvc.yaml
  python demos/m02_02_dvc_pipeline_repro.py
  python demos/m02_02_dvc_pipeline_repro.py --change-stage prepare
  ```
  **Point out:** when only `C` changes (`--change-stage train`), DVC prints `"Stage 'prepare' didn't change, skipping"` and only reruns `train`; when `prep_seed` changes (`--change-stage prepare`), both `prepare` and downstream `train` rerun.
  Then run `dvc repro` in `ml-course/` itself:
  ```bash
  dvc repro
  ```
  **Point out:** all 3 stages (`prepare`, `train`, `evaluate`) skip cleanly when nothing changed—proving the repo is already in a reproducible steady state.
- **Ask:**
  - Q: In `dvc.yaml`, if you change `model.C` in `params.yaml`, which stages will `dvc repro` rerun? — A: `train` (depends on `model.C`) and `evaluate` (depends on `artifacts/metrics.json`), while skipping `prepare`.
  - Q: Why shouldn't you edit `dvc.lock` by hand? — A: `dvc.lock` records cryptographic hashes of exact inputs/outputs; manual edits break reproducibility guarantees.
- **Done when:** they can predict which stages rerun for any `params.yaml` edit.

### Beat 2.4 — Silent Data Edits & Full Lineage (Git + DVC + MLflow)
- **Slides:** 105, 218–219 · NEW slide: "Catching silent data edits with `data_sha256`"
- **Say:**
  - Raw data must be treated as immutable; cleaning/filtering belongs in versioned code (`prepare` stage), never manual spreadsheet edits.
  - If someone silently overwrites `transactions.csv` with identical row counts and schema, your model metrics shift even though code and `params.yaml` didn't change.
  - Together: **Git** versions code + `dvc.yaml`/`dvc.lock`, **DVC** versions data snapshots, and **MLflow** logs `git_sha` + `data_sha256` + resulting metrics.
- **Demo (run: agent):** run the silent-edit mystery demo with and without `--no-edit`.
  ```bash
  python demos/m02_03_silent_edit_lineage.py
  python demos/m02_03_silent_edit_lineage.py --no-edit
  ```
  **Point out:** in Run 1 vs Run 2, code and `params.yaml` were identical, yet `recall` and `f1` shifted—only comparing `data_sha256` exposed that the underlying CSV changed.
- **Ask:**
  - Q: How do Git, DVC, and MLflow divide responsibility? — A: Git versions code & pointers; DVC versions data & pipeline stages; MLflow tracks experiment params, metrics, artifacts, and model versions.
- **Done when:** they can trace a production fraud model back to both its `git_sha` and `data_sha256`.

### Beat 2.5 — Feature Engineering Parity (`fraud_system/features.py`)
- **Slides:** 35–36, 44–48, 53, 178 · NEW slide: "Preventing training-serving skew"
- **Say:**
  - **Training-serving skew** happens when training notebooks compute a feature one way (e.g., `log1p(amount)`) and the serving API computes it slightly differently (e.g., `log(amount)` or different `is_night` hours).
  - Fix: put feature transformations in **one shared module** (`fraud_system/features.py`) imported by both `train.py` and `serve.py`.
- **Demo (run: agent):** inspect `fraud_system/features.py` and show both `train.py` and `serve.py` importing `engineer_features`.
  ```bash
  cat fraud_system/features.py            # PowerShell: Get-Content fraud_system/features.py
  python -c "from fraud_system.features import RAW_FEATURES, ENGINEERED_FEATURES; print('raw:', len(RAW_FEATURES), 'engineered:', len(ENGINEERED_FEATURES))"
  ```
  **Point out:** 8 raw transaction fields expand deterministically into 12 engineered features (`log_amount`, `amount_per_tx_24h`, `is_night`, `high_risk_intl`). Both `train.py` and `serve.py` call the exact same `engineer_features()` function.
- **Ask:**
  - Q: What is training-serving skew, and how does `fraud_system/features.py` prevent it? — A: Divergence between how features are computed in training vs inference; sharing one transformation module guarantees identical feature math.
- **Done when:** they can name the 4 engineered features and where they are shared.

---

## Exercise (candidates, ~25 min)
1. Read [dvc.yaml](../../dvc.yaml) and [params.yaml](../../params.yaml). Predict which stages will run if you change `model.C` from `1.0` to `2.0`, then temporarily change it, run `dvc repro`, and observe which stages execute vs skip.
2. Restore `model.C: 1.0` in `params.yaml` and run `dvc repro` again (notice DVC pulls cached outputs or re-verifies cleanly).
3. Inspect `fraud_system/features.py` and write a short check (or run `pytest tests/test_features_and_data.py -v`) proving `is_night` returns `1` for `hour_of_day=2` and `0` for `hour_of_day=14`.
*Stretch:* Run `python demos/m02_01_dvc_version_rollback.py --rows-v2 4000` and explain each Git and DVC command it executes.

## Done-check
1. Explain why large CSVs stay out of Git and how `.dvc` files work.
2. Describe how `git checkout` + `dvc checkout` roll a dataset back.
3. Predict which stages `dvc repro` skips vs reruns after a `params.yaml` change.
4. Explain how `data_sha256` catches silent data edits.
5. Explain training-serving skew and how `features.py` prevents it.

## Clean-up
Ensure `params.yaml` is back at `C: 1.0`, `threshold: 0.35` and `git status` shows no unintended edits to `params.yaml` or `dvc.lock`.
