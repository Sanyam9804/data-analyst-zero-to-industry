# Lesson 1: Power BI Fundamentals (Desktop, Service, Architecture, Connection Modes)

> Module: 05-POWER-BI | Lesson file: `01-powerbi-fundamentals.md`

## 1. Topic introduction
Power BI is Microsoft's BI platform: connect to data, model it, build visuals and share them. This lesson maps the product and its parts.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Differentiate Power BI Desktop, Service and Mobile
- Describe the architecture: data sources -> Power Query -> data model -> DAX -> report -> Service
- Choose between Import, DirectQuery and Live connection
- Connect to Excel, CSV and SQL (PostgreSQL) sources

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

- **Power BI Desktop** (free Windows app): build the model and report (.pbix). **Power BI Service** (app.powerbi.com): publish, share, schedule refresh, dashboards, workspaces. **Mobile**: view.
- **Architecture:** Source -> **Power Query** (clean/shape) -> **Data model** (tables + relationships + DAX) -> **Report** (visuals) -> **Publish** to a workspace -> **Refresh** (gateway for on-premises data).
- **Import mode:** data is copied into the in-memory VertiPaq engine: fastest, scheduled refresh, 1 GB model limit on shared capacity (per dataset). **DirectQuery:** queries run live on the source: always fresh but slower and limits DAX/M features. **Live connection:** to a published dataset or Analysis Services; model is elsewhere. **Composite:** mix.
- **Connect:** Home > Get data > Text/CSV, Excel workbook, PostgreSQL database (Server, Database, optional SQL statement). Use the Navigator to tick tables, then *Transform Data*.
- **Pane layout:** Report view, Table view, Model view, DAX query view.
- Mac users: Desktop runs only on Windows; use a VM/cloud PC or the Service's web authoring.

## 5. Why it is important
Knowing the architecture lets you troubleshoot refresh failures and choose the right mode - a frequent interview topic.

## 6. Real-world business example
ShopSphere's sales dashboard imports 22,000 sales lines nightly from PostgreSQL, refreshed by a gateway at 6 a.m.

## 7. Syntax or formula
Home > Get data > Text/CSV > fact_sales.csv > Transform Data

## 8. Step-by-step demonstration
**The code**

```text
Home > Get data > Text/CSV > select fact_sales.csv
Click Transform Data
Repeat for dim_date, dim_product, dim_customer, dim_employee
Home > Close & Apply
Model view: check relationships
```

**Line by line**

| Line | What it does |
|---|---|
| `Home > Get data > Text/CSV > select fact_sales.csv` | Open the file preview. |
| `Click Transform Data` | Opens Power Query to clean before loading. |
| `Repeat for dim_date, dim_product, dim_customer, dim_employee` | Load all star-schema tables from 05-POWER-BI/data. |
| `Home > Close & Apply` | Load into the model (Import mode). |
| `Model view: check relationships` | Verify tables connect. |

## 9. Practical exercise
Load the five star-schema files and report the row count of fact_sales shown in the Table view (Data pane).

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
22081
```

**Practical exercise - what your answer should produce:**

```text
22081
```

## 11. Common mistakes
- Using DirectQuery by default when Import would be faster.
- Loading unneeded columns.
- Mixing time zones.

## 12. Best practices
- Import by default.
- Name tables fact_ / dim_.
- Keep source files in a stable folder or use a parameter for the path.

## 13. Beginner questions
1. What is the difference between Desktop and Service?
2. What does Import mode do?

## 14. Intermediate questions
1. When would you use DirectQuery?

## 15. Advanced questions
1. Why might a dataset refresh fail in the Service?

## 16. Interview questions
1. Explain Power BI architecture.

## 17. Detailed solutions
**Practical exercise**

```text
Row count: see expected result; Table view shows 22,081 rows for fact_sales.
```
Your count should equal the expected value.

**Beginner questions**

1. Desktop builds models/reports; Service hosts, shares and refreshes them.
2. Copies data into the model for fast in-memory queries.

**Intermediate questions**

1. When data is huge or must be real-time and the source can handle the query load.

**Advanced questions**

1. Credentials changed, gateway offline, source schema changed, or timeout.

**Interview questions**

1. Sources -> Power Query -> model -> DAX -> report -> publish -> refresh (gateway).

## 18. Completion checklist
- [ ] I can differentiate Power BI Desktop, Service and Mobile
- [ ] I can describe the architecture: data sources -> Power Query -> data model -> DAX -> report -> Service
- [ ] I can choose between Import, DirectQuery and Live connection
- [ ] I can connect to Excel, CSV and SQL (PostgreSQL) sources
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
