# Lesson 4: DAX Basics (Calculated Columns, Measures, Aggregations, Row vs Filter Context)

> Module: 05-POWER-BI | Lesson file: `04-dax-basics-measures.md`

## 1. Topic introduction
DAX is the formula language of Power BI. Measures calculate on the fly in the current filter context.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Distinguish calculated columns and measures
- Write SUM, AVERAGE, COUNT, DISTINCTCOUNT, DIVIDE, IF, SWITCH measures
- Explain row context and filter context
- Use iterators SUMX, AVERAGEX, COUNTX and RELATED

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

- **Calculated column:** computed row by row at refresh and stored (uses *row context*). **Measure:** computed at query time for whatever the visual filters (uses *filter context*). Prefer measures for numbers you aggregate.
- **Filter context** = the filters from slicers, visual axes, rows/columns of a matrix. The same measure gives different values per cell.
- **Aggregators:** `SUM`, `AVERAGE`, `MIN`, `MAX`, `COUNT`, `COUNTROWS`, `DISTINCTCOUNT`.
- **Iterators (X functions):** `SUMX(table, expression)` evaluates the expression for each row, then sums: `SUMX(fact_sales, fact_sales[quantity]*fact_sales[unit_price])`. `AVERAGEX`, `COUNTX`, `MAXX`.
- **RELATED(col)** fetches a column from the one-side table in row context; `RELATEDTABLE` goes the other way.
- **DIVIDE(a, b, alt)** safe division. **IF**, **SWITCH(TRUE(), cond1, v1, cond2, v2, default)**.
- Naming: measures `[Total Revenue]`, columns `Table[Column]`. Keep measures in a dedicated `_Measures` table.

## 5. Why it is important
All KPIs on a dashboard are DAX measures; context is the concept interviewers probe most.

## 6. Real-world business example
[Average Order Value] = DIVIDE([Net Revenue], [Orders]) changes as you filter by region, month or channel with no extra code.

## 7. Syntax or formula
Measure = expression
Total Revenue = SUM(fact_sales[net_revenue])
Margin % = DIVIDE([Total Profit], [Total Revenue])

## 8. Step-by-step demonstration
**The code**

```text
Net Revenue = CALCULATE(SUM(fact_sales[net_revenue]), fact_sales[status] <> "Cancelled")
Orders = CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> "Cancelled")
AOV = DIVIDE([Net Revenue], [Orders])
Profit = CALCULATE(SUM(fact_sales[profit]), fact_sales[status] <> "Cancelled")
Margin % = DIVIDE([Profit], [Net Revenue])
```

**Line by line**

| Line | What it does |
|---|---|
| `Net Revenue = CALCULATE(SUM(fact_sales[net_revenue]), fact_sales[status] <> "Cancelled")` | Sum revenue after removing cancelled orders (CALCULATE changes the filter context). |
| `Orders = CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> "Cancelled")` | Unique non-cancelled orders. |
| `AOV = DIVIDE([Net Revenue], [Orders])` | Average order value; DIVIDE avoids divide-by-zero. |
| `Profit = CALCULATE(SUM(fact_sales[profit]), fact_sales[status] <> "Cancelled")` | Profit for valid orders. |
| `Margin % = DIVIDE([Profit], [Net Revenue])` | Ratio of two measures - format as percentage. |

## 9. Practical exercise
Write measures for Net Revenue, Orders, AOV, Profit and Margin %; put them on cards. What should the cards show with no filters?

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
Net Revenue 51584298.55
Orders 11401
AOV 4524.54
Profit 12008575.97
Margin % 0.2328
```

**Practical exercise - what your answer should produce:**

```text
Net Revenue 51584298.55
Orders 11401
AOV 4524.54
Profit 12008575.97
Margin % 0.2328
```

## 11. Common mistakes
- Using calculated columns for aggregations.
- Dividing with `/` instead of DIVIDE.
- Forgetting to exclude cancelled orders consistently.
- Putting measures on the wrong table.

## 12. Best practices
- Build base measures once and reuse them.
- Format measures (currency, %).
- Comment complex DAX with //.

## 13. Beginner questions
1. Measure vs calculated column?

## 14. Intermediate questions
1. What does DISTINCTCOUNT do?

## 15. Advanced questions
1. Explain filter context with an example.

## 16. Interview questions
1. Difference between SUM and SUMX?

## 17. Detailed solutions
**Practical exercise**

```text
The five measures above. Expected values below.
```
Net revenue ~ 51.6 million; compare with the checksum.

**Beginner questions**

1. A measure is evaluated at query time in filter context; a calculated column is stored per row at refresh.

**Intermediate questions**

1. Counts unique values.

**Advanced questions**

1. A card shows total revenue, but in a table row for 'North' the same measure shows only North's revenue because the row filters the data.

**Interview questions**

1. SUM aggregates one column; SUMX evaluates an expression row by row then sums.

## 18. Completion checklist
- [ ] I can distinguish calculated columns and measures
- [ ] I can write SUM, AVERAGE, COUNT, DISTINCTCOUNT, DIVIDE, IF, SWITCH measures
- [ ] I can explain row context and filter context
- [ ] I can use iterators SUMX, AVERAGEX, COUNTX and RELATED
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
