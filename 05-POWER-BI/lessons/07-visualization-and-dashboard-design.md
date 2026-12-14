# Lesson 7: Visualisation and Dashboard Design in Power BI

> Module: 05-POWER-BI | Lesson file: `07-visualization-and-dashboard-design.md`

## 1. Topic introduction
Choose the right visual and lay out a report that answers questions quickly.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Choose chart types for tasks
- Use cards, KPIs, tables, matrices, maps, slicers
- Add drill-through, tooltips, bookmarks and conditional formatting
- Apply design principles

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

| Question | Visual |
|---|---|
| Single number | Card / KPI (with target and trend) |
| Compare categories | Bar/column (sorted) |
| Trend over time | Line / area |
| Part of whole (2-5 parts) | Donut/pie (otherwise bar) |
| Exact values | Table / matrix (with conditional formatting data bars) |
| Geography | Map / filled map |
| Relationship | Scatter |
| Filter | Slicer (dropdown, tile, date range) |

**Interactivity:** cross-filtering between visuals; **drill down** hierarchies (Year > Quarter > Month); **drill-through** pages (right-click a region > go to detail page); **tooltips** (custom tooltip pages); **bookmarks** (save states, navigation buttons); **conditional formatting** (colour by rule/value); **Field parameters** let users switch the measure.
**Design:** page = one story; top-left KPIs, then trend, then breakdown; consistent colours; max ~7 visuals; titles that state the message; align to grid; accessible contrast; avoid 3D and rainbow palettes; mobile layout optional.
**Performance Analyzer** (View tab) shows which visual is slow.

## 5. Why it is important
A technically correct report that people cannot read does not get used.

## 6. Real-world business example
Executive page: 5 KPI cards, monthly trend, region bar, category donut; drill-through to a product detail page.

## 7. Syntax or formula
Visual best practice: Title = insight, axis labels, units, sorted bars, one highlight colour

## 8. Step-by-step demonstration
**The code**

```text
Insert > Card > [Net Revenue]
Line chart: Axis = dim_date[year_month], Values = [Net Revenue]
Clustered bar: Axis = customer region, Values = [Net Revenue], sort descending
Add slicers: dim_date[year], dim_product[category]
Format > Conditional formatting > Data bars on the table
```

**Line by line**

| Line | What it does |
|---|---|
| `Insert > Card > [Net Revenue]` | KPI card. |
| `Line chart: Axis = dim_date[year_month], Values = [Net Revenue]` | Trend over time. |
| `Clustered bar: Axis = customer region, Values = [Net Revenue], sort descending` | Regional comparison. |
| `Add slicers: dim_date[year], dim_product[category]` | Interactive filters. |
| `Format > Conditional formatting > Data bars on the table` | Visual cue inside a table. |

## 9. Practical exercise
Build page 1 of the Sales dashboard with 4 KPI cards, a monthly line chart, a region bar chart, a category donut and two slicers. Which region has the highest net revenue? (Customer region from dim_customer.)

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
region
South    16582904.0
West     13615004.0
North    12555351.0
Name: net_revenue, dtype: float64
```

**Practical exercise - what your answer should produce:**

```text
region
South    16582904.0
West     13615004.0
North    12555351.0
Name: net_revenue, dtype: float64
```

## 11. Common mistakes
- Too many visuals/colours.
- Pie charts with many slices.
- Unsorted bars.
- No titles or units.

## 12. Best practices
- Start with a wireframe.
- Use a theme (JSON) for consistent colours.
- Test with a colleague.

## 13. Beginner questions
1. Which visual shows a trend?

## 14. Intermediate questions
1. What is drill-through?

## 15. Advanced questions
1. When use a bookmark?

## 16. Interview questions
1. How do you design a dashboard?

## 17. Detailed solutions
**Practical exercise**

```text
Layout as described; read the top bar.
```
Compare with the value below.

**Beginner questions**

1. Line chart.

**Intermediate questions**

1. Navigating from a visual to a detail page filtered to the selected item.

**Advanced questions**

1. To save a view/filter state for navigation or toggling visuals.

**Interview questions**

1. Define audience and questions, KPIs first, then trend, then breakdown, consistent styling, test usability.

## 18. Completion checklist
- [ ] I can choose chart types for tasks
- [ ] I can use cards, KPIs, tables, matrices, maps, slicers
- [ ] I can add drill-through, tooltips, bookmarks and conditional formatting
- [ ] I can apply design principles
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
