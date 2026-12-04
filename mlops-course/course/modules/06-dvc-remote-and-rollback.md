# Module 6 — DVC Remote Storage & Rollback

- **Story Anchor:** *The Cloud Warehouse & Time Machine* — Keeping data only on your laptop is a single point of failure; a DVC remote (S3 / MinIO / shared storage) lets your whole team pull any version on demand.
- **Slides (`MLOPs(1).pdf`):** pp. 29, 56, 104, 217–219.
- **Time:** ~75 minutes.

## Objectives
By the end, candidates can configure a DVC remote, run `dvc push` / `dvc pull`, and roll back a bad V3 model/dataset to V2 using `git checkout` + `dvc checkout`.

---

### Beat 6.1 — Configuring Remote Storage (`dvc remote add`, `dvc push`, `dvc pull`)
- **Say:**
  - Local DVC cache only lives on your laptop. If your laptop crashes or a teammate clones the repo, they have `.dvc` pointer files without the actual CSVs.
  - A **DVC Remote** (Amazon S3, GCS, Azure Blob, MinIO, or a shared folder) stores the actual data artifacts.
- **Demo (run: instructor):**
  ```bash
  # Local folder remote (works offline) OR MinIO S3 (:9000)
  dvc remote add -d localstore /tmp/mlops-dvc-remote
  dvc push
  ```
  **Point out:** `git push` sends code + `.dvc` files to GitHub; `dvc push` sends data to S3/remote. Teammates run `git pull` + `dvc pull`.
- **Ask:**
  - Q: A teammate runs `git clone` and sees `houses.csv.dvc` but no `houses.csv`. What command gets the data? — A: `dvc pull`.

---

### Beat 6.2 — Rolling Back V3 (Bad March Data) → V2 (Best February Data)
- **Say:**
  - In production, V3 (March) degraded accuracy. We need V2 (February) back—*both* code and data.
  - Two-step time travel: `git checkout <v2-commit-or-tag>` restores the `.dvc` pointer; `dvc checkout` restores the exact February `houses.csv` bytes!
- **Ask:**
  - Q: Why isn't `git checkout v2` alone enough to restore the February dataset? — A: Git only restores `houses.csv.dvc` (the pointer); `dvc checkout` swaps the actual `houses.csv` file from cache.
- **Done when:** Candidates can execute and explain the `git checkout` + `dvc checkout` rollback flow.

## Exercise
1. Configure a DVC remote (`/tmp/mlops-dvc-remote` or MinIO S3).
2. Commit & push V1 (Jan), V2 (Feb), and V3 (Mar) with tags `v1`, `v2`, `v3`.
3. Roll back from `v3` to `v2` (`git checkout v2 && dvc checkout`) and verify `houses.csv` row count matches February (303 rows).

## Done-Check
- Can you explain `dvc push` vs `git push` and `dvc checkout` vs `git checkout`?
