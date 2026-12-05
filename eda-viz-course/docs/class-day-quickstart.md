# Class-Day Quickstart (5-Minute Pre-Flight)

Run these commands 5 minutes before class starts to verify everything is green:

```bash
cd eda-viz-course
bash scripts/setup.sh
```

Expected output:
- `EDA INSPECTOR` prints `243 rows x 9 columns`, `3` duplicates, missing counts, and `2` outlier columns (`delivery_days`, `total_amount`).
- `CLEAN & GROUP PIPELINE` outputs `243 -> 240` rows, `0` missing values after imputation, and `2` outliers flagged.
- `MATPLOTLIB` and `SEABORN` scripts generate charts `01` through `09` in `reports/charts/`.
- `ANSCOMBE'S QUARTET` prints nearly identical stats for Datasets `I`–`IV` and saves `10_anscombe_quartet.png`.
- `unittest` runs all 4 tests and prints `OK`.

Start the Gallery server in a second terminal tab:

```bash
python3 -m http.server 8080
```

Open `http://localhost:8080/web/index.html` on the projector!
