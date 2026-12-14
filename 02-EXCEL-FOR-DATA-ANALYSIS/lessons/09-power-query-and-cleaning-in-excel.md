# Lesson 9: Power Query and Data Cleaning in Excel

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `09-power-query-and-cleaning-in-excel.md`

## 1. Topic introduction
Power Query records your cleaning steps so they can be repeated with one click. It is the professional way to clean data in Excel and the same engine as Power BI.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Load a CSV/Excel table into Power Query
- Apply steps: remove duplicates, fix types, split, replace, trim, fill down
- Merge and append queries
- Unpivot columns
- Load results to a worksheet or the data model

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
**Data > Get Data > From Text/CSV / From Workbook / From Table-Range** opens the Power Query Editor. Every action becomes a recorded step in *Applied Steps* (written in the M language).

Common transformations (Transform tab / right-click a column):
- **Use First Row as Headers**, **Change Type** (Whole Number, Decimal, Date, Text).
- **Trim / Clean / Capitalize Each Word**, **Replace Values** (e.g., 'N/A' -> null).
- **Remove Duplicates**, **Remove Rows** (top, blank, errors), **Remove Columns**.
- **Split Column** by delimiter, **Merge Columns**.
- **Fill Down** for blank group labels.
- **Add Column > Conditional Column / Custom Column** (`= [quantity] * [unit_price]`).
- **Merge Queries** = join (Left Outer, Inner...). **Append Queries** = stack tables (union).
- **Unpivot Columns** turns Jan/Feb/Mar columns into Month + Value rows.
- **Close & Load To...** table, connection only, or Data Model. Refresh later with Data > Refresh All.

Practice file: `15-PRACTICE-LAB/datasets/messy_sales.csv` (answer key lists every injected problem).

## 5. Why it is important
Cleaning by hand is slow and unrepeatable. Power Query makes monthly reports a refresh click and is expected in analyst jobs.

## 6. Real-world business example
Every month finance sends a new CSV export. A query trims text, fixes dates, removes duplicates and appends it to history automatically.

## 7. Syntax or formula
M example: = Table.TransformColumnTypes(Source, {{"order_date", type date}, {"quantity", Int64.Type}})

## 8. Step-by-step demonstration
**The code**

```text
Data > Get Data > From Text/CSV > messy_sales.csv > Transform Data
Home > Remove Rows > Remove Duplicates (select all columns)
Transform > Format > Trim, then Capitalize Each Word on region
Select unit_price > Replace Values: 'Rs. ' -> '' and ',' -> ''; Change Type > Decimal
Home > Close & Load
```

**Line by line**

| Line | What it does |
|---|---|
| `Data > Get Data > From Text/CSV > messy_sales.csv > Transform Data` | Open the messy file in the Power Query editor. |
| `Home > Remove Rows > Remove Duplicates (select all columns)` | Deletes the 55 exact duplicate rows. |
| `Transform > Format > Trim, then Capitalize Each Word on region` | Standardises the region spelling. |
| `Select unit_price > Replace Values: 'Rs. ' -> '' and ',' -> ''; Change Type > Decimal` | Turns text prices into numbers. |
| `Home > Close & Load` | Writes the cleaned table to a new sheet. |

## 9. Practical exercise
Clean `messy_sales.csv` fully in Power Query: duplicates, region case/spaces, text prices, dates in three formats, 'N/A' discounts, missing/impossible quantities. Write the M code of your final query in `my_solution.m`.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
rows before: 1555
rows after de-dup: 1500
region values after trim+title: 5
```

**Practical exercise - what your answer should produce:**

```text
{
  "messy_sales: mixed date formats (dd/mm/yyyy and 'Mon dd, yyyy')": 150,
  "messy_sales: region inconsistent case / extra spaces": 120,
  "messy_sales: category typos / variants (only rows where a variant mapping exists)": 24,
  "messy_sales: unit_price stored as text like 'Rs. 1,299'": 40,
  "messy_sales: missing quantity": 45,
  "messy_sales: impossible/outlier quantity (-1,-2,0,99,150,250)":
```

## 11. Common mistakes
- Changing types before cleaning text (creates errors).
- Cleaning the loaded sheet by hand instead of in the query.
- Forgetting that dates in mixed formats need a locale and may need splitting by pattern.

## 12. Best practices
- One query per source; staging queries as connection only.
- Name steps clearly.
- Keep a raw copy untouched.
- Document row counts before and after.

## 13. Beginner questions
1. What is Power Query?
2. What does Append do?

## 14. Intermediate questions
1. Merge vs Append?

## 15. Advanced questions
1. A monthly file arrives with an extra column. How do you make the query robust?

## 16. Interview questions
1. Why Power Query instead of formulas?

## 17. Detailed solutions
**Practical exercise**

```text
Applied steps: Remove Duplicates -> Trim/Clean/Capitalize region -> Replace 'Rs. ' and ',' then Decimal -> Replace 'N/A' with null -> Change Type with Locale for dates -> Filter quantity > 0 and <= 20 (document outliers).
```
Check against `07-DATA-CLEANING-AND-EDA/answers/messy_issue_log.md`.

**Beginner questions**

1. A tool to import, clean and reshape data using recorded, repeatable steps.
2. Stacks rows of two tables; like UNION ALL.

**Intermediate questions**

1. Merge joins tables side by side on a key; Append stacks tables vertically.

**Advanced questions**

1. Avoid hard-coded column lists; select only needed columns by name and use 'Remove other columns'; handle missing columns with try/otherwise.

**Interview questions**

1. Repeatable refresh, handles large data, steps are auditable, same skills in Power BI.

## 18. Completion checklist
- [ ] I can load a CSV/Excel table into Power Query
- [ ] I can apply steps: remove duplicates, fix types, split, replace, trim, fill down
- [ ] I can merge and append queries
- [ ] I can unpivot columns
- [ ] I can load results to a worksheet or the data model
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
