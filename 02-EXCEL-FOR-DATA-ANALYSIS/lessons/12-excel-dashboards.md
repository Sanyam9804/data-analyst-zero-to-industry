# Lesson 12: Building Excel Dashboards (KPI cards, charts, interactivity)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `12-excel-dashboards.md`

## 1. Topic introduction
A dashboard answers a manager's top questions on one screen. This lesson walks through the three dashboards in the `dashboards/` folder and shows how to extend them.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Plan a dashboard from KPIs and questions
- Build KPI cards and formula-driven summary tables
- Choose the right chart for each question
- Add slicers, timelines and conditional formatting
- Apply layout and colour rules

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
**Design rules**
1. Start with 3-5 questions the user asks (How are we doing? Where? Who? When?).
2. **Top row = KPI cards** (big numbers with comparison). Middle = trends (line). Bottom = breakdowns (bar by category/region).
3. Use *bar* for comparisons, *line* for time, *pie/donut* only for 2-5 parts of a whole, *table with data bars* for exact values.
4. One colour for emphasis, grey for the rest; label axes and units (Rs., %).
5. No 3-D, no gridline clutter, no more than 6-7 visuals.

**Structure used here:** `Data` (source Table) -> `Calc` (SUMIFS/COUNTIFS summary tables) -> `Dashboard` (cards + charts). Pivot-based version: Pivot sheets -> Pivot charts -> slicers connected to all pivots.

**The three provided dashboards**
| File | Question set |
|---|---|
| `Dashboard_1_Sales.xlsx` | revenue, profit, margin, units, trend, region, category, channel |
| `Dashboard_2_HR.xlsx` | headcount, attrition, overtime effect, age mix, income by department |
| `Dashboard_3_Financial.xlsx` | revenue vs budget, gross and operating margin, margin by unit, mix |

Each has a `How-to-extend` sheet with pivot/slicer tasks.

## 5. Why it is important
Dashboards are what stakeholders see. A clean one is also the best portfolio piece for MIS/reporting roles.

## 6. Real-world business example
Dashboard 1 answers: 'Is revenue growing? Which region and category drive it? Which channel is weak?' in 10 seconds.

## 7. Syntax or formula
KPI card: =SUM(revenue)   |   Margin: =SUM(profit)/SUM(revenue)   |   Chart data: =SUMIFS(revenue, region, A3)

## 8. Step-by-step demonstration
**The code**

```text
=SUM(Data!$O$2:$O$5001)
=SUM(Data!$Q$2:$Q$5001)/SUM(Data!$O$2:$O$5001)
=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,A3)
Insert > Chart > Clustered Column, then Chart Design > Select Data
```

**Line by line**

| Line | What it does |
|---|---|
| `=SUM(Data!$O$2:$O$5001)` | Total revenue KPI. |
| `=SUM(Data!$Q$2:$Q$5001)/SUM(Data!$O$2:$O$5001)` | Profit margin KPI (ratio of totals). |
| `=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,A3)` | Region revenue for a chart table; A3 holds the region name. |
| `Insert > Chart > Clustered Column, then Chart Design > Select Data` | Point the chart at the Calc table, not the raw data. |

## 9. Practical exercise
Open `dashboards/Dashboard_1_Sales.xlsx`. (1) Verify the KPI cards against a pivot table. (2) Add a Pivot + Slicer for Region and Channel. (3) Add a KPI 'Average revenue per order line' with conditional formatting that turns red below Rs. 2,000. (4) Write 3 insights and 1 recommendation in a text box.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
12320730
0.2289
3151191
```

**Practical exercise - what your answer should produce:**

```text
category
Electronics       7086801.0
Home & Kitchen    1928444.0
Fashion           1921219.0
Name: revenue, dtype: float64
```

## 11. Common mistakes
- Too many visuals and colours.
- Charts pointing at raw data (slow, hard to audit).
- No title/units/date range.
- Insights missing: the dashboard shows numbers but no message.

## 12. Best practices
- Reconcile every KPI to the source.
- Use consistent number formats.
- Add a 'last refreshed' note and data source.
- Test with a colleague: can they answer the key question in 10 seconds?

## 13. Beginner questions
1. What goes at the top of a dashboard?

## 14. Intermediate questions
1. Which chart for trend over time?

## 15. Advanced questions
1. How do you make several pivots respond to one slicer?

## 16. Interview questions
1. Walk me through a dashboard you built.
2. How many visuals should a dashboard have?

## 17. Detailed solutions
**Practical exercise**

```text
Insights example: Electronics drives most revenue; West and South lead; Website channel has lowest revenue per line -> test shipping offers.
```
Insights must contain a number and an action.

**Beginner questions**

1. The KPI cards (headline numbers).

**Intermediate questions**

1. Line (or column for few periods).

**Advanced questions**

1. Right-click the slicer > Report Connections > tick all pivots (they must share the same data cache).

**Interview questions**

1. Business question -> KPIs -> data model/calcs -> visuals -> insights -> action. Mention how you validated numbers.
2. Usually 5-8; each should answer a distinct question.

## 18. Completion checklist
- [ ] I can plan a dashboard from KPIs and questions
- [ ] I can build KPI cards and formula-driven summary tables
- [ ] I can choose the right chart for each question
- [ ] I can add slicers, timelines and conditional formatting
- [ ] I can apply layout and colour rules
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
