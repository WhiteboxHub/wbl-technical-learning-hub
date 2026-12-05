# Module 4 — Git Basics for ML

- **Story Anchor:** *The Time-Travelling Workshop* — Every commit is a save point; `.gitignore` keeps heavy raw materials out of the blueprint drawer.
- **Slides (`MLOPs(1).pdf`):** pp. 22, 105, 218.
- **Time:** ~60 minutes.

## Objectives
By the end, candidates can stage, commit, and tag code and `params.yaml` changes in Git, and explain why large CSVs and `.pkl` files belong in `.gitignore`.

---

### Beat 4.1 — What Goes in Git (and What Doesn't)
- **Say:**
  - Git is built for small text files: `src/*.py`, `params.yaml`, `dvc.yaml`, `requirements.txt`, and tiny `.dvc` pointer files.
  - Git is **not** built for 10 GB CSVs or binary `.pkl` models—storing them directly bloats history forever.
- **Demo (run: instructor):**
  ```bash
  cat .gitignore
  git status
  ```
  **Point out:** `models/*.pkl`, `data/processed/`, and `mlruns/` are ignored by Git.
- **Ask:**
  - Q: Why is putting a 5 GB dataset in Git a bad idea? — A: Every clone downloads every historical version of that 5 GB file, making the repo huge and slow.
- **Done when:** Candidates can read `.gitignore` and explain why each ML artifact is excluded.

## Exercise
Inspect `params.yaml` and `.gitignore`. Explain which files in `mlops-course/` should be committed to Git vs tracked by DVC.

## Done-Check
- Can you explain working tree vs staging area vs commit history?
