# Lesson 2: Power Query and M Language Fundamentals

> Module: 05-POWER-BI | Lesson file: `02-power-query-and-m.md`

## 1. Topic introduction
Power Query cleans and reshapes data before it enters the model. The same engine exists in Excel.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Clean columns: types, nulls, duplicates, trim, split
- Merge and append queries
- Pivot and unpivot
- Add conditional and custom columns
- Read and edit basic M code

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

**Transform tab / right-click actions (each creates an Applied Step):** Remove Duplicates, Remove Errors, Replace Values/Errors, Fill Down/Up, Trim, Clean, Capitalize Each Word, Split Column (by delimiter/position), Change Type (use Locale for dates), Pivot/Unpivot Columns, Group By, Add Column > Conditional Column / Custom Column / Index.
**Merge Queries** = join (Left Outer, Inner, Full...). Expand the merged column afterwards. **Append Queries** = stack tables (same columns).
**M basics:** each step is `StepName = Function(PreviousStep, args)`; the query ends with `in LastStep`.
```
let
    Source = Csv.Document(File.Contents("C:\data\fact_sales.csv"),[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"order_date", type date}, {"net_revenue", type number}}),
    Valid = Table.SelectRows(Typed, each [status] <> "Cancelled"),
    Margin = Table.AddColumn(Valid, "margin_pct", each if [net_revenue] = 0 then null else [profit] / [net_revenue], type number)
in
    Margin
```
**Best practices:** filter early, remove unused columns early, set types last, one transformation purpose per step, rename steps, use parameters for file paths, disable load for staging queries, avoid merging huge tables unnecessarily. Query folding (steps translated to SQL) keeps database sources fast: check by right-clicking a step ("View Native Query").

## 5. Why it is important
Clean data is the foundation: wrong types or duplicates silently break DAX results.

## 6. Real-world business example
A monthly extract has dates as text and 'N/A' discounts; Power Query fixes both every refresh.

## 7. Syntax or formula
= Table.SelectRows(Source, each [status] <> "Cancelled")
= Table.AddColumn(Prev, "Name", each [a] * [b], type number)

## 8. Step-by-step demonstration
**The code**

```text
Valid = Table.SelectRows(Typed, each [status] <> "Cancelled")
Margin = Table.AddColumn(Valid, "margin_pct", each [profit] / [net_revenue], type number)
Grouped = Table.Group(Margin, {"channel"}, {{"revenue", each List.Sum([net_revenue]), type number}})
```

**Line by line**

| Line | What it does |
|---|---|
| `Valid = Table.SelectRows(Typed, each [status] <> "Cancelled")` | Keeps only non-cancelled rows; `each` runs for every row and `[status]` is that row's status. |
| `Margin = Table.AddColumn(Valid, "margin_pct", each [profit] / [net_revenue], type number)` | Adds a calculated column. |
| `Grouped = Table.Group(Margin, {"channel"}, {{"revenue", each List.Sum([net_revenue]), type number}})` | Group By channel with a sum (like SQL GROUP BY). |

## 9. Practical exercise
In Power Query on fact_sales: remove cancelled rows, add `margin_pct`, group by channel to get revenue, and note the revenue for the Website channel.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
15524404.15
```

**Practical exercise - what your answer should produce:**

```text
15524404.15
```

## 11. Common mistakes
- Changing type before cleaning text.
- Using Replace instead of Remove when rows are invalid.
- Merging on columns with different types.

## 12. Best practices
- Name each step.
- Keep staging queries load-disabled.

## 13. Beginner questions
1. What is Applied Steps?

## 14. Intermediate questions
1. Merge vs Append?

## 15. Advanced questions
1. What is query folding?

## 16. Interview questions
1. How do you unpivot month columns?

## 17. Detailed solutions
**Practical exercise**

```text
Steps as in the demo. Website revenue should match the value below.
```
Same as expected output.

**Beginner questions**

1. The recorded list of transformations that re-run on refresh.

**Intermediate questions**

1. Merge = join side-by-side; Append = stack rows.

**Advanced questions**

1. Power Query pushes steps to the source as native SQL so the database does the work.

**Interview questions**

1. Select the id columns, right-click > Unpivot Other Columns.

## 18. Completion checklist
- [ ] I can clean columns: types, nulls, duplicates, trim, split
- [ ] I can merge and append queries
- [ ] I can pivot and unpivot
- [ ] I can add conditional and custom columns
- [ ] I can read and edit basic M code
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
