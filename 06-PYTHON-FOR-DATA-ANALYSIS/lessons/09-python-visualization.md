# Lesson 9: Data Visualisation with Matplotlib and Seaborn

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `09-python-visualization.md`

## 1. Topic introduction
Charts reveal patterns that tables hide; learn the standard set and when to use each.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create line, bar, histogram, scatter, box plots and heatmaps
- Label and style charts
- Plot a correlation matrix
- Save figures

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
- **Matplotlib** (low level): `fig, ax = plt.subplots(figsize=(8,4)); ax.plot(x, y); ax.set_title(...); ax.set_xlabel(...); plt.tight_layout(); plt.savefig('x.png', dpi=150)`.
- **Seaborn** (high level, pandas friendly): `sns.histplot(df.col, bins=30)`, `sns.barplot(data=df, x='region', y='revenue', estimator='sum')`, `sns.boxplot(data=df, x='category', y='revenue')`, `sns.scatterplot`, `sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', center=0)`.
- Choose: distribution -> histogram/box; comparison -> bar; trend -> line; relationship -> scatter; correlations -> heatmap.
- Rules: title states the point, labelled axes with units, sorted bars, limited colours, no clutter. Use `plt.show()` in notebooks; use `matplotlib.use('Agg')` in scripts without a display.

## 5. Why it is important
Insight communication depends on clear charts.

## 6. Real-world business example
Monthly revenue line + category bar for a report.

## 7. Syntax or formula
sns.histplot(data=df, x='col'); plt.savefig('chart.png')

## 8. Step-by-step demonstration
**The code**

```python
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
m = s.resample('MS', on='order_date').revenue.sum() / 1e6
fig, ax = plt.subplots(figsize=(8, 3.5))
ax.plot(m.index, m.values, marker='o'); ax.set_title('Monthly revenue (Rs. million)'); ax.set_ylabel('Rs. million')
fig.tight_layout(); fig.savefig('monthly_revenue.png', dpi=120)
print('saved', round(m.max(), 2), m.idxmax().strftime('%b %Y'))
```

**Line by line**

| Line | What it does |
|---|---|
| `import matplotlib; matplotlib.use('Agg')` | Non-interactive backend (works in scripts). |
| `import matplotlib.pyplot as plt` | Import pyplot. |
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load. |
| `m = s.resample('MS', on='order_date').revenue.sum() / 1e6` | Monthly revenue in millions. |
| `fig, ax = plt.subplots(figsize=(8, 3.5))` | Create a canvas. |
| `ax.plot(m.index, m.values, marker='o'); ax.set_title('Monthly revenue (Rs. million)'); ax.set_ylabel('Rs. million')` | Draw and label. |
| `fig.tight_layout(); fig.savefig('monthly_revenue.png', dpi=120)` | Save the figure to a file. |
| `print('saved', round(m.max(), 2), m.idxmax().strftime('%b %Y'))` | Best month printed for a text check. |

## 9. Practical exercise
Create a histogram of `revenue` (clip at the 99th percentile) and a boxplot of revenue by category. State what the shapes tell you.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
saved 2.29 Nov 2025
```

**Practical exercise - what your answer should produce:**

```text
3.55
```

## 11. Common mistakes
- Pie charts with many slices.
- Truncated bar axes.
- Unlabelled axes.
- Too many colours.

## 12. Best practices
- Annotate the key point.
- Consistent palette.
- Export at 150 dpi for reports.

## 13. Beginner questions
1. Which chart for trend?

## 14. Intermediate questions
1. Why histogram?

## 15. Advanced questions
1. What does a boxplot show?

## 16. Interview questions
1. How do you save a chart?

## 17. Detailed solutions
**Practical exercise**

```python
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, seaborn as sns
s = pd.read_csv(D+'sales_flat.csv')
clip = s.revenue.clip(upper=s.revenue.quantile(.99))
sns.histplot(clip, bins=40); plt.savefig('hist.png')
print(round(clip.skew(),2))
```
Right-skewed distribution: most lines are small, a few large (see skew).

**Beginner questions**

1. Line.

**Intermediate questions**

1. Shows the distribution shape.

**Advanced questions**

1. Median, quartiles, whiskers and outliers.

**Interview questions**

1. plt.savefig('file.png', dpi=150).

## 18. Completion checklist
- [ ] I can create line, bar, histogram, scatter, box plots and heatmaps
- [ ] I can label and style charts
- [ ] I can plot a correlation matrix
- [ ] I can save figures
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
