# Lesson 5: Lookup Functions (VLOOKUP, HLOOKUP, XLOOKUP, INDEX/MATCH, XMATCH, CHOOSE)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `05-lookup-functions.md`

## 1. Topic introduction
Lookups fetch a value from another table by key, replacing manual searching and copy-paste. This lesson covers every classic and modern lookup.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use VLOOKUP and HLOOKUP with exact match
- Use INDEX+MATCH for left lookups and two-way lookups
- Use XLOOKUP and XMATCH (Excel 365/2021)
- Use CHOOSE for small fixed menus

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
- `VLOOKUP(value, table, col_index, FALSE)`: searches the **first column** of the table; returns the value from column number `col_index`. Always use `FALSE` (exact).
- `HLOOKUP`: same but searches the first **row**.
- `INDEX(range, row)` returns the cell at a position; `MATCH(value, range, 0)` returns the position. **INDEX+MATCH** can look left, survives column insertions and is faster on big data.
- `XLOOKUP(value, lookup_range, return_range, [if_not_found], [match_mode], [search_mode])`: replaces VLOOKUP/HLOOKUP; looks any direction; built-in not-found message. `XMATCH` is the modern MATCH.
- `CHOOSE(n, a, b, c)` returns the nth item: `CHOOSE(WEEKDAY(A1,2),"Mon","Tue",...)`.
- **Two-way lookup:** `INDEX(table, MATCH(row_key, row_labels, 0), MATCH(col_key, col_labels, 0))`.

## 5. Why it is important
Joining data from two sheets (e.g., adding department names to employees) is among the top five analyst tasks; lookups are asked in nearly every interview.

## 6. Real-world business example
You have employee IDs in a payroll sheet and need their department from the HR sheet: `=XLOOKUP(A2, HR!A:A, HR!E:E, "Not found")`.

## 7. Syntax or formula
=VLOOKUP(lookup_value, table_array, col_index_num, FALSE)
=INDEX(return_range, MATCH(lookup_value, lookup_range, 0))
=XLOOKUP(lookup_value, lookup_range, return_range, [if_not_found])

## 8. Step-by-step demonstration
**The code**

```text
=VLOOKUP(150,Data!$A$2:$N$301,10,FALSE)
=INDEX(Data!$J$2:$J$301,MATCH(150,Data!$A$2:$A$301,0))
=INDEX(Data!$B$2:$B$301,MATCH(MAX(Data!$J$2:$J$301),Data!$J$2:$J$301,0))
=XLOOKUP(150,Data!$A$2:$A$301,Data!$J$2:$J$301,"Not found")
```

**Line by line**

| Line | What it does |
|---|---|
| `=VLOOKUP(150,Data!$A$2:$N$301,10,FALSE)` | Find employee_id 150 in column A and return column 10 (salary). |
| `=INDEX(Data!$J$2:$J$301,MATCH(150,Data!$A$2:$A$301,0))` | Same result: MATCH gives the row position, INDEX returns the salary at that position. |
| `=INDEX(Data!$B$2:$B$301,MATCH(MAX(Data!$J$2:$J$301),Data!$J$2:$J$301,0))` | Left lookup: first name of the highest-paid employee. VLOOKUP cannot do this. |
| `=XLOOKUP(150,Data!$A$2:$A$301,Data!$J$2:$J$301,"Not found")` | Modern equivalent with a built-in not-found message (Excel 365/2021). |

## 9. Practical exercise
In `workbooks/01_Employee_Practice.xlsx` (sheet `Data`, rows 2-301): use INDEX+MATCH to return the job_title and hire_date of employee 77, and an XLOOKUP that returns 'Not found' for employee 9999.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
105000
105000
Varun
105000
```

**Practical exercise - what your answer should produce:**

```text
Content Specialist
2024-09-04
Not found
```

## 11. Common mistakes
- Omitting FALSE in VLOOKUP (approximate match returns wrong rows).
- Hard-coding the column index and then inserting a column.
- Lookup key stored as text in one table and number in the other (#N/A).
- Duplicate keys: lookups return only the first match.

## 12. Best practices
- Prefer XLOOKUP, otherwise INDEX+MATCH.
- Trim and clean keys before looking up.
- Wrap in IFNA to give friendly messages.
- Check duplicates in the key column with COUNTIF > 1.

## 13. Beginner questions
1. What does the last argument FALSE do in VLOOKUP?
2. Can VLOOKUP return a value from a column to the left?

## 14. Intermediate questions
1. Why is INDEX+MATCH considered more robust than VLOOKUP?

## 15. Advanced questions
1. Build a two-way lookup returning revenue for a given region (row) and category (column) from a summary matrix.

## 16. Interview questions
1. VLOOKUP vs XLOOKUP?
2. How do you find duplicates before a lookup?

## 17. Detailed solutions
**Practical exercise**

```text
=INDEX(Data!$G$2:$G$301,MATCH(77,Data!$A$2:$A$301,0))
=INDEX(Data!$I$2:$I$301,MATCH(77,Data!$A$2:$A$301,0))
=XLOOKUP(9999,Data!$A$2:$A$301,Data!$J$2:$J$301,"Not found")
```
MATCH is reused for both columns. XLOOKUP returns the text when the key is missing.

**Beginner questions**

1. Forces an exact match.
2. No; use INDEX+MATCH or XLOOKUP.

**Intermediate questions**

1. It does not depend on a column number, can look left and is faster on big tables.

**Advanced questions**

1. =INDEX(matrix, MATCH(region, row_labels, 0), MATCH(category, col_labels, 0))

**Interview questions**

1. XLOOKUP searches any direction, defaults to exact match, has built-in not-found handling and returns arrays.
2. =COUNTIF(key_range, key) > 1 or Conditional Formatting > Duplicate Values.

## 18. Completion checklist
- [ ] I can use VLOOKUP and HLOOKUP with exact match
- [ ] I can use INDEX+MATCH for left lookups and two-way lookups
- [ ] I can use XLOOKUP and XMATCH (Excel 365/2021)
- [ ] I can use CHOOSE for small fixed menus
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
