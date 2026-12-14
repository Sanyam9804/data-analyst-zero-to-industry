# Lesson 6: Pandas Basics (Series, DataFrames, Reading, Selecting, Filtering, Sorting)

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `06-pandas-basics.md`

## 1. Topic introduction
pandas is the analyst's main Python tool: a DataFrame is an Excel sheet or SQL table in code.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Read CSV, Excel and JSON
- Inspect with head, info, describe, shape, dtypes
- Select columns, filter rows with conditions, sort
- Use loc and iloc

## 3. Prerequisites
Lessons 1-5.

## 4. Concept explanation
- **Read:** `pd.read_csv(path)`, `pd.read_excel(path, sheet_name=...)`, `pd.read_json(path)`. Options: `parse_dates=[...]`, `usecols`, `dtype`, `na_values`.
- **Inspect:** `df.head()`, `df.shape`, `df.info()`, `df.describe()`, `df.dtypes`, `df['col'].value_counts()`, `df.isna().sum()`.
- **Select:** `df['col']` (Series), `df[['a','b']]` (DataFrame), `df.loc[rows, cols]` (labels/conditions), `df.iloc[0:5, 0:3]` (positions).
- **Filter:** `df[df.revenue > 1000]`; combine with `&`, `|`, `~` and brackets: `df[(df.region == 'North') & (df.revenue > 1000)]`; `.isin([...])`, `.between(a, b)`, `.str.contains('x')`.
- **Sort:** `df.sort_values(['region','revenue'], ascending=[True, False])`.
- **New columns:** `df['margin'] = df.revenue - df.cost`.
- SQL mapping: `SELECT` -> column selection, `WHERE` -> boolean mask, `ORDER BY` -> sort_values.

## 5. Why it is important
It replaces repetitive Excel work and scales to millions of rows.

## 6. Real-world business example
Load sales_flat.csv, filter Electronics in the West, sort by revenue.

## 7. Syntax or formula
df = pd.read_csv(path, parse_dates=['order_date'])
df[(df.region == 'West') & (df.category == 'Electronics')].sort_values('revenue', ascending=False)

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
print(s.shape)
print(s[['order_id', 'category', 'revenue']].head(3))
west = s[(s.region == 'West') & (s.category == 'Electronics')]
print(len(west), round(west.revenue.sum()))
print(west.sort_values('revenue', ascending=False)[['order_id', 'revenue']].head(3))
print(s.loc[s.revenue > 40000, ['order_id', 'product_name', 'revenue']].head(3))
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load with dates parsed. |
| `print(s.shape)` | Rows and columns. |
| `print(s[['order_id', 'category', 'revenue']].head(3))` | Pick three columns, first rows. |
| `west = s[(s.region == 'West') & (s.category == 'Electronics')]` | Boolean filter with two conditions. |
| `print(len(west), round(west.revenue.sum()))` | Count and total. |
| `print(west.sort_values('revenue', ascending=False)[['order_id', 'revenue']].head(3))` | Top three lines. |
| `print(s.loc[s.revenue > 40000, ['order_id', 'product_name', 'revenue']].head(3))` | loc with a condition and a column list. |

## 9. Practical exercise
How many Returned lines are there in sales_flat and what is their total revenue?

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
(20990, 18)
   order_id     category  revenue
0      1001  Electronics  8909.00
1      1001      Fashion   474.05
2      1001       Sports  2839.00
1219 7715683
       order_id  revenue
10377      6953  43059.0
18868     11790  43059.0
2879       2656  43059.0
     order_id            product_name   revenue
64       1032    Zenix Headphones 022  43059.00
300      1179  Pulsar Smart Watch 007  40209.00
866      1517    Zenix Headphones 022  40906.05
```

**Practical exercise - what your answer should produce:**

```text
1155 2546382.65
```

## 11. Common mistakes
- Using and/or instead of &/| in conditions.
- Missing brackets around conditions.
- Chained assignment warnings (use .loc).
- Forgetting parse_dates.

## 12. Best practices
- Inspect before analysing.
- Use .copy() when making a modified subset.

## 13. Beginner questions
1. How do you see the first rows?

## 14. Intermediate questions
1. loc vs iloc?

## 15. Advanced questions
1. Why use & not 'and' in filters?

## 16. Interview questions
1. How do you count missing values per column?

## 17. Detailed solutions
**Practical exercise**

```python
s = pd.read_csv(D+'sales_flat.csv')
r = s[s.status == 'Returned']
print(len(r), round(r.revenue.sum(), 2))
```
Boolean mask then aggregate.

**Beginner questions**

1. df.head().

**Intermediate questions**

1. loc uses labels/conditions; iloc uses integer positions.

**Advanced questions**

1. pandas compares element-wise; & works on Series, 'and' does not.

**Interview questions**

1. df.isna().sum().

## 18. Completion checklist
- [ ] I can read CSV, Excel and JSON
- [ ] I can inspect with head, info, describe, shape, dtypes
- [ ] I can select columns, filter rows with conditions, sort
- [ ] I can use loc and iloc
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
