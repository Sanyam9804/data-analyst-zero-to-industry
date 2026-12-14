# Lesson 3: Logical Formulas (IF, IFS, AND, OR, NOT, IFERROR, IFNA)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `03-logical-formulas.md`

## 1. Topic introduction
Logical functions let a spreadsheet make decisions: label rows, flag exceptions and trap errors.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Write IF and nested IF
- Combine conditions with AND, OR, NOT
- Use IFS for multiple branches
- Handle errors with IFERROR and IFNA

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
`IF(test, value_if_true, value_if_false)`. Tests use `= <> > < >= <=`.
- `AND(a,b)` true if all true; `OR(a,b)` true if any true; `NOT(a)` reverses.
- **Nested IF**: an IF inside an IF - readable only for 2-3 levels. **IFS(test1,val1,test2,val2,...,TRUE,default)** is cleaner (Excel 2019+).
- **IFERROR(value, fallback)** hides any error. **IFNA** hides only `#N/A` (better with lookups, because it does not hide real mistakes).
- Always put the most restrictive condition first in nested/IFS tests.

## 5. Why it is important
Performance bands, flags (late/ok), eligibility rules and clean error handling are daily analyst tasks.

## 6. Real-world business example
Bonus eligibility: `=IF(AND(rating>=4, status="Active"), "Eligible", "Not eligible")`.

## 7. Syntax or formula
=IF(logical_test, value_if_true, value_if_false)
=IFS(test1, v1, test2, v2, ..., TRUE, default)
=IFERROR(value, value_if_error)

## 8. Step-by-step demonstration
**The code**

```text
=IF(Data!J2>=100000,"High","Standard")
=IF(AND(Data!M2>=4,Data!K2="Active"),"Eligible","No")
=IFS(Data!J2>=150000,"Band A",Data!J2>=80000,"Band B",TRUE,"Band C")
=IFERROR(Data!J2/Data!H2,"n/a")
```

**Line by line**

| Line | What it does |
|---|---|
| `=IF(Data!J2>=100000,"High","Standard")` | Label a salary as High if at least 1 lakh. |
| `=IF(AND(Data!M2>=4,Data!K2="Active"),"Eligible","No")` | Both conditions must hold. |
| `=IFS(Data!J2>=150000,"Band A",Data!J2>=80000,"Band B",TRUE,"Band C")` | First true test wins; TRUE is the catch-all default. |
| `=IFERROR(Data!J2/Data!H2,"n/a")` | Division by a blank manager_id gives an error; show n/a instead. |

## 9. Practical exercise
In `workbooks/01_Employee_Practice.xlsx` (sheet `Data`, rows 2-301) add column O: `Band` using IFS (>=150000 'A', >=80000 'B', else 'C'). Then count how many are in each band with COUNTIF.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
Employees earning >=100000: 32
Eligible (rating>=4 and Active): 104
```

**Practical exercise - what your answer should produce:**

```text
salary
C    231
B     64
A      5
Name: count, dtype: int64
```

## 11. Common mistakes
- Overlapping conditions in the wrong order (a salary of 160k matches both >=80k and >=150k).
- Wrapping everything in IFERROR and hiding real errors.
- Comparing text without quotes.

## 12. Best practices
- Prefer IFS or a lookup table over deep nested IFs.
- Use IFNA with lookups.
- Keep thresholds in cells, not inside formulas.

## 13. Beginner questions
1. What does AND return if one test is false?
2. What does IFERROR do?

## 14. Intermediate questions
1. Why order conditions from highest to lowest in IFS?

## 15. Advanced questions
1. IFERROR vs IFNA - which for VLOOKUP?

## 16. Interview questions
1. Write a formula to flag orders over 5000 as 'Large'.
2. What is a nested IF?

## 17. Detailed solutions
**Practical exercise**

```text
=IFS(J2>=150000,"A",J2>=80000,"B",TRUE,"C")
=COUNTIF(O2:O301,"A")  (and "B", "C")
```
IFS evaluates in order; place the highest threshold first.

**Beginner questions**

1. FALSE.
2. Returns a fallback when a formula produces an error.

**Intermediate questions**

1. The first TRUE test wins, so ranges must not overlap incorrectly.

**Advanced questions**

1. IFNA: it only catches 'not found' and lets other errors (bad ranges) show so you notice them.

**Interview questions**

1. =IF(A2>5000,"Large","Normal")
2. An IF used as the value_if_true/false of another IF.

## 18. Completion checklist
- [ ] I can write IF and nested IF
- [ ] I can combine conditions with AND, OR, NOT
- [ ] I can use IFS for multiple branches
- [ ] I can handle errors with IFERROR and IFNA
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
