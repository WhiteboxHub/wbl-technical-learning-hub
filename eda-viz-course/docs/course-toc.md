# Course Table of Contents — EDA + Data Visualization

**Story Anchor:** *The detective's first walk through the crime scene — look before you theorise.*

| # | Module | Core Topics (from Data Analysis Guide) | Runnable Script / Artifact |
| :- | :--- | :--- | :--- |
| 01 | [NumPy Foundations & Vectorized Thinking](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/course/modules/01-numpy-foundations.md) | `ndarray`, `shape`/`dtype`, indexing/slicing, broadcasting, vectorization vs. loops, `mean`/`median`/`percentile`, IQR math | `src/eda_inspector.py` |
| 02 | [Pandas Inspection & Data Cleaning](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/course/modules/02-pandas-cleaning.md) | `Series` & `DataFrame`, `info()`, `describe()`, `isna()`, `duplicated()`, `fillna()`, `drop_duplicates()`, outlier flagging | `src/eda_inspector.py`, `src/clean_and_group.py` |
| 03 | [Pandas GroupBy, Merge & Time Series](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/course/modules/03-pandas-groupby-timeseries.md) | Split-apply-combine (`groupby().agg()`), `pd.to_datetime()`, `.dt.to_period('M')`, `merge`/`concat` concepts, pivot tables | `src/clean_and_group.py` |
| 04 | [Matplotlib Core Charts & Subplots](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/course/modules/04-matplotlib-charts.md) | `Figure` vs. `Axes`, line plots, bar charts, histograms (bins, mean vs. median), scatter plots, 2×2 `plt.subplots()` | `src/visualize_matplotlib.py` |
| 05 | [Seaborn Statistical Plots & Heatmaps](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/course/modules/05-seaborn-statistical.md) | Boxplots, violin plots, KDE/distributions, `regplot`, Pearson correlation heatmaps, choosing the right chart | `src/visualize_seaborn.py` |
| 06 | [Anscombe's Quartet & EDA Capstone](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/course/modules/06-anscombe-and-capstone.md) | Why summary stats lie, Anscombe's Quartet, correlation vs. causation, gallery review, writing a 3-finding executive brief | `src/anscombe_demo.py`, `web/index.html` |

## Supporting Guides

- [Student Guide](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/docs/student-guide.md)
- [Instructor Guide](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/docs/instructor-guide.md)
- [Class-Day Quickstart](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/docs/class-day-quickstart.md)
- [WBL 4-Agent System README](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/agents/README.md)
