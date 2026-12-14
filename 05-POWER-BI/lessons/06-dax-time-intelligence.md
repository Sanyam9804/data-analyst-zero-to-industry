# Lesson 6: Time Intelligence (YTD, MTD, QTD, Previous Year, Running Totals)

> Module: 05-POWER-BI | Lesson file: `06-dax-time-intelligence.md`

## 1. Topic introduction
Compare periods and accumulate over time with built-in time functions.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use TOTALYTD, TOTALMTD, TOTALQTD
- Use SAMEPERIODLASTYEAR and DATEADD
- Compute growth % and running totals
- Know the date-table requirements

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

Requires a **marked date table** related to the fact date column.
- `TOTALYTD([Net Revenue], dim_date[date])`; `TOTALQTD`, `TOTALMTD`. Fiscal year end: `TOTALYTD(..., "31/03")`.
- `CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))` = previous year; `DATEADD(dim_date[date], -1, MONTH)` for previous month.
- **YoY %** = `DIVIDE([Net Revenue] - [Revenue PY], [Revenue PY])`.
- **Running total:** `CALCULATE([Net Revenue], FILTER(ALL(dim_date), dim_date[date] <= MAX(dim_date[date])))`.
- **Moving average:** `AVERAGEX(DATESINPERIOD(dim_date[date], MAX(dim_date[date]), -3, MONTH), [Net Revenue])`.
- Use `VAR` to store intermediate values.

## 5. Why it is important
Period comparisons are in almost every executive dashboard.

## 6. Real-world business example
Year-to-date revenue card with a delta vs last year.

## 7. Syntax or formula
Revenue YTD = TOTALYTD([Net Revenue], dim_date[date])
Revenue PY = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))

## 8. Step-by-step demonstration
**The code**

```text
Revenue YTD = TOTALYTD([Net Revenue], dim_date[date])
Revenue PY = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))
YoY % = DIVIDE([Net Revenue] - [Revenue PY], [Revenue PY])
Running Total = CALCULATE([Net Revenue], FILTER(ALL(dim_date), dim_date[date] <= MAX(dim_date[date])))
```

**Line by line**

| Line | What it does |
|---|---|
| `Revenue YTD = TOTALYTD([Net Revenue], dim_date[date])` | Cumulative revenue from 1 Jan to the last date in the current filter. |
| `Revenue PY = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))` | Same period one year earlier. |
| `YoY % = DIVIDE([Net Revenue] - [Revenue PY], [Revenue PY])` | Growth versus last year. |
| `Running Total = CALCULATE([Net Revenue], FILTER(ALL(dim_date), dim_date[date] <= MAX(dim_date[date])))` | All revenue up to the latest date in context. |

## 9. Practical exercise
Create a matrix with dim_date[month_name] rows showing [Net Revenue], [Revenue PY] and [YoY %] and slicer year = 2025. What is total 2025 revenue and 2025 YoY %?

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
2025 revenue 20755465.6
2024 revenue 16955676.15
YoY % 0.2241
```

**Practical exercise - what your answer should produce:**

```text
2025 revenue 20755465.6
YoY % 0.2241
```

## 11. Common mistakes
- Date table not marked or incomplete.
- Using the fact table's date column in time functions.
- Month names sorting alphabetically (set Sort by column = month_num).

## 12. Best practices
- One date table.
- Sort month names by month number.
- Handle blanks in PY.

## 13. Beginner questions
1. What does SAMEPERIODLASTYEAR need?

## 14. Intermediate questions
1. How do you compute YTD?

## 15. Advanced questions
1. Why can YoY be BLANK?

## 16. Interview questions
1. MTD vs QTD vs YTD?

## 17. Detailed solutions
**Practical exercise**

```text
Measures as above.
```
Compare with the numbers below.

**Beginner questions**

1. A continuous marked date table.

**Intermediate questions**

1. TOTALYTD(measure, dates).

**Advanced questions**

1. No prior-year data for that period.

**Interview questions**

1. Cumulative from the start of the month, quarter or year to the current date.

## 18. Completion checklist
- [ ] I can use TOTALYTD, TOTALMTD, TOTALQTD
- [ ] I can use SAMEPERIODLASTYEAR and DATEADD
- [ ] I can compute growth % and running totals
- [ ] I can know the date-table requirements
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
