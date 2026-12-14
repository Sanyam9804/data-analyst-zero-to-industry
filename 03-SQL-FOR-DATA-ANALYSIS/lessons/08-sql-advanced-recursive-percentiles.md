# Lesson 8: Advanced SQL - Recursive CTEs, Percentiles, Pivots, Cohorts

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `08-sql-advanced-recursive-percentiles.md`

## 1. Topic introduction
Patterns that separate strong analysts: hierarchies, medians, conditional pivots, cohort retention and funnels.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Write a recursive CTE
- Compute medians and percentiles
- Pivot with conditional aggregation
- Build a cohort retention table
- Compute funnels and gaps

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **Recursive CTE:** `WITH RECURSIVE t AS (anchor UNION ALL recursive_part JOIN t ...)`: walks hierarchies (org charts) and builds sequences.
- **Percentiles:** `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY x)` (median, interpolated), `PERCENTILE_DISC`.
- **Pivot:** `COUNT(*) FILTER (WHERE col = 'x')` per column.
- **Cohorts:** cohort = period of first activity; offset = months since cohort; retention = active customers in offset / cohort size.
- **Funnel:** counts surviving each step, with step and overall conversion.
- **Gaps and islands:** `date - ROW_NUMBER()` identifies consecutive runs.

## 5. Why it is important
These patterns appear in senior interviews and real product analytics.

## 6. Real-world business example
Retention analysis of customers by first-order month.

## 7. Syntax or formula
WITH RECURSIVE t AS (SELECT ... UNION ALL SELECT ... FROM t JOIN ...) SELECT * FROM t;

## 8. Step-by-step demonstration
**The code**

```sql
WITH RECURSIVE tree AS (
  SELECT employee_id, manager_id, 0 AS depth FROM employees WHERE manager_id IS NULL
  UNION ALL
  SELECT e.employee_id, e.manager_id, t.depth + 1
  FROM employees e JOIN tree t ON e.manager_id = t.employee_id
)
SELECT depth, COUNT(*) AS employees FROM tree GROUP BY depth ORDER BY depth;
```

**Line by line**

| Line | What it does |
|---|---|
| `WITH RECURSIVE tree AS (` | Begin recursive CTE. |
| `  SELECT employee_id, manager_id, 0 AS depth FROM employees WHERE manager_id IS NULL` | Anchor: the top of the hierarchy. |
| `  UNION ALL` | Append the recursive step. |
| `  SELECT e.employee_id, e.manager_id, t.depth + 1` | Each employee is one level deeper than the manager. |
| `  FROM employees e JOIN tree t ON e.manager_id = t.employee_id` | Find reports of rows found so far. |
| `)` | End. |
| `SELECT depth, COUNT(*) AS employees FROM tree GROUP BY depth ORDER BY depth;` | People per level of the hierarchy. |

## 9. Practical exercise
Compute the median and 90th percentile of order shipping cost for orders with paid shipping (cost > 0).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
 depth | employees 
-------+-----------
     0 |         1
     1 |        66
     2 |       233
(3 rows)
```

**Practical exercise - what your answer should produce:**

```text
 median_cost | p90_cost 
-------------+----------
          99 |      149
(1 row)
```

## 11. Common mistakes
- Infinite recursion (no termination condition).
- Cohort offsets computed with day division.
- Using AVG when median is better for skewed data.

## 12. Best practices
- Test recursive queries with LIMIT.
- Define cohort and retention in writing first.

## 13. Beginner questions
1. What is a recursive CTE for?

## 14. Intermediate questions
1. Median vs average?

## 15. Advanced questions
1. Define cohort retention.

## 16. Interview questions
1. How would you find consecutive login days?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY shipping_cost) AS median_cost,
       PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY shipping_cost) AS p90_cost
FROM orders
WHERE shipping_cost > 0;
```
Ordered-set aggregates.

**Beginner questions**

1. Hierarchies and repeated steps.

**Intermediate questions**

1. Median resists outliers.

**Advanced questions**

1. Share of a cohort still active n periods after start.

**Interview questions**

1. Gaps-and-islands: date minus ROW_NUMBER.

## 18. Completion checklist
- [ ] I can write a recursive CTE
- [ ] I can compute medians and percentiles
- [ ] I can pivot with conditional aggregation
- [ ] I can build a cohort retention table
- [ ] I can compute funnels and gaps
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
