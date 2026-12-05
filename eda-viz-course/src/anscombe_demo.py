"""Anscombe's Quartet Demo: Why You Must Plot Before You Theorize.

Computes summary statistics (mean, std, correlation) for all four datasets in
anscombe_quartet.csv—showing they are nearly identical—and renders a 2x2
scatter + regression-line comparison to prove why visualization is mandatory.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
ANSCOMBE_CSV = ROOT_DIR / "data" / "raw" / "anscombe_quartet.csv"
CHART_PATH = ROOT_DIR / "reports" / "charts" / "10_anscombe_quartet.png"
STATS_PATH = ROOT_DIR / "reports" / "anscombe_stats.json"


def compute_anscombe_stats(csv_path: Path = ANSCOMBE_CSV) -> dict[str, dict[str, float]]:
    """Compute identical-looking summary stats for Anscombe datasets I-IV."""
    df = pd.read_csv(csv_path)
    stats: dict[str, dict[str, float]] = {}
    for ds_name, group in df.groupby("dataset"):
        x = group["x"].to_numpy(dtype=float)
        y = group["y"].to_numpy(dtype=float)
        stats[str(ds_name)] = {
            "count": int(len(group)),
            "x_mean": round(float(np.mean(x)), 2),
            "y_mean": round(float(np.mean(y)), 2),
            "x_std": round(float(np.std(x, ddof=1)), 2),
            "y_std": round(float(np.std(y, ddof=1)), 2),
            "corr_xy": round(float(np.corrcoef(x, y)[0, 1]), 3),
        }
    return stats


def plot_anscombe(csv_path: Path = ANSCOMBE_CSV, out_path: Path = CHART_PATH) -> Path:
    """Render 2x2 scatter + regression line figure for Anscombe's Quartet."""
    df = pd.read_csv(csv_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(9, 7), sharex=True, sharey=True)
    datasets = ["I", "II", "III", "IV"]
    colors = ["#2563eb", "#10b981", "#f59e0b", "#ef4444"]

    for ax, ds, col in zip(axes.flat, datasets, colors):
        sub = df[df["dataset"] == ds]
        x = sub["x"].to_numpy(dtype=float)
        y = sub["y"].to_numpy(dtype=float)
        slope, intercept = np.polyfit(x, y, 1)
        x_line = np.linspace(3, 20, 50)

        ax.scatter(x, y, color=col, s=55, alpha=0.85, edgecolors="white")
        ax.plot(x_line, slope * x_line + intercept, color="#1e293b", linestyle="--", linewidth=1.6)
        ax.set_title(f"Dataset {ds} (mean_y={y.mean():.2f}, r={np.corrcoef(x, y)[0, 1]:.2f})", fontsize=11, fontweight="bold")
        ax.grid(True, alpha=0.25)

    fig.suptitle("Anscombe's Quartet: Identical Summary Stats, Completely Different Stories", fontsize=13, fontweight="bold")
    fig.tight_layout()
    fig.savefig(out_path, dpi=130)
    plt.close(fig)
    return out_path


def main() -> None:
    stats = compute_anscombe_stats()
    STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATS_PATH.write_text(json.dumps(stats, indent=2), encoding="utf-8")
    out_path = plot_anscombe()

    print("=== ANSCOMBE'S QUARTET ===")
    for ds, vals in stats.items():
        print(
            f"  Dataset {ds}: x_mean={vals['x_mean']}, y_mean={vals['y_mean']}, "
            f"y_std={vals['y_std']}, corr={vals['corr_xy']}"
        )
    print(f"Saved chart -> {out_path}")


if __name__ == "__main__":
    main()
