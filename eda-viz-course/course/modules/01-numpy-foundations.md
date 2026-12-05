# Module 01: NumPy Foundations & Vectorized Thinking

> **Story:** Imagine you are counting cash at 240 registers. You could walk to each register one by one with a notebook (a Python `for` loop), OR you could press one button that sums all 240 registers at the exact same instant (NumPy vectorization).

## What You Learn (Data Analysis Guide: NumPy)

1. **`ndarray` & Attributes:** A NumPy array holds elements of a single type (`dtype`) in contiguous memory, making `.shape`, `.ndim`, and `.dtype` fast to inspect.
2. **Indexing & Slicing:** Grabbing subsets without copying data (`arr[0:5]`, boolean masks like `arr[arr > 100]`).
3. **Broadcasting & Vectorization:** Applying `prices * (1 - discounts / 100)` across an entire column at C-speed with zero Python loops.
4. **Summary & Percentile Math:** `np.mean()`, `np.median()`, `np.std()`, `np.percentile(clean, 25)`, and `np.corrcoef(x, y)`.

## In This Repo: How `src/eda_inspector.py` Uses NumPy

In `detect_iqr_outliers()` inside [eda_inspector.py](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/src/eda_inspector.py):

```python
q1 = float(np.percentile(clean, 25))
q3 = float(np.percentile(clean, 75))
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
```

Why IQR instead of `mean ± 3 * std`? Because a single `$95,000` typo inflates the standard deviation so much that it hides smaller outliers! `Q1` and `Q3` (the middle 50% of orders) stay calm even when extreme values exist.

## Try This Now

Run the inspector and check which two columns trigger the 1.5×IQR alarm:

```bash
python3 src/eda_inspector.py
```

## Done-Check

- Why does `np.percentile()` give a safer outlier threshold than `np.std()` when a dataset has a `$95,000` typo?
- What is the difference between a Python `list` and a NumPy `ndarray` when multiplying every price by `0.9`?
