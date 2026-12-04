# Module 5 — DVC Fundamentals

- **Story Anchor:** *The Luggage Tag (Hash Pointer)* — You don't carry a 20 kg suitcase into the ticket counter (Git); you hand over a tiny claim ticket (`houses.csv.dvc`) with a unique barcode (MD5 hash).
- **Slides (`MLOPs(1).pdf`):** pp. 30, 56–57, 218–219.
- **Time:** ~75 minutes.

## Objectives
By the end, candidates can initialize DVC, track `data/raw/houses.csv` with `dvc add`, and read the generated `.dvc` pointer file.

---

### Beat 5.1 — How `dvc add` Works
- **Say:**
  - When you run `dvc add data/raw/houses.csv`:
    1. DVC computes an **MD5 hash** of `houses.csv`.
    2. It stores the actual file in `.dvc/cache/`.
    3. It adds `data/raw/houses.csv` to `data/raw/.gitignore`.
    4. It creates a tiny YAML pointer file: `data/raw/houses.csv.dvc`.
  - Git tracks the tiny `.dvc` file—never the huge CSV.
- **Demo (run: instructor):**
  ```bash
  dvc init
  dvc add data/raw/houses.csv
  cat data/raw/houses.csv.dvc
  ```
  **Point out:** The `md5:` hash and `size:` inside `houses.csv.dvc`.
- **Ask:**
  - Q: What does `houses.csv.dvc` actually store? — A: Metadata (the MD5 hash, size, and path), not the dataset rows themselves.
  - Q: Why does `dvc add` update `.gitignore`? — A: So you don't accidentally `git add` the large dataset into Git.
- **Done when:** Candidates can explain `.dvc` pointer files and `.dvc/cache/`.

## Exercise
1. Initialize DVC (`dvc init`) in a practice copy or your repo.
2. Track `data/raw/houses.csv` with `dvc add`.
3. Commit `houses.csv.dvc` and `.gitignore` to Git, then switch to February data (`bash scripts/switch-data.sh feb`), run `dvc add data/raw/houses.csv`, and compare `git diff data/raw/houses.csv.dvc`.

## Done-Check
- Can you explain what happens on disk when you run `dvc add`?
