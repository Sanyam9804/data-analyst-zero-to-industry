# Lesson 2: Basic Formulas (SUM, AVERAGE, COUNT, ROUND and friends)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `02-basic-formulas.md`

## 1. Topic introduction
The core arithmetic and counting functions that appear in every report: SUM, AVERAGE, MIN, MAX, COUNT, COUNTA, COUNTBLANK, PRODUCT, ROUND family, ABS, MOD and SUBTOTAL.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use SUM, AVERAGE, MIN, MAX, COUNT, COUNTA, COUNTBLANK
- Round numbers with ROUND, ROUNDUP, ROUNDDOWN
- Use ABS, MOD, PRODUCT
- Use SUBTOTAL to total filtered data

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
| Function | What it returns |
|---|---|
| `SUM(range)` | total of numbers |
| `AVERAGE(range)` | mean of numbers (ignores blanks/text) |
| `MIN` / `MAX` | smallest / largest |
| `COUNT` | how many **numbers** |
| `COUNTA` | how many **non-empty** cells |
| `COUNTBLANK` | how many empty cells |
| `PRODUCT` | multiply all |
| `ROUND(x,n)` | round to n decimals (n=-2 rounds to hundreds) |
| `ROUNDUP/ROUNDDOWN` | always away from / toward zero |
| `ABS` | remove minus sign (variance size) |
| `MOD(a,b)` | remainder (even/odd test: MOD(n,2)) |
| `SUBTOTAL(9,range)` | SUM that respects filters (109 also ignores hidden rows). 1=AVERAGE, 2=COUNT, 3=COUNTA, 4=MAX, 5=MIN |

**Tip:** the status bar at the bottom shows a quick Sum/Average/Count for any selection.

## 5. Why it is important
These nine functions answer most quick business questions (how many, how much, how big, how small).

## 6. Real-world business example
Weekly MIS: total orders = COUNTA(order_id), revenue = SUM(revenue), AOV = SUM/COUNT, largest sale = MAX.

## 7. Syntax or formula
=SUM(number1, [number2], ...)
=ROUND(number, num_digits)
=SUBTOTAL(function_num, ref1, ...)

## 8. Step-by-step demonstration
**The code**

```text
=SUM(Data!$J$2:$J$301)
=AVERAGE(Data!$J$2:$J$301)
=ROUND(AVERAGE(Data!$J$2:$J$301),0)
=COUNTBLANK(Data!$L$2:$L$301)
=MAX(Data!$J$2:$J$301)-MIN(Data!$J$2:$J$301)
```

**Line by line**

| Line | What it does |
|---|---|
| `=SUM(Data!$J$2:$J$301)` | Total monthly salary bill (Employee workbook). |
| `=AVERAGE(Data!$J$2:$J$301)` | Average salary. |
| `=ROUND(AVERAGE(Data!$J$2:$J$301),0)` | Average salary rounded to whole rupees. |
| `=COUNTBLANK(Data!$L$2:$L$301)` | Blank termination dates = employees who have not left. |
| `=MAX(Data!$J$2:$J$301)-MIN(Data!$J$2:$J$301)` | Salary range (spread between highest and lowest). |

## 9. Practical exercise
In `workbooks/01_Employee_Practice.xlsx` (sheet `Data`, rows 2-301): (1) headcount, (2) median-free average salary rounded to the nearest hundred, (3) number of employees whose rating is 5, (4) the salary range.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
17469500
58232.0
271
166000
```

**Practical exercise - what your answer should produce:**

```text
300
58200.0
37
166000
```

## 11. Common mistakes
- Using COUNT on text columns (returns 0).
- Using SUM/AVERAGE on a filtered list and forgetting they ignore the filter (use SUBTOTAL).
- Rounding inside intermediate steps and then adding (accumulates error).

## 12. Best practices
- Round only at the final display step.
- Use whole-column-safe fixed ranges or Tables.
- Check results against the status bar.

## 13. Beginner questions
1. COUNT vs COUNTA?
2. What does ROUND(1234.567,-2) return?

## 14. Intermediate questions
1. How do you sum only visible (filtered) rows?

## 15. Advanced questions
1. Why can AVERAGE differ from SUM/COUNTA?

## 16. Interview questions
1. How do you count blank cells?
2. When use ROUNDUP?

## 17. Detailed solutions
**Practical exercise**

```text
=COUNTA(Data!$A$2:$A$301)
=ROUND(AVERAGE(Data!$J$2:$J$301),-2)
=COUNTIF(Data!$M$2:$M$301,5)
=MAX(Data!$J$2:$J$301)-MIN(Data!$J$2:$J$301)
```
ROUND with -2 rounds to the nearest hundred. COUNTIF is covered in the next lessons.

**Beginner questions**

1. COUNT counts numbers only; COUNTA counts any non-empty cell.
2. 1200.

**Intermediate questions**

1. =SUBTOTAL(109, range).

**Advanced questions**

1. AVERAGE divides by numeric cells only; COUNTA includes text/blank-looking cells, so denominators differ.

**Interview questions**

1. =COUNTBLANK(range).
2. When quantities must cover a need, e.g., number of boxes needed.

## 18. Completion checklist
- [ ] I can use SUM, AVERAGE, MIN, MAX, COUNT, COUNTA, COUNTBLANK
- [ ] I can round numbers with ROUND, ROUNDUP, ROUNDDOWN
- [ ] I can use ABS, MOD, PRODUCT
- [ ] I can use SUBTOTAL to total filtered data
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
