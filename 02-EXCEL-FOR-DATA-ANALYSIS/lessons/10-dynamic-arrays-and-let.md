# Lesson 10: Dynamic Arrays (FILTER, SORT, UNIQUE, SEQUENCE, LET)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `10-dynamic-arrays-and-let.md`

## 1. Topic introduction
Dynamic array functions return many results that 'spill' into neighbouring cells, replacing many helper columns and array formulas. Available in Excel 365 and 2021+.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use UNIQUE, FILTER, SORT, SORTBY, SEQUENCE
- Understand spill ranges and the # operator
- Combine them for dynamic reports
- Use LET to name intermediate values

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
- `UNIQUE(range)` distinct list. `SORT(range, col, order)`. `FILTER(range, condition, [if_empty])`. `SEQUENCE(rows, [cols], [start], [step])`.
- A formula in one cell can fill many cells (the **spill range**). Refer to it with `A2#`.
- **LET(name1, value1, name2, value2, ..., calculation)** gives names to values so long formulas become readable and calculate once.
- Examples: `=SORT(UNIQUE(Data!D2:D5001))`; `=FILTER(Data!A2:Q5001, Data!D2:D5001="North")`; `=LET(r, Data!O2:O5001, SUM(r)/COUNT(r))`.
- Top-N: `=TAKE(SORT(...,-1),5)` (365 only) or `INDEX(SORT(...),SEQUENCE(5),)`.
- Not available in Excel 2016/2019: use pivots / classic formulas instead.

## 5. Why it is important
Modern interviews and teams on Microsoft 365 expect dynamic arrays; they remove many VLOOKUP/helper-column tricks.

## 6. Real-world business example
Live 'distinct customers per region' list: `=UNIQUE(FILTER(customer_id, region=H2))`, counted with `=COUNTA(H3#)`.

## 7. Syntax or formula
=FILTER(array, include, [if_empty])
=UNIQUE(array, [by_col], [exactly_once])
=LET(name, value, ..., calculation)

## 8. Step-by-step demonstration
**The code**

```text
=SORT(UNIQUE(Data!$D$2:$D$5001))
=FILTER(Data!$A$2:$R$5001,Data!$I$2:$I$5001="Sports","none")
=COUNTA(UNIQUE(Data!$C$2:$C$5001))
=LET(r,Data!$O$2:$O$5001,AVERAGE(r)+2*STDEV.S(r))
```

**Line by line**

| Line | What it does |
|---|---|
| `=SORT(UNIQUE(Data!$D$2:$D$5001))` | Alphabetical list of the five regions (spills down). |
| `=FILTER(Data!$A$2:$R$5001,Data!$I$2:$I$5001="Sports","none")` | All Sports lines; shows 'none' if empty. |
| `=COUNTA(UNIQUE(Data!$C$2:$C$5001))` | Number of distinct customers in the sample. |
| `=LET(r,Data!$O$2:$O$5001,AVERAGE(r)+2*STDEV.S(r))` | Named range r makes the formula short: upper outlier limit. |

## 9. Practical exercise
In `workbooks/02_Sales_Practice.xlsx` (sheet `Data`, rows 2-5001) (Excel 365): list the distinct sales reps sorted A-Z, and in the next column the revenue per rep using SUMIF on the spill (`H2#`).

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
['Central', 'East', 'North', 'South', 'West']
390
1122
11535.79
```

**Practical exercise - what your answer should produce:**

```text
53
sales_rep
Aarav Kulkarni     59692.0
Aarav Rao          37363.0
Aditya Joshi       62964.0
Aisha Kapoor       34942.0
Aisha Kulkarni    101721.0
Name: revenue, dtype: float64
```

## 11. Common mistakes
- Typing data in cells under a spilling formula (#SPILL!).
- Using dynamic functions in files shared with Excel 2016 users.
- Over-nesting LET.

## 12. Best practices
- Keep spill formulas on a dedicated sheet.
- Name important results with LET.
- Provide a classic-formula fallback if colleagues use older Excel.

## 13. Beginner questions
1. What is a spill range?
2. What does #SPILL! mean?

## 14. Intermediate questions
1. How do you count distinct values with dynamic arrays?

## 15. Advanced questions
1. Return the top 3 products by revenue using dynamic arrays.

## 16. Interview questions
1. What does LET do?

## 17. Detailed solutions
**Practical exercise**

```text
=SORT(UNIQUE(Data!$H$2:$H$5001))
=SUMIF(Data!$H$2:$H$5001,T2#,Data!$O$2:$O$5001)   (T2 holds the UNIQUE spill)
```
Referring to `T2#` makes the second formula spill to the same size.

**Beginner questions**

1. The block of cells a dynamic array formula fills automatically.
2. Something is blocking the spill range.

**Intermediate questions**

1. =COUNTA(UNIQUE(range)).

**Advanced questions**

1. Aggregate with a pivot or UNIQUE+SUMIF, then =TAKE(SORTBY(names, totals, -1), 3).

**Interview questions**

1. Assigns names to calculations inside a formula, improving readability and speed.

## 18. Completion checklist
- [ ] I can use UNIQUE, FILTER, SORT, SORTBY, SEQUENCE
- [ ] I can understand spill ranges and the # operator
- [ ] I can combine them for dynamic reports
- [ ] I can use LET to name intermediate values
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
