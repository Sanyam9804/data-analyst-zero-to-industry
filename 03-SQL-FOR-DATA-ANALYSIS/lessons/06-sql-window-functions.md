# Lesson 6: Window Functions (ROW_NUMBER, RANK, LAG, LEAD, running totals, moving averages)

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `06-sql-window-functions.md`

## 1. Topic introduction
Window functions calculate across related rows without collapsing them - the key to rankings, growth rates and running totals.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Write OVER (PARTITION BY ... ORDER BY ...)
- Use ROW_NUMBER, RANK, DENSE_RANK, NTILE
- Use LAG/LEAD, FIRST_VALUE/LAST_VALUE
- Build running totals and moving averages with frames
- Know that windows run after WHERE/GROUP BY

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
`function() OVER (PARTITION BY group ORDER BY sort ROWS BETWEEN ... )`
- **PARTITION BY** splits rows into groups (like GROUP BY, but rows stay). **ORDER BY** orders within the partition.
- Ranking: `ROW_NUMBER` (1,2,3), `RANK` (1,1,3), `DENSE_RANK` (1,1,2), `NTILE(n)` (buckets).
- Offsets: `LAG(x, n)` previous, `LEAD(x, n)` next.
- `FIRST_VALUE`, `LAST_VALUE` (needs frame `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`).
- Aggregates as windows: `SUM(x) OVER (ORDER BY d)` running total; `AVG(x) OVER (ORDER BY d ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` 3-row moving average; `SUM(x) OVER ()` grand total.
- You cannot filter on a window result in the same query level: wrap in a CTE/subquery, then WHERE.

## 5. Why it is important
Top-N per group, growth vs last month, YTD, retention and rankings are all window functions - the most-tested advanced SQL topic.

## 6. Real-world business example
Month-over-month revenue growth: LAG(revenue) OVER (ORDER BY month).

## 7. Syntax or formula
SUM(x) OVER (PARTITION BY g ORDER BY d)
ROW_NUMBER() OVER (PARTITION BY g ORDER BY x DESC)
LAG(x, 1) OVER (ORDER BY d)

## 8. Step-by-step demonstration
**The code**

```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS revenue
  FROM orders o JOIN sales s USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY 1
)
SELECT month, ROUND(revenue) AS revenue,
       ROUND(100*(revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS mom_pct,
       ROUND(SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) AS ytd
FROM m ORDER BY month DESC LIMIT 6;
```

**Line by line**

| Line | What it does |
|---|---|
| `WITH m AS (` | Monthly revenue step. |
| `  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS revenue` | Revenue per month. |
| `  FROM orders o JOIN sales s USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY 1` | Valid orders, grouped by month. |
| `)` | End of CTE. |
| `SELECT month, ROUND(revenue) AS revenue,` | Show the month and revenue. |
| `       ROUND(100*(revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS mom_pct,` | Growth vs the previous row (month). |
| `       ROUND(SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) AS ytd` | Running total that restarts each year. |
| `FROM m ORDER BY month DESC LIMIT 6;` | Latest six months. |

## 9. Practical exercise
Rank all employees by salary within their department and show the top 2 per department with department name.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
   month    | revenue | mom_pct |   ytd    
------------+---------+---------+----------
 2025-12-01 | 2110352 |    -7.7 | 20755466
 2025-11-01 | 2286992 |    11.5 | 18645114
 2025-10-01 | 2051606 |    10.6 | 16358122
 2025-09-01 | 1855033 |    11.2 | 14306516
 2025-08-01 | 1667659 |     7.8 | 12451483
 2025-07-01 | 1546277 |    -5.2 | 10783824
(6 rows)
```

**Practical exercise - what your answer should produce:**

```text
 department_name  | first_name | last_name  |  salary   | rn 
------------------+------------+------------+-----------+----
 Customer Support | Isha       | Sharma     |  66500.00 |  1
 Customer Support | Ananya     | Sandhu     |  63500.00 |  2
 Data & Analytics | Aarav      | Yadav      | 144000.00 |  1
 Data & Analytics | Shreya     | Sandhu     | 112000.00 |  2
 Engineering      | Varun      | Reddy      | 186000.00 |  1
 Engineering      | Vikram     | Menon      | 181000.00 |  2
 Finance          | Farhan     | Shah       | 124500.00 |  1
 Finance          | Imran      | Das        | 105000.00 |  2
 Human Resources  | Vihaan     | Reddy      |  88500.00 |  1
 Human Resources  | Varun      | Das        |  79000.00 |  2
 Marketing        | Meera      | Gupta      |  97000.00 |  1
 Marketing        | Rohan      | Patel      |  92000.00 |  2
 Operations       | Siddharth  | Sharma     |  98500.00 |  1
 Operations       | Rohan      | Bhatia     |  94500.00 |  2
 Sales            | Arjun      | Yadav      |  85000.00 |  1
 Sales            | Manish     | Chatterjee |  80500.00 |  2
(16 rows)
```

## 11. Common mistakes
- Filtering on a window function in WHERE.
- Forgetting ORDER BY inside OVER for running totals.
- LAST_VALUE with the default frame.
- Using ROW_NUMBER when ties should share rank.

## 12. Best practices
- Make windows deterministic (add a tie-breaker).
- Compute windows in a CTE then filter.
- Name the window with WINDOW w AS (...) when reused.

## 13. Beginner questions
1. What does PARTITION BY do?
2. RANK vs DENSE_RANK?

## 14. Intermediate questions
1. How do you compute a running total?

## 15. Advanced questions
1. How do you get the top 3 per group?

## 16. Interview questions
1. Explain window vs aggregate functions.
2. Find the second highest salary.

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT department_name, first_name, last_name, salary, rn
FROM (
  SELECT d.department_name, e.first_name, e.last_name, e.salary,
         ROW_NUMBER() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC, e.employee_id) AS rn
  FROM employees e JOIN departments d USING (department_id)
) t
WHERE rn <= 2
ORDER BY department_name, rn;
```
ROW_NUMBER inside a subquery, filter outside.

**Beginner questions**

1. Splits rows into independent groups for the window calculation.
2. RANK leaves gaps after ties; DENSE_RANK does not.

**Intermediate questions**

1. SUM(x) OVER (ORDER BY date).

**Advanced questions**

1. ROW_NUMBER/RANK in a subquery then filter rn <= 3.

**Interview questions**

1. Aggregates collapse rows into one per group; windows keep every row and add a computed column.
2. DENSE_RANK() OVER (ORDER BY salary DESC) = 2 in a subquery.

## 18. Completion checklist
- [ ] I can write OVER (PARTITION BY ... ORDER BY ...)
- [ ] I can use ROW_NUMBER, RANK, DENSE_RANK, NTILE
- [ ] I can use LAG/LEAD, FIRST_VALUE/LAST_VALUE
- [ ] I can build running totals and moving averages with frames
- [ ] I can know that windows run after WHERE/GROUP BY
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
