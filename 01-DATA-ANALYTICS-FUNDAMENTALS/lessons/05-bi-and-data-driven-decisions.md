# Lesson 5: Business Intelligence and Data-Driven Decision-Making

> Module: 01-DATA-ANALYTICS-FUNDAMENTALS | Lesson file: `05-bi-and-data-driven-decisions.md`

## 1. Topic introduction
Business Intelligence (BI) is the system of dashboards and reports that lets a company see its performance. This lesson explains BI and what 'data-driven' really means.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define business intelligence
- List BI components (sources, warehouse, ETL, model, dashboards)
- Explain data-driven vs gut-feel decisions
- Define KPI and give examples

## 3. Prerequisites
None - this lesson starts from zero.

## 4. Concept explanation
**Business Intelligence** = people, processes and tools that turn operational data into regular, trusted reporting.

**BI architecture (simple)**
`Source systems (orders, HR, finance) -> ETL/ELT -> Data warehouse/Database -> Data model (facts + dimensions) -> Dashboards/Reports -> Decisions`

**KPI (Key Performance Indicator):** a measurable number tied to a goal. Good KPIs are *specific, measurable, owned, time-bound*. Examples: Revenue, Gross margin %, Average order value, Repeat purchase rate, Customer churn %, Employee attrition %, Cost per acquisition.

**Data-driven decision making** means: define the decision -> pick the metric -> collect evidence -> decide -> measure the result. It does *not* mean ignoring experience; it means testing it.

**Reporting vs analysis:** reporting says *what* (repeatable, scheduled). Analysis says *why / so what* (one-off, investigative). BI covers reporting plus self-service exploration.

## 5. Why it is important
Most entry-level analyst jobs (MIS, reporting, BI analyst) are BI jobs: building and maintaining trusted KPI reports.

## 6. Real-world business example
ShopSphere's weekly MIS report shows revenue, orders, AOV, return rate and stock-outs. When return rate crosses 6%, an alert triggers a deep-dive analysis.

## 7. Syntax or formula
Average Order Value (AOV) = Total revenue / Number of orders
Return rate = Returned orders / Delivered+Returned orders

## 8. Step-by-step demonstration
**The code**

```sql
SELECT TO_CHAR(o.order_date, 'YYYY') AS year,
       COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(line_revenue)) AS revenue,
       ROUND(SUM(line_revenue)/COUNT(DISTINCT o.order_id)) AS aov
FROM orders o JOIN sales_detail d ON d.order_id = o.order_id
WHERE o.status <> 'Cancelled' GROUP BY 1 ORDER BY 1;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT TO_CHAR(o.order_date, 'YYYY') AS year,` | Year label for each KPI row. |
| `       COUNT(DISTINCT o.order_id) AS orders,` | Number of distinct orders. |
| `       ROUND(SUM(line_revenue)) AS revenue,` | Total revenue (from the sales_detail view). |
| `       ROUND(SUM(line_revenue)/COUNT(DISTINCT o.order_id)) AS aov` | KPI: average order value. |
| `FROM orders o JOIN sales_detail d ON d.order_id = o.order_id` | Join orders with their revenue lines. |
| `WHERE o.status <> 'Cancelled' GROUP BY 1 ORDER BY 1;` | Exclude cancelled orders, one row per year. |

## 9. Practical exercise
Write a query that returns the *return rate* (returned orders / all non-cancelled orders) per year, as a percentage with 1 decimal.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
 year | orders | revenue  | aov  
------+--------+----------+------
 2023 |   3080 | 13873157 | 4504
 2024 |   3787 | 16955676 | 4477
 2025 |   4534 | 20755466 | 4578
(3 rows)
```

**Practical exercise - what your answer should produce:**

```text
 year | return_rate_pct 
------+-----------------
 2023 |             5.5
 2024 |             5.7
 2025 |             5.0
(3 rows)
```

## 11. Common mistakes
- Defining a KPI differently in different reports.
- Too many KPIs on one dashboard.
- Reporting a KPI with no target or comparison.

## 12. Best practices
- Write each KPI's definition and owner in a KPI dictionary.
- Show KPIs with a comparison (vs last period, vs target).
- Limit a dashboard page to 5-7 key visuals.

## 13. Beginner questions
1. What is a KPI?
2. Name three KPIs for an e-commerce company.

## 14. Intermediate questions
1. What is the difference between reporting and analysis?

## 15. Advanced questions
1. Two teams report different 'monthly revenue' numbers. How do you resolve it?

## 16. Interview questions
1. What is Business Intelligence?
2. What does data-driven mean to you?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT EXTRACT(YEAR FROM order_date)::int AS year,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 1) AS return_rate_pct
FROM orders
WHERE status <> 'Cancelled'
GROUP BY 1 ORDER BY 1;
```
`FILTER (WHERE ...)` counts only returned orders; dividing by all non-cancelled orders gives the rate.

**Beginner questions**

1. A measurable value that shows progress toward a business goal.
2. Revenue, average order value, conversion rate (also return rate, CAC, repeat rate).

**Intermediate questions**

1. Reporting is routine 'what happened'; analysis investigates 'why' and 'what next'.

**Advanced questions**

1. Compare definitions (gross vs net of returns, order date vs ship date, cancelled included?), trace to the source table, agree one definition in a KPI dictionary and build a single certified dataset.

**Interview questions**

1. Tools and processes that collect, model and present business data as trusted dashboards/reports for decision making.
2. Decisions backed by measurable evidence and followed by measuring results, while still using domain judgment.

## 18. Completion checklist
- [ ] I can define business intelligence
- [ ] I can list BI components (sources, warehouse, ETL, model, dashboards)
- [ ] I can explain data-driven vs gut-feel decisions
- [ ] I can define KPI and give examples
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
