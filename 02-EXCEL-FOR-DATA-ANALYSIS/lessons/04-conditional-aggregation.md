# Lesson 4: Conditional Aggregation (SUMIF, SUMIFS, COUNTIF, COUNTIFS, AVERAGEIF(S))

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `04-conditional-aggregation.md`

## 1. Topic introduction
The six workhorses of Excel reporting: add, count or average only the rows that meet conditions.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Write SUMIF/COUNTIF/AVERAGEIF with one condition
- Write SUMIFS/COUNTIFS/AVERAGEIFS with several conditions
- Use operators and wildcards in criteria
- Use dates in criteria

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
- `SUMIF(criteria_range, criteria, sum_range)`; `SUMIFS(sum_range, range1, crit1, range2, crit2, ...)` (note: sum_range moves to the front!)
- `COUNTIF(range, criteria)`, `COUNTIFS(range1,crit1,range2,crit2,...)`
- `AVERAGEIF(range, criteria, average_range)`, `AVERAGEIFS(avg_range, range1, crit1,...)`
- Criteria: `"North"`, `">=15"`, `"<>Returned"`, `"*Shirt*"` (wildcard), `">"&B1` (compare to a cell), `">="&DATE(2025,1,1)`.
- Multiple conditions are **AND**. For **OR**, add two functions.
- Ranges must be the same size.

## 5. Why it is important
This is how pivot-table-like answers are built directly in formulas; it is the most-tested Excel topic in interviews.

## 6. Real-world business example
Region manager: revenue for West Electronics in Q4 = SUMIFS(revenue, region,"West", category,"Electronics", date,">="&DATE(2025,10,1), date,"<"&DATE(2026,1,1)).

## 7. Syntax or formula
=SUMIFS(sum_range, criteria_range1, criteria1, [criteria_range2, criteria2], ...)
=COUNTIFS(criteria_range1, criteria1, ...)

## 8. Step-by-step demonstration
**The code**

```text
=SUMIF(Data!$D$2:$D$5001,"North",Data!$O$2:$O$5001)
=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,"West",Data!$I$2:$I$5001,"Electronics")
=COUNTIFS(Data!$N$2:$N$5001,">=15",Data!$R$2:$R$5001,"<>Returned")
=AVERAGEIF(Data!$G$2:$G$5001,"Website",Data!$O$2:$O$5001)
```

**Line by line**

| Line | What it does |
|---|---|
| `=SUMIF(Data!$D$2:$D$5001,"North",Data!$O$2:$O$5001)` | Revenue where region = North. |
| `=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,"West",Data!$I$2:$I$5001,"Electronics")` | Revenue where region = West AND category = Electronics. |
| `=COUNTIFS(Data!$N$2:$N$5001,">=15",Data!$R$2:$R$5001,"<>Returned")` | Lines with discount >= 15% that were not returned. |
| `=AVERAGEIF(Data!$G$2:$G$5001,"Website",Data!$O$2:$O$5001)` | Average revenue per line on the Website channel. |

## 9. Practical exercise
In `workbooks/02_Sales_Practice.xlsx` (sheet `Data`, rows 2-5001): total profit of the South region for Fashion lines sold with 10% or more discount; and the count of those lines.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
3151191.4
1899843.3
1139
2560.87
```

**Practical exercise - what your answer should produce:**

```text
107487.51
234
```

## 11. Common mistakes
- Different-sized ranges (#VALUE!).
- Forgetting quotes around operators.
- Using SUMIF's argument order inside SUMIFS.
- Expecting OR logic from multiple criteria.

## 12. Best practices
- Use absolute references or Tables for ranges.
- Put criteria in cells (e.g., `$K2`) so the formula copies down a summary table.
- Validate totals against a pivot table.

## 13. Beginner questions
1. Which function counts rows matching two conditions?
2. What does "<>Returned" mean?

## 14. Intermediate questions
1. How do you sum sales between two dates?
2. How do you do OR logic?

## 15. Advanced questions
1. Why does SUMIFS return 0 when criteria cells contain numbers stored as text?

## 16. Interview questions
1. Difference between SUMIF and SUMIFS?
2. Write a formula for count of orders in North.

## 17. Detailed solutions
**Practical exercise**

```text
=SUMIFS(Data!$Q$2:$Q$5001,Data!$D$2:$D$5001,"South",Data!$I$2:$I$5001,"Fashion",Data!$N$2:$N$5001,">=10")
=COUNTIFS(Data!$D$2:$D$5001,"South",Data!$I$2:$I$5001,"Fashion",Data!$N$2:$N$5001,">=10")
```
Same three conditions in both formulas; only the first argument of SUMIFS differs.

**Beginner questions**

1. COUNTIFS.
2. Not equal to Returned.

**Intermediate questions**

1. SUMIFS(sum, date, ">="&start, date, "<="&end).
2. Add two SUMIFs, or use SUM(SUMIFS(..., {"A","B"})).

**Advanced questions**

1. The text '15' does not equal the number 15 in the range; convert types (VALUE) or clean the data.

**Interview questions**

1. SUMIF has one condition with sum_range last; SUMIFS supports many conditions with sum_range first.
2. =COUNTIF(region_range,"North")

## 18. Completion checklist
- [ ] I can write SUMIF/COUNTIF/AVERAGEIF with one condition
- [ ] I can write SUMIFS/COUNTIFS/AVERAGEIFS with several conditions
- [ ] I can use operators and wildcards in criteria
- [ ] I can use dates in criteria
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
