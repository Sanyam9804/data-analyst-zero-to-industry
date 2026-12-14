# Lesson 8: GroupBy, Merge, Pivot, DateTime and String Operations

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `08-pandas-groupby-merge-time.md`

## 1. Topic introduction
Summarise, combine and reshape data: the pandas equivalent of GROUP BY, JOIN and pivot tables.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Group and aggregate with groupby/agg
- Merge, join and concat DataFrames
- Create pivot tables and crosstabs
- Work with datetime (resample, dt accessor)
- Export results

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
- **GroupBy:** `df.groupby('region').revenue.sum()`; several metrics: `df.groupby(['region','category']).agg(revenue=('revenue','sum'), orders=('order_id','nunique'), avg=('revenue','mean'))`; `.reset_index()`; `.transform('sum')` keeps row count (for % of group).
- **Merge:** `a.merge(b, on='key', how='left')` (inner/left/right/outer); `validate='m:1'` catches duplicate keys; `pd.concat([a, b])` stacks.
- **Pivot:** `pd.pivot_table(df, index='region', columns='year', values='revenue', aggfunc='sum')`; `pd.crosstab(a, b, normalize='index')`.
- **DateTime:** `df.date.dt.year/month/day_name()`, `df.set_index('date').resample('M').revenue.sum()`, `pd.Grouper(freq='M')`.
- **Export:** `df.to_csv(path, index=False)`, `to_excel`, `to_json`.

## 5. Why it is important
These five operations produce nearly every business table and chart.

## 6. Real-world business example
Revenue by region and year, merged with targets, exported to Excel.

## 7. Syntax or formula
df.groupby(keys).agg(name=('col','func'))
a.merge(b, on='key', how='left')
df.resample('M', on='date')

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
s['year'] = s.order_date.dt.year
g = s.groupby(['year', 'region']).agg(revenue=('revenue', 'sum'), orders=('order_id', 'nunique')).reset_index()
print(g.head(5).round(0))
p = s.pivot_table(index='region', columns='year', values='revenue', aggfunc='sum')
print((p[2025] / p[2024] - 1).round(3))
m = s.resample('MS', on='order_date').revenue.sum()
print(m.tail(3).round(0))
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load. |
| `s['year'] = s.order_date.dt.year` | Extract year. |
| `g = s.groupby(['year', 'region']).agg(revenue=('revenue', 'sum'), orders=('order_id', 'nunique')).reset_index()` | Two metrics per year and region. |
| `print(g.head(5).round(0))` | First rows. |
| `p = s.pivot_table(index='region', columns='year', values='revenue', aggfunc='sum')` | Region x year matrix. |
| `print((p[2025] / p[2024] - 1).round(3))` | Growth by region. |
| `m = s.resample('MS', on='order_date').revenue.sum()` | Monthly revenue series. |
| `print(m.tail(3).round(0))` | Last three months. |

## 9. Practical exercise
Compute revenue share (%) of each category within each region using groupby + transform.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
   year   region    revenue  orders
0  2023  Central  1280034.0     305
1  2023     East  1447364.0     291
2  2023    North  3357373.0     749
3  2023    South  4427924.0     954
4  2023     West  3360461.0     781
region
Central    0.190
East       0.043
North      0.190
South      0.267
West       0.285
dtype: float64
order_date
2025-10-01    2051606.0
2025-11-01    2286992.0
2025-12-01    2110352.0
Freq: MS, Name: revenue, dtype: float64
```

**Practical exercise - what your answer should produce:**

```text
    region            category     revenue  share
2  Central         Electronics  2033576.35   54.7
3  Central             Fashion   666707.55   17.9
4  Central      Home & Kitchen   576479.65   15.5
5  Central              Sports   197525.10    5.3
0  Central              Beauty   142332.10    3.8
1  Central  Books & Stationery   104211.00    2.8
```

## 11. Common mistakes
- Merging on non-unique keys (row explosion).
- Forgetting reset_index.
- Averaging averages.
- Timezone/date format confusion.

## 12. Best practices
- Use validate in merge.
- Check row counts after joins.
- Use named aggregation.

## 13. Beginner questions
1. How do you count unique customers per region?

## 14. Intermediate questions
1. inner vs left merge?

## 15. Advanced questions
1. What does transform do?

## 16. Interview questions
1. pivot_table vs groupby?

## 17. Detailed solutions
**Practical exercise**

```python
s = pd.read_csv(D+'sales_flat.csv')
g = s.groupby(['region','category']).revenue.sum().reset_index()
g['share'] = (100*g.revenue/g.groupby('region').revenue.transform('sum')).round(1)
print(g.sort_values(['region','share'], ascending=[True,False]).head(6))
```
transform returns the region total on every row, so division gives the share.

**Beginner questions**

1. groupby('region').customer_id.nunique().

**Intermediate questions**

1. inner keeps matches; left keeps all left rows.

**Advanced questions**

1. Returns a result aligned to the original rows, e.g., group totals for percentages.

**Interview questions**

1. pivot_table reshapes with columns; groupby returns long format.

## 18. Completion checklist
- [ ] I can group and aggregate with groupby/agg
- [ ] I can merge, join and concat DataFrames
- [ ] I can create pivot tables and crosstabs
- [ ] I can work with datetime (resample, dt accessor)
- [ ] I can export results
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
