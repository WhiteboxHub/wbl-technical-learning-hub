# Module 2 — Why MLOps?

- **Story Anchor:** *The Lab Notebook vs The Factory* — A 95%-accurate model sitting on a laptop helps nobody; MLOps is the 90% of work that gets it into production and keeps it healthy.
- **Slides (`MLOPs(1).pdf`):** pp. 4–15, 17–22.
- **Time:** ~75 minutes.

## Objectives
By the end, candidates can explain what MLOps is in one plain sentence, contrast DevOps vs MLOps, and demonstrate **model staleness / drift** on the Hyderabad dataset.

---

### Beat 2.1 — ML vs MLOps (10% vs 90%)
- **Say:**
  - **ML** is about building the model. **MLOps** is about managing, automating, deploying, and monitoring the model throughout its lifetime.
  - **DevOps vs MLOps:** DevOps versions *code* and monitors *app uptime/latency*. MLOps must ALSO version *data* and *models*, and monitor *data drift* and *prediction accuracy*.
- **Ask:**
  - Q: Name two things MLOps adds on top of traditional DevOps. — A: Data/model versioning and continuous monitoring/retraining for data & concept drift.

---

### Beat 2.2 — Live Demo: When Hyderabad Prices Shift (January → December)
- **Say:**
  - In January, our model learned Hyderabad houses cost ~₹5,000/sq. ft.
  - By December (`data/seed/houses_dec_drift.csv`), prices jumped to ~₹6,500/sq. ft.
  - The code didn't crash, the server returned `200 OK`, yet every prediction is now ~24% wrong!
- **Demo (run: agent or instructor):**
  ```bash
  python3 src/monitor.py --current data/seed/houses_dec_drift.csv
  cat drift_report.json
  ```
  **Point out:** `status` is `ALERT_RETRAIN_NEEDED` and `mape_pct` jumped from ~11% to ~24%.
- **Ask:**
  - Q: Why didn't a standard HTTP health check (`/health`) catch this failure? — A: The API is up and fast (`200 OK`), but the *world* changed—only ML monitoring catches silent accuracy decay.
- **Done when:** Candidates can explain why a working API can still be a failing ML system.

## Exercise
Run `src/monitor.py` against `data/seed/houses_jan.csv` (no drift) vs `data/seed/houses_dec_drift.csv` (drift) and compare `mape_pct` and `pct_shift` in `drift_report.json`.

## Done-Check
- Can you explain DevOps vs MLOps in plain words?
- Can you show the `ALERT_RETRAIN_NEEDED` output from `monitor.py`?
