# Lesson 5: CASE WHEN, Subqueries, UNION, CTEs, Views and Temp Tables

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `05-sql-case-subqueries-cte.md`

## 1. Topic introduction
Intermediate SQL tools that let you build multi-step logic readably.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create labels and buckets with CASE WHEN
- Write scalar, IN, EXISTS and correlated subqueries
- Combine results with UNION / UNION ALL
- Use CTEs (also multiple), views and temporary tables
- Handle NULLs with COALESCE/NULLIF

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **CASE WHEN** `CASE WHEN cond THEN a WHEN cond2 THEN b ELSE c END` for rules and bands.
- **Subquery**: a query inside another: scalar `(SELECT AVG(x) ...)`, `IN (SELECT ...)`, `EXISTS (SELECT 1 ...)`, or in FROM as a derived table. **Correlated**: references the outer row.
- **UNION** (distinct) / **UNION ALL** (keep all). Columns must match in number and type. INTERSECT / EXCEPT are set operations.
- **CTE**: `WITH name AS (...)` - name a step; chain several with commas; makes SQL read top to bottom.
- **View**: saved query (`CREATE VIEW`). **Temp table**: stores intermediate results for your session.
- **NULL handling:** `COALESCE(a, b, 0)` first non-null; `NULLIF(a, 0)` returns NULL when a=0 (avoid divide-by-zero).

## 5. Why it is important
Business rules (segments, bands) and multi-step metrics need these tools; CTEs are expected in interviews.

## 6. Real-world business example
Customer tiers: Gold if lifetime revenue >= 50,000; computed per customer in one CTE, labelled with CASE.

## 7. Syntax or formula
WITH step1 AS (SELECT ...), step2 AS (SELECT ... FROM step1) SELECT ... FROM step2;
CASE WHEN x < 10 THEN 'Low' WHEN x < 50 THEN 'Mid' ELSE 'High' END

## 8. Step-by-step demonstration
**The code**

```sql
WITH spend AS (
  SELECT o.customer_id, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS total
  FROM orders o JOIN sales s USING (order_id)
  WHERE o.status <> 'Cancelled' GROUP BY o.customer_id
)
SELECT CASE WHEN total >= 50000 THEN 'Gold' WHEN total >= 20000 THEN 'Silver' ELSE 'Bronze' END AS tier,
       COUNT(*) AS customers, ROUND(AVG(total)) AS avg_spend
FROM spend GROUP BY 1 ORDER BY MIN(total) DESC;
```

**Line by line**

| Line | What it does |
|---|---|
| `WITH spend AS (` | Step 1: per-customer revenue. |
| `  SELECT o.customer_id, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS total` | Revenue formula. |
| `  FROM orders o JOIN sales s USING (order_id)` | Join order headers to lines. |
| `  WHERE o.status <> 'Cancelled' GROUP BY o.customer_id` | Valid orders only. |
| `)` | End of CTE. |
| `SELECT CASE WHEN total >= 50000 THEN 'Gold' WHEN total >= 20000 THEN 'Silver' ELSE 'Bronze' END AS tier,` | Label tiers. |
| `       COUNT(*) AS customers, ROUND(AVG(total)) AS avg_spend` | Summarise each tier. |
| `FROM spend GROUP BY 1 ORDER BY MIN(total) DESC;` | Order from highest tier. |

## 9. Practical exercise
Using a CTE, list how many products are above vs below the average price of their own category.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
  tier  | customers | avg_spend 
--------+-----------+-----------
 Gold   |       310 |    110881
 Silver |       367 |     32142
 Bronze |       778 |      6960
(3 rows)
```

**Practical exercise - what your answer should produce:**

```text
  position   | products 
-------------+----------
 Above       |       49
 At or below |       71
(2 rows)
```

## 11. Common mistakes
- Overlapping CASE branches order.
- Using UNION when UNION ALL is intended (slower and removes rows).
- NOT IN with NULLs in the subquery (returns nothing).
- Referencing a CTE before defining it.

## 12. Best practices
- Name CTEs by what they hold.
- Prefer EXISTS over IN for large subqueries.
- Use views for shared logic.

## 13. Beginner questions
1. What does COALESCE do?
2. UNION vs UNION ALL?

## 14. Intermediate questions
1. What is a correlated subquery?

## 15. Advanced questions
1. Why can NOT IN fail with NULLs?

## 16. Interview questions
1. CTE vs subquery vs temp table?
2. What is a view?

## 17. Detailed solutions
**Practical exercise**

```sql
WITH avgp AS (SELECT category, AVG(unit_price) AS a FROM products GROUP BY category)
SELECT CASE WHEN p.unit_price > avgp.a THEN 'Above' ELSE 'At or below' END AS position, COUNT(*) AS products
FROM products p JOIN avgp USING (category)
GROUP BY 1 ORDER BY 1;
```
The CTE gives each category's average; CASE compares each product to it.

**Beginner questions**

1. Returns the first non-NULL argument.
2. UNION removes duplicates; UNION ALL keeps them.

**Intermediate questions**

1. A subquery that uses columns of the outer query and is evaluated per outer row.

**Advanced questions**

1. If the list contains a NULL, the comparison is unknown for every row, so no rows match; use NOT EXISTS.

**Interview questions**

1. CTE: readable named step; subquery: inline; temp table: stored and reusable, can be indexed.
2. A stored query that behaves like a table but holds no data (unless materialized).

## 18. Completion checklist
- [ ] I can create labels and buckets with CASE WHEN
- [ ] I can write scalar, IN, EXISTS and correlated subqueries
- [ ] I can combine results with UNION / UNION ALL
- [ ] I can use CTEs (also multiple), views and temporary tables
- [ ] I can handle NULLs with COALESCE/NULLIF
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
