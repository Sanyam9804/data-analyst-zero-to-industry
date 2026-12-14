# SQL Interview Questions (15)

For each question: difficulty, ideal answer, simple explanation, practical example, follow-ups, common mistakes. Practise answering OUT LOUD first. Code results were produced by running the code on the practice data.

## SQL Q1. What is the difference between WHERE and HAVING?
**Difficulty:** Easy

**Ideal answer:** WHERE filters rows before grouping; HAVING filters groups after aggregation and can use aggregate functions.

**Simple explanation:** Rows first, groups second.

**Practical example:** Customers with more than 5 orders: GROUP BY customer_id HAVING COUNT(*) > 5.

```sql
SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id HAVING COUNT(*) > 15 ORDER BY orders DESC, customer_id LIMIT 3;
```
Result (executed):
```text
 customer_id | orders 
-------------+--------
        1586 |    123
        1480 |    116
          70 |    103
(3 rows)
```

**Follow-up questions:**
- Can you use an alias in HAVING?
- Order of execution?

**Common mistakes:** Putting an aggregate in WHERE.

## SQL Q2. Explain INNER, LEFT, RIGHT and FULL joins.
**Difficulty:** Easy

**Ideal answer:** INNER keeps matching rows; LEFT keeps all left rows plus matches; RIGHT the reverse; FULL keeps all rows from both. Unmatched sides show NULL.

**Simple explanation:** Which side's unmatched rows you keep.

**Practical example:** LEFT JOIN customers to orders to see customers who never ordered.

```sql
SELECT COUNT(*) AS never_ordered FROM customers c LEFT JOIN orders o USING (customer_id) WHERE o.order_id IS NULL;
```
Result (executed):
```text
 never_ordered 
---------------
           524
(1 row)
```

**Follow-up questions:**
- How do you find unmatched rows?
- What is a CROSS JOIN?

**Common mistakes:** Filtering the right table in WHERE of a LEFT JOIN.

## SQL Q3. How do you find duplicate records?
**Difficulty:** Medium

**Ideal answer:** GROUP BY the key columns HAVING COUNT(*) > 1; or ROW_NUMBER() OVER (PARTITION BY keys ORDER BY id) and select rn > 1; delete with the CTE/ctid.

**Simple explanation:** Group by what defines 'same' and look for counts above 1.

**Practical example:** Duplicate customer names.

```sql
SELECT first_name, last_name, COUNT(*) AS n FROM customers GROUP BY first_name, last_name HAVING COUNT(*) > 4 ORDER BY n DESC, 1, 2 LIMIT 3;
```
Result (executed):
```text
 first_name | last_name | n 
------------+-----------+---
 Meera      | Joshi     | 8
 Siddharth  | Kapoor    | 8
 Diya       | Nair      | 7
(3 rows)
```

**Follow-up questions:**
- How would you delete them?
- How do you prevent them?

**Common mistakes:** Not defining which columns make a duplicate.

## SQL Q4. What is a CTE and why use it?
**Difficulty:** Medium

**Ideal answer:** A Common Table Expression (WITH name AS (...)) names a subquery step. It improves readability, allows reuse in the same query, supports recursion.

**Simple explanation:** A named temporary result inside one query.

**Practical example:** Compute order totals in a CTE, then bucket them.

```sql
WITH t AS (SELECT order_id, SUM(quantity*unit_price) AS total FROM sales GROUP BY order_id) SELECT COUNT(*) FILTER (WHERE total>=5000) AS large_orders, COUNT(*) AS orders FROM t;
```
Result (executed):
```text
 large_orders | orders 
--------------+--------
         3388 |  12000
(1 row)
```

**Follow-up questions:**
- CTE vs subquery vs temp table?
- What is a recursive CTE?

**Common mistakes:** Assuming CTEs always speed things up.

## SQL Q5. Find the second highest salary.
**Difficulty:** Medium

**Ideal answer:** DENSE_RANK() OVER (ORDER BY salary DESC) = 2 in a subquery, or SELECT MAX(salary) WHERE salary < (SELECT MAX(salary)). LIMIT 1 OFFSET 1 on DISTINCT salaries also works.

**Simple explanation:** Rank salaries and pick rank 2, handling ties.

**Practical example:** Returns the second distinct salary.

```sql
SELECT DISTINCT salary FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) rk FROM employees) t WHERE rk = 2;
```
Result (executed):
```text
  salary   
-----------
 181000.00
(1 row)
```

**Follow-up questions:**
- Nth highest per department?
- What if there are ties?

**Common mistakes:** Using ROW_NUMBER which ignores ties.

## SQL Q6. Explain window functions with an example.
**Difficulty:** Hard

**Ideal answer:** Functions that compute across a set of rows related to the current row (OVER with PARTITION BY/ORDER BY) without collapsing rows: ROW_NUMBER, RANK, LAG/LEAD, running SUM, moving AVG.

**Simple explanation:** Like GROUP BY but you keep every row.

**Practical example:** Month-over-month growth with LAG; top 3 per department with ROW_NUMBER.

```sql
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders FROM orders GROUP BY 1) SELECT month, orders, orders - LAG(orders) OVER (ORDER BY month) AS change FROM m ORDER BY month DESC LIMIT 3;
```
Result (executed):
```text
   month    | orders | change 
------------+--------+--------
 2025-12-01 |    498 |    -13
 2025-11-01 |    511 |      2
 2025-10-01 |    509 |     73
(3 rows)
```

**Follow-up questions:**
- Difference between RANK and DENSE_RANK?
- Why can't you filter on a window result in WHERE?

**Common mistakes:** Forgetting ORDER BY inside OVER for running totals.

## SQL Q7. How would you calculate retention or repeat purchase rate in SQL?
**Difficulty:** Hard

**Ideal answer:** Define active; per customer count orders; repeat rate = customers with >= 2 orders / customers with >= 1; for cohort retention compute first-order month, activity months, offset and divide by cohort size.

**Simple explanation:** Count customers who come back.

**Practical example:** Repeat rate in the case study.

```sql
SELECT ROUND(100.0*COUNT(*) FILTER (WHERE n>=2)/COUNT(*),1) AS repeat_pct FROM (SELECT customer_id, COUNT(*) n FROM orders WHERE status<>'Cancelled' GROUP BY 1) t;
```
Result (executed):
```text
 repeat_pct 
------------
       78.5
(1 row)
```

**Follow-up questions:**
- How do you handle cancelled orders?
- How do you build a retention triangle?

**Common mistakes:** Counting orders instead of distinct customers.

## SQL Q8. What is the difference between UNION and UNION ALL?
**Difficulty:** Medium

**Ideal answer:** UNION removes duplicates (extra sort/hash work); UNION ALL keeps all rows and is faster. Both need matching columns and types.

**Simple explanation:** Stack results with or without dedup.

**Practical example:** Combine monthly tables with UNION ALL.

**Follow-up questions:**
- When is UNION correct?
- INTERSECT/EXCEPT?

**Common mistakes:** Using UNION when duplicates are legitimate rows.

## SQL Q9. How do you handle NULLs in SQL?
**Difficulty:** Medium

**Ideal answer:** Use IS NULL / IS NOT NULL; COALESCE for defaults; NULLIF to avoid divide by zero; remember COUNT(col) ignores NULLs, aggregates skip NULLs, NULL comparisons are unknown, NOT IN with NULL returns nothing.

**Simple explanation:** NULL means unknown, so it needs special tests.

**Practical example:** COALESCE(manager_id, 0).

```sql
SELECT COUNT(*) AS rows, COUNT(email) AS with_email, COUNT(*) - COUNT(email) AS missing FROM customers;
```
Result (executed):
```text
 rows | with_email | missing 
------+------------+---------
 2000 |       1868 |     132
(1 row)
```

**Follow-up questions:**
- What does NULL = NULL return?
- How do NULLs sort?

**Common mistakes:** Using = NULL.

## SQL Q10. How do you optimise a slow query?
**Difficulty:** Hard

**Ideal answer:** Read EXPLAIN (ANALYZE); check seq scans on big tables; add indexes on filter/join columns; make filters sargable; select fewer columns; aggregate before joining; avoid DISTINCT/ORDER BY on huge sets; update statistics; consider materialised views.

**Simple explanation:** Find the expensive step, then reduce rows early or add an index.

**Practical example:** Replacing EXTRACT(YEAR ...) with a date range lets the index on order_date work.

```sql
EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE customer_id = 100;
```
Result (executed):
```text
                   QUERY PLAN                   
------------------------------------------------
 Bitmap Heap Scan on orders
   Recheck Cond: (customer_id = 100)
   ->  Bitmap Index Scan on idx_orders_customer
         Index Cond: (customer_id = 100)
(4 rows)
```

**Follow-up questions:**
- What is a covering index?
- When is an index not used?

**Common mistakes:** Adding indexes everywhere.

## SQL Q11. Difference between DELETE, TRUNCATE and DROP?
**Difficulty:** Medium

**Ideal answer:** DELETE removes selected rows (can filter, logged, can rollback in a transaction); TRUNCATE empties the table quickly (no filter); DROP removes the table itself.

**Simple explanation:** Some rows, all rows, or the table.

**Practical example:** TRUNCATE a staging table before each load.

**Follow-up questions:**
- Which can be rolled back in PostgreSQL?
- Does TRUNCATE reset sequences?

**Common mistakes:** Running DELETE without WHERE.

## SQL Q12. What are primary and foreign keys?
**Difficulty:** Medium

**Ideal answer:** A primary key uniquely identifies each row (unique, not null). A foreign key references a primary key in another table to enforce referential integrity.

**Simple explanation:** ID and a pointer to another table's ID.

**Practical example:** orders.customer_id -> customers.customer_id.

**Follow-up questions:**
- Can a foreign key be NULL?
- What is a composite key?

**Common mistakes:** Assuming foreign keys are indexed automatically.

## SQL Q13. Write a query for the top 3 products by revenue in each category.
**Difficulty:** Hard

**Ideal answer:** Aggregate revenue per product, rank with ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC), filter rn <= 3 in an outer query.

**Simple explanation:** Rank within each group then keep the first three.

**Practical example:** Typical top-N-per-group.

```sql
WITH p AS (SELECT pr.category, pr.product_name, SUM(s.quantity*s.unit_price) AS rev FROM sales s JOIN products pr USING (product_id) GROUP BY 1,2), r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY rev DESC) rn FROM p) SELECT category, product_name, ROUND(rev) AS rev FROM r WHERE rn <= 1 ORDER BY category;
```
Result (executed):
```text
      category      |       product_name        |   rev   
--------------------+---------------------------+---------
 Beauty             | Glowy Conditioner 088     |  291795
 Books & Stationery | Doodle Fiction Novel 119  |  160121
 Electronics        | Zenix Headphones 022      | 2454363
 Fashion            | Threadly Palazzo Set 052  |  705812
 Home & Kitchen     | CookPro Non-stick Pan 049 |  763851
 Sports             | Zenfit Skipping Rope 099  |  385520
(6 rows)
```

**Follow-up questions:**
- RANK vs ROW_NUMBER?
- LATERAL alternative?

**Common mistakes:** Trying to use the window in WHERE.

## SQL Q14. How do you calculate a running total and a moving average?
**Difficulty:** Medium

**Ideal answer:** SUM(x) OVER (ORDER BY date) for running; AVG(x) OVER (ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) for a 3-row moving average.

**Simple explanation:** Accumulate or average a sliding window.

**Practical example:** YTD revenue by month.

**Follow-up questions:**
- How do you restart each year?
- ROWS vs RANGE?

**Common mistakes:** Missing ORDER BY.

## SQL Q15. How would you investigate 'orders table row count differs between two reports'?
**Difficulty:** Hard

**Ideal answer:** Compare definitions and filters (status, date field, time zone), reconcile counts by status/day, look for duplicates or late-arriving data, check join fan-out, and document the agreed definition.

**Simple explanation:** Find the first day or status where the numbers diverge.

**Practical example:** Cancelled orders included in one report only.

**Follow-up questions:**
- Which query first?
- How would you prevent it?

**Common mistakes:** Assuming one report is wrong without comparing definitions.
