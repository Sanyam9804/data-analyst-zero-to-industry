# Lesson 5: CALCULATE, FILTER, ALL, ALLEXCEPT, REMOVEFILTERS and Context Transition

> Module: 05-POWER-BI | Lesson file: `05-dax-calculate-filters.md`

## 1. Topic introduction
CALCULATE is the most important DAX function: it changes filter context.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use CALCULATE with filter arguments
- Use FILTER, ALL, ALLEXCEPT, REMOVEFILTERS
- Compute percent of total and ranking
- Explain context transition

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

- `CALCULATE(<expression>, <filter1>, <filter2>, ...)` evaluates the expression after modifying the filter context. Boolean filters are shortcuts: `fact_sales[channel] = "Website"`.
- `FILTER(table, condition)` returns rows; use for complex conditions: `CALCULATE([Net Revenue], FILTER(fact_sales, fact_sales[quantity] > 1))`.
- `ALL(table or column)` removes filters; `REMOVEFILTERS(...)` (clearer, same effect); `ALLEXCEPT(table, col1, ...)` removes all filters except those columns; `ALLSELECTED` respects outside slicers.
- **% of total:** `DIVIDE([Net Revenue], CALCULATE([Net Revenue], REMOVEFILTERS(dim_product)))`.
- **Ranking:** `RANKX(ALL(dim_product[category]), [Net Revenue])`.
- **Context transition:** when CALCULATE (or a measure) is evaluated inside a row context, the current row becomes a filter. This is why a measure referenced in a calculated column works per row.

## 5. Why it is important
Percent of total, comparisons to a benchmark and ranking all need CALCULATE.

## 6. Real-world business example
Share of each category in total revenue even when a category slicer is applied.

## 7. Syntax or formula
CALCULATE(<measure>, <filter>, ...)
REMOVEFILTERS(dim_product)
RANKX(ALL(col), [Measure])

## 8. Step-by-step demonstration
**The code**

```text
Website Revenue = CALCULATE([Net Revenue], fact_sales[channel] = "Website")
Total All Products = CALCULATE([Net Revenue], REMOVEFILTERS(dim_product))
% of Total = DIVIDE([Net Revenue], [Total All Products])
Category Rank = RANKX(ALL(dim_product[category]), [Net Revenue], , DESC)
```

**Line by line**

| Line | What it does |
|---|---|
| `Website Revenue = CALCULATE([Net Revenue], fact_sales[channel] = "Website")` | Revenue only for Website, regardless of the channel on the visual. |
| `Total All Products = CALCULATE([Net Revenue], REMOVEFILTERS(dim_product))` | Grand total ignoring product filters. |
| `% of Total = DIVIDE([Net Revenue], [Total All Products])` | Each row's share of the total. |
| `Category Rank = RANKX(ALL(dim_product[category]), [Net Revenue], , DESC)` | 1 = highest revenue category. |

## 9. Practical exercise
Create [Website Revenue] and [Website Share %] = Website Revenue / Net Revenue. What is Website's share of total?

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
Website share 0.301
```

**Practical exercise - what your answer should produce:**

```text
Website share 0.301
```

## 11. Common mistakes
- Using FILTER over whole tables when a boolean filter is enough (slower).
- ALL(fact) instead of ALL(column) removing too much.
- Not understanding that visual filters still apply unless removed.

## 12. Best practices
- Prefer boolean filter arguments.
- Use VAR for readability.

## 13. Beginner questions
1. What does CALCULATE do?

## 14. Intermediate questions
1. ALL vs ALLEXCEPT?

## 15. Advanced questions
1. What is context transition?

## 16. Interview questions
1. How do you compute % of total?

## 17. Detailed solutions
**Practical exercise**

```text
As the demo: DIVIDE([Website Revenue],[Net Revenue]).
```
Matches the value computed below.

**Beginner questions**

1. Evaluates an expression in a modified filter context.

**Intermediate questions**

1. ALL removes all filters from a table/column; ALLEXCEPT removes all except the listed columns.

**Advanced questions**

1. A row context becomes an equivalent filter context when CALCULATE is applied.

**Interview questions**

1. DIVIDE(value in context, CALCULATE(value, REMOVEFILTERS(dimension))).

## 18. Completion checklist
- [ ] I can use CALCULATE with filter arguments
- [ ] I can use FILTER, ALL, ALLEXCEPT, REMOVEFILTERS
- [ ] I can compute percent of total and ranking
- [ ] I can explain context transition
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
