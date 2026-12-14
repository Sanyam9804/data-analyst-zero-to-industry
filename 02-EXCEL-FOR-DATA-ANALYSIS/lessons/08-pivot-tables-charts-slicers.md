# Lesson 8: Pivot Tables, Pivot Charts and Slicers

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `08-pivot-tables-charts-slicers.md`

## 1. Topic introduction
Pivot tables summarise thousands of rows in seconds without formulas. This lesson builds the pivots that power most Excel dashboards.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create a pivot table from an Excel Table
- Use Rows, Columns, Values and Filters areas
- Change value summaries (Sum, Count, Average, % of total)
- Group dates and add calculated fields
- Add a pivot chart, slicers and a timeline

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
**Steps:** click inside your Table > Insert > PivotTable > new sheet. Drag fields:
- **Rows / Columns**: the categories (region, month).
- **Values**: numbers to aggregate (Sum of revenue). Right-click > *Summarize Values By* (Sum, Count, Average, Max) or *Show Values As* (% of Grand Total, % of Column, Difference From).
- **Filters / Slicers**: restrict what the pivot shows. **Timeline**: slicer for dates.
- **Group**: right-click a date > Group > Months/Quarters/Years.
- **Calculated field**: PivotTable Analyze > Fields, Items & Sets > Calculated Field, e.g. `=profit/revenue`. (Margin %). Sum of ratios is wrong, so use calculated fields.
- Press **Refresh** (Alt+F5) after the data changes.
- **Pivot chart**: PivotTable Analyze > PivotChart; it follows the pivot.
- Check your pivot with a SUMIFS formula to be sure the numbers agree.

## 5. Why it is important
Pivots are the fastest way to explore data and are tested practically in interviews ('build a pivot of revenue by region and month').

## 6. Real-world business example
Project 1: revenue by region (rows) and year (columns), filtered by category with a slicer, plus a pivot chart.

## 7. Syntax or formula
Pivot = Rows x Columns -> Values (aggregation), optionally filtered by Filters/Slicers

## 8. Step-by-step demonstration
**The code**

```text
Insert > PivotTable (source: tblSales)
Rows: region   Values: Sum of revenue
Columns: category
Right-click a value > Show Values As > % of Row Total
Insert > Slicer > channel
```

**Line by line**

| Line | What it does |
|---|---|
| `Insert > PivotTable (source: tblSales)` | Creates a pivot from the Excel Table so it expands with the data. |
| `Rows: region   Values: Sum of revenue` | Shows total revenue for each region. |
| `Columns: category` | Adds a second dimension: region x category matrix. |
| `Right-click a value > Show Values As > % of Row Total` | Turns amounts into category mix within each region. |
| `Insert > Slicer > channel` | Adds buttons to filter the pivot by channel. |

## 9. Practical exercise
In `workbooks/02_Sales_Practice.xlsx` (sheet `Data`, rows 2-5001): build a pivot with Rows = category, Columns = region, Values = Sum of revenue, then Show Values As % of Row Total. Which region has the highest share of Electronics revenue?

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
           revenue
region            
Central   909850.0
East     1239496.0
North    3151191.0
South    3832618.0
West     3187575.0
```

**Practical exercise - what your answer should produce:**

```text
region
South      0.2979
West       0.2681
North      0.2558
East       0.1059
Central    0.0723
Name: revenue, dtype: float64
```

## 11. Common mistakes
- Building the pivot on a range with blank rows or total rows.
- Forgetting to refresh.
- Summing percentages instead of using a calculated field.
- Dates not grouping because some cells are text.

## 12. Best practices
- Source = Excel Table.
- Keep each pivot on its own sheet; one 'Dashboard' sheet for visuals.
- Format values (number format on the field), not cells.
- Reconcile one number with SUMIFS.

## 13. Beginner questions
1. What are the four pivot areas?
2. How do you refresh a pivot?

## 14. Intermediate questions
1. How do you show months from a date field?

## 15. Advanced questions
1. Why is average margin % wrong if you add margin to Values?

## 16. Interview questions
1. What is a slicer?
2. How would you check a pivot is correct?

## 17. Detailed solutions
**Practical exercise**

```text
Insert > PivotTable > Rows: category; Columns: region; Values: Sum of revenue; Show Values As > % of Row Total. Read the Electronics row.
```
Equivalent formula: =SUMIFS(revenue,category,"Electronics",region,R)/SUMIF(category,"Electronics",revenue).

**Beginner questions**

1. Filters, Columns, Rows, Values.
2. Right-click > Refresh or Alt+F5.

**Intermediate questions**

1. Right-click a date in the pivot > Group > Months (and Years).

**Advanced questions**

1. It sums/averages row ratios; use a calculated field profit/revenue so the ratio is computed on totals.

**Interview questions**

1. A visual filter control connected to one or more pivots.
2. Compare grand total with =SUM(source) and spot-check a cell with SUMIFS.

## 18. Completion checklist
- [ ] I can create a pivot table from an Excel Table
- [ ] I can use Rows, Columns, Values and Filters areas
- [ ] I can change value summaries (Sum, Count, Average, % of total)
- [ ] I can group dates and add calculated fields
- [ ] I can add a pivot chart, slicers and a timeline
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
