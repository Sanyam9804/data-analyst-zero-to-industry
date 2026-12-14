# Lesson 4: Descriptive, Diagnostic, Predictive and Prescriptive Analytics

> Module: 01-DATA-ANALYTICS-FUNDAMENTALS | Lesson file: `04-four-types-of-analytics.md`

## 1. Topic introduction
Analytics questions come in four flavours. Knowing which one you are being asked tells you which method to use.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define the four types of analytics
- Match a business question to its type
- Show a simple example of each using real data
- Explain which types a junior analyst mainly performs

## 3. Prerequisites
None - this lesson starts from zero.

## 4. Concept explanation
| Type | Question | Example | Typical method |
|---|---|---|---|
| **Descriptive** | What happened? | Revenue by year | Aggregation, charts, KPIs |
| **Diagnostic** | Why did it happen? | Why did 2025 revenue grow? Which category/region drove it? | Drill-down, comparisons, correlation |
| **Predictive** | What will probably happen? | Next quarter's sales | Trend, regression, forecasting |
| **Prescriptive** | What should we do? | Which products to discount, how much stock to order | Rules, optimisation, experiments |

Junior analysts work mostly in **descriptive and diagnostic**; predictive/prescriptive are growth areas. Machine learning is optional for entry-level roles.

## 5. Why it is important
A stakeholder who asks 'why' needs diagnostic work, not another dashboard of 'what'. Matching the question to the type avoids wasted work.

## 6. Real-world business example
Descriptive: Delivered orders fell 3% in March. Diagnostic: the drop is only in the North region after a courier change. Predictive: if unchanged, April will fall another 3%. Prescriptive: switch courier back for North and monitor weekly.

## 7. Syntax or formula
Growth % = (This period - Previous period) / Previous period x 100
Contribution % = Segment change / Total change x 100

## 8. Step-by-step demonstration
**The code**

```sql
WITH yearly AS (
  SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, p.category,
         SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1, 2)
SELECT category,
       ROUND(MAX(revenue) FILTER (WHERE yr=2025) - MAX(revenue) FILTER (WHERE yr=2024)) AS change_2025_vs_2024
FROM yearly GROUP BY category ORDER BY change_2025_vs_2024 DESC;
```

**Line by line**

| Line | What it does |
|---|---|
| `WITH yearly AS (` | Start a CTE (temporary named result) holding revenue per year and category. |
| `  SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, p.category,` | Pull the year from the order date; keep category. |
| `         SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS revenue` | Revenue per group. |
| `  FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Join lines to orders (date) and products (category). |
| `  WHERE o.status <> 'Cancelled'` | Cancelled orders are not revenue. |
| `  GROUP BY 1, 2)` | Group by the 1st and 2nd selected columns. |
| `SELECT category,` | Diagnostic view per category... |
| `       ROUND(MAX(revenue) FILTER (WHERE yr=2025) - MAX(revenue) FILTER (WHERE yr=2024)) AS change_2025_vs_2024` | ...change in revenue 2025 vs 2024: which category drove growth? |
| `FROM yearly GROUP BY category ORDER BY change_2025_vs_2024 DESC;` | Biggest contributors first. |

## 9. Practical exercise
Descriptive: compute total revenue per year. Diagnostic: which region contributed most to 2025's growth over 2024? (Use the `sales_flat.csv` data in pandas.)

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
      category      | change_2025_vs_2024 
--------------------+---------------------
 Electronics        |             2473093
 Home & Kitchen     |              586570
 Fashion            |              483798
 Beauty             |              111830
 Sports             |               80096
 Books & Stationery |               64402
(6 rows)
```

**Practical exercise - what your answer should produce:**

```text
yr
2023    13873157.0
2024    16955676.0
2025    20755466.0
Name: revenue, dtype: float64
region
South      1432008.0
West       1280334.0
North       798209.0
Central     212247.0
East         76991.0
dtype: float64
```

## 11. Common mistakes
- Giving a descriptive answer to a 'why' question.
- Predicting without checking that history is stable.
- Recommending actions that the data does not support.

## 12. Best practices
- Label each slide/insight with the question type.
- Move from descriptive to diagnostic by slicing one dimension at a time.
- State the uncertainty on predictions.

## 13. Beginner questions
1. Which type answers 'What happened?'
2. Which answers 'What should we do?'

## 14. Intermediate questions
1. Revenue fell 8%. Give one diagnostic question you would ask.

## 15. Advanced questions
1. Revenue grew 22% but profit grew 18%. Which analysis type explains the gap and what would you check?

## 16. Interview questions
1. Explain the four types of analytics with one example each.
2. Is machine learning required to be a data analyst?

## 17. Detailed solutions
**Practical exercise**

```python
f = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
f['yr'] = f.order_date.dt.year
print(f.groupby('yr').revenue.sum().round(0))
r = f.pivot_table(index='region', columns='yr', values='revenue', aggfunc='sum')
print((r[2025] - r[2024]).round(0).sort_values(ascending=False))
```
First block is descriptive (what), second is diagnostic (where growth came from).

**Beginner questions**

1. Descriptive.
2. Prescriptive.

**Intermediate questions**

1. Which category/region/channel/customer segment caused the drop, and did price, volume or mix change?

**Advanced questions**

1. Diagnostic: compare margin by category, discount levels and cost changes; check mix shift to lower-margin products.

**Interview questions**

1. Use the same business story: what happened, why, what next, what to do.
2. No. Entry-level analysts mainly do descriptive/diagnostic work with SQL, Excel/BI and Python; ML is an optional growth area.

## 18. Completion checklist
- [ ] I can define the four types of analytics
- [ ] I can match a business question to its type
- [ ] I can show a simple example of each using real data
- [ ] I can explain which types a junior analyst mainly performs
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
