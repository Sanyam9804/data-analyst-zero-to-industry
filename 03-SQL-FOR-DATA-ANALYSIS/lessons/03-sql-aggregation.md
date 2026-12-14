# Lesson 3: Aggregate Functions, GROUP BY and HAVING

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `03-sql-aggregation.md`

## 1. Topic introduction
Aggregation turns thousands of rows into the summaries that stakeholders read: totals, averages, counts per group.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use COUNT, SUM, AVG, MIN, MAX
- Group results with GROUP BY and filter groups with HAVING
- Count distinct values
- Use FILTER for conditional aggregates

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- `COUNT(*)` counts rows; `COUNT(col)` counts non-NULL; `COUNT(DISTINCT col)` counts unique values. `SUM`, `AVG`, `MIN`, `MAX` ignore NULLs.
- `GROUP BY a, b` makes one output row per combination; every selected column is either grouped or aggregated.
- `HAVING` filters on aggregated values (`HAVING COUNT(*) > 10`).
- **FILTER**: `COUNT(*) FILTER (WHERE status='Returned')` is a clean conditional aggregate (portable alternative: `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`).
- Avoid integer division: `100.0 * a / b`.
- A pitfall: joining before aggregating can duplicate rows and inflate sums ("fan-out"). Aggregate at the right grain.

## 5. Why it is important
Almost every business metric (revenue by region, orders per month) is an aggregation.

## 6. Real-world business example
Weekly MIS: orders and revenue by channel for the last quarter.

## 7. Syntax or formula
SELECT group_col, COUNT(*), SUM(x), AVG(x)
FROM t
WHERE row_filter
GROUP BY group_col
HAVING aggregate_filter
ORDER BY 2 DESC;

## 8. Step-by-step demonstration
**The code**

```sql
SELECT channel,
       COUNT(*) AS orders,
       COUNT(DISTINCT customer_id) AS customers,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 1) AS return_pct
FROM orders
GROUP BY channel
HAVING COUNT(*) > 100
ORDER BY orders DESC;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT channel,` | One row per channel. |
| `       COUNT(*) AS orders,` | Number of orders. |
| `       COUNT(DISTINCT customer_id) AS customers,` | Unique customers who ordered. |
| `       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 1) AS return_pct` | Return rate within each channel. |
| `FROM orders` | Source table. |
| `GROUP BY channel` | Define the groups. |
| `HAVING COUNT(*) > 100` | Keep only channels with more than 100 orders. |
| `ORDER BY orders DESC;` | Biggest first. |

## 9. Practical exercise
For each acquisition channel, count customers and show the share of all customers (1 decimal).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
   channel   | orders | customers | return_pct 
-------------+--------+-----------+------------
 Mobile App  |   4148 |      1103 |        5.3
 Website     |   3563 |      1059 |        5.0
 Marketplace |   2409 |       879 |        4.7
 Store       |   1880 |       769 |        5.4
(4 rows)
```

**Practical exercise - what your answer should produce:**

```text
 acquisition_channel | customers | share_pct 
---------------------+-----------+-----------
 Organic Search      |       535 |      26.8
 Paid Search         |       429 |      21.5
 Social Media        |       379 |      19.0
 Referral            |       269 |      13.5
 Email               |       208 |      10.4
 Offline Store       |       180 |       9.0
(6 rows)
```

## 11. Common mistakes
- Selecting a column that is neither grouped nor aggregated (error).
- Using WHERE when you need HAVING.
- Averaging averages instead of weighting.
- Fan-out from joining one-to-many before SUM.

## 12. Best practices
- Aggregate to the grain you need, then join.
- Name every aggregate with an alias.
- Sanity check totals against the table total.

## 13. Beginner questions
1. COUNT(*) vs COUNT(col)?
2. What does HAVING do?

## 14. Intermediate questions
1. How do you count orders per month?

## 15. Advanced questions
1. Why can SUM double-count after a join?

## 16. Interview questions
1. Write a query for customers with more than 5 orders.
2. WHERE vs HAVING?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT acquisition_channel, COUNT(*) AS customers,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM customers
GROUP BY acquisition_channel
ORDER BY customers DESC;
```
SUM(COUNT(*)) OVER () uses a window over the grouped rows to get the grand total (see window lesson).

**Beginner questions**

1. COUNT(*) counts rows; COUNT(col) skips NULLs.
2. Filters groups after aggregation.

**Intermediate questions**

1. GROUP BY DATE_TRUNC('month', order_date) with COUNT(*).

**Advanced questions**

1. A one-to-many join repeats parent rows; aggregate the child table first or use DISTINCT carefully.

**Interview questions**

1. SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id HAVING COUNT(*) > 5;
2. Row filter before grouping vs group filter after.

## 18. Completion checklist
- [ ] I can use COUNT, SUM, AVG, MIN, MAX
- [ ] I can group results with GROUP BY and filter groups with HAVING
- [ ] I can count distinct values
- [ ] I can use FILTER for conditional aggregates
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
