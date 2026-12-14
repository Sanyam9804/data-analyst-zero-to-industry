# SQL Answer Key - Advanced

Every query below was **executed on PostgreSQL 18** against the practice database when this file was built; the output shown is real. DML/DDL questions ran inside a transaction that was rolled back.

## Q177. Rank products by revenue within each category and show the top 2 per category.

**Business problem:** Ranking products.

**Expected output:**
```text
      category      |        product_name        | revenue | rn 
--------------------+----------------------------+---------+----
 Beauty             | Glowy Conditioner 088      |  269702 |  1
 Beauty             | Glowy Compact 081          |  268228 |  2
 Books & Stationery | Inkwell Sketch Pad 118     |  138282 |  1
 Books & Stationery | Doodle Fiction Novel 119   |  135956 |  2
 Electronics        | Zenix Headphones 022       | 2221844 |  1
 Electronics        | Pulsar Smart Watch 007     | 2040607 |  2
 Fashion            | Threadly Palazzo Set 052   |  633800 |  1
 Fashion            | Threadly Polo T-Shirt 055  |  592744 |  2
 Home & Kitchen     | CookPro Non-stick Pan 049  |  661360 |  1
 Home & Kitchen     | HomeNest Mixer Grinder 050 |  621998 |  2
 Sports             | Zenfit Skipping Rope 099   |  348414 |  1
 Sports             | Peak Cricket Bat 093       |  275227 |  2
(12 rows)
```

**Correct SQL:**
```sql
WITH p AS (
  SELECT pr.category, pr.product_name, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN products pr USING (product_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY pr.category, pr.product_id, pr.product_name
), r AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) AS rn
  FROM p
)
SELECT category, product_name, revenue, rn
FROM r
WHERE rn <= 2
ORDER BY category, rn;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH p AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT pr.category, pr.product_name, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN products pr USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY pr.category, pr.product_id, pr.product_name` | Collapses rows into one row per group. |
| `), r AS (` | Continues the statement above. |
| `SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) AS rn` | Chooses the columns/expressions to return. |
| `FROM p` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT category, product_name, revenue, rn` | Chooses the columns/expressions to return. |
| `FROM r` | Names the source table(s) or subquery. |
| `WHERE rn <= 2` | Filters individual rows before any grouping. |
| `ORDER BY category, rn;` | Sorts the result. |

**Why it works:** ROW_NUMBER numbers rows inside each PARTITION; filter on it in an outer query (windows cannot be used in WHERE directly).

**Alternative solution:** `DISTINCT ON or LATERAL join.`

**Performance considerations:** A sort per partition; an index on (category, revenue) can help on large data.

## Q178. Show RANK and DENSE_RANK of employees by salary within the Sales department (top 5).

**Business problem:** Ties in ranking.

**Expected output:**
```text
 first_name | last_name  |  salary  | rnk | dense_rnk 
------------+------------+----------+-----+-----------
 Arjun      | Yadav      | 85000.00 |   1 |         1
 Manish     | Chatterjee | 80500.00 |   2 |         2
 Varun      | Mishra     | 80000.00 |   3 |         3
 Siddharth  | Sandhu     | 64500.00 |   4 |         4
 Farhan     | Mehta      | 64000.00 |   5 |         5
(5 rows)
```

**Correct SQL:**
```sql
SELECT first_name, last_name, salary,
       RANK() OVER (ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rnk
FROM employees
WHERE department_id = 1
ORDER BY salary DESC, employee_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT first_name, last_name, salary,` | Chooses the columns/expressions to return. |
| `RANK() OVER (ORDER BY salary DESC) AS rnk,` | Window function: computes a value across related rows without collapsing them. |
| `DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rnk` | Window function: computes a value across related rows without collapsing them. |
| `FROM employees` | Names the source table(s) or subquery. |
| `WHERE department_id = 1` | Filters individual rows before any grouping. |
| `ORDER BY salary DESC, employee_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** RANK leaves gaps after ties (1,1,3); DENSE_RANK does not (1,1,2).

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q179. Monthly revenue with previous month and MoM growth % for 2025.

**Business problem:** Month over month.

**Expected output:**
```text
   month    | revenue | prev_month | mom_pct 
------------+---------+------------+---------
 2025-01-01 | 1414708 |            |        
 2025-02-01 | 1496365 |    1414708 |     5.8
 2025-03-01 | 1698306 |    1496365 |    13.5
 2025-04-01 | 1508046 |    1698306 |   -11.2
 2025-05-01 | 1489537 |    1508046 |    -1.2
 2025-06-01 | 1630587 |    1489537 |     9.5
 2025-07-01 | 1546277 |    1630587 |    -5.2
 2025-08-01 | 1667659 |    1546277 |     7.8
 2025-09-01 | 1855033 |    1667659 |    11.2
 2025-10-01 | 2051606 |    1855033 |    10.6
 2025-11-01 | 2286992 |    2051606 |    11.5
 2025-12-01 | 2110352 |    2286992 |    -7.7
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT month, ROUND(revenue) AS revenue,
       ROUND(LAG(revenue) OVER (ORDER BY month)) AS prev_month,
       ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS mom_pct
FROM m
WHERE month >= '2025-01-01'
ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue,` | Chooses the columns/expressions to return. |
| `ROUND(LAG(revenue) OVER (ORDER BY month)) AS prev_month,` | Window function: computes a value across related rows without collapsing them. |
| `ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS mom_pct` | Window function: computes a value across related rows without collapsing them. |
| `FROM m` | Names the source table(s) or subquery. |
| `WHERE month >= '2025-01-01'` | Filters individual rows before any grouping. |
| `ORDER BY month;` | Sorts the result. |

**Why it works:** LAG looks at the previous row. The filter is applied after windowing only because it is in the outer query... here the WHERE runs first, so Jan 2025 shows NULL; see the next question for the safe version.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q180. Same as before but Jan 2025 should show growth vs Dec 2024 (compute windows first, filter after).

**Business problem:** Safe MoM with filter after.

**Expected output:**
```text
   month    | revenue | mom_pct 
------------+---------+---------
 2025-01-01 | 1414708 |   -28.8
 2025-02-01 | 1496365 |     5.8
 2025-03-01 | 1698306 |    13.5
 2025-04-01 | 1508046 |   -11.2
 2025-05-01 | 1489537 |    -1.2
 2025-06-01 | 1630587 |     9.5
 2025-07-01 | 1546277 |    -5.2
 2025-08-01 | 1667659 |     7.8
 2025-09-01 | 1855033 |    11.2
 2025-10-01 | 2051606 |    10.6
 2025-11-01 | 2286992 |    11.5
 2025-12-01 | 2110352 |    -7.7
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
, g AS (
  SELECT month, revenue, LAG(revenue) OVER (ORDER BY month) AS prev FROM m
)
SELECT month, ROUND(revenue) AS revenue, ROUND(100 * (revenue - prev) / prev, 1) AS mom_pct
FROM g
WHERE month >= '2025-01-01'
ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `, g AS (` | Continues the clause above (another expression/column, often with an alias). |
| `SELECT month, revenue, LAG(revenue) OVER (ORDER BY month) AS prev FROM m` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue, ROUND(100 * (revenue - prev) / prev, 1) AS mom_pct` | Chooses the columns/expressions to return. |
| `FROM g` | Names the source table(s) or subquery. |
| `WHERE month >= '2025-01-01'` | Filters individual rows before any grouping. |
| `ORDER BY month;` | Sorts the result. |

**Why it works:** Window functions run after WHERE; so compute them in a CTE, then filter.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q181. Monthly revenue 2025 vs same month 2024 with YoY %.

**Business problem:** Year over year.

**Expected output:**
```text
   month    | revenue | last_year | yoy_pct 
------------+---------+-----------+---------
 2025-01-01 | 1414708 |   1032061 |    37.1
 2025-02-01 | 1496365 |   1016028 |    47.3
 2025-03-01 | 1698306 |    902299 |    88.2
 2025-04-01 | 1508046 |   1110312 |    35.8
 2025-05-01 | 1489537 |   1286430 |    15.8
 2025-06-01 | 1630587 |   1407369 |    15.9
 2025-07-01 | 1546277 |   1319857 |    17.2
 2025-08-01 | 1667659 |   1531835 |     8.9
 2025-09-01 | 1855033 |   1571567 |    18.0
 2025-10-01 | 2051606 |   1849636 |    10.9
 2025-11-01 | 2286992 |   1941050 |    17.8
 2025-12-01 | 2110352 |   1987232 |     6.2
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
, y AS (
  SELECT month, revenue, LAG(revenue, 12) OVER (ORDER BY month) AS last_year FROM m
)
SELECT month, ROUND(revenue) AS revenue, ROUND(last_year) AS last_year, ROUND(100 * (revenue - last_year) / last_year, 1) AS yoy_pct
FROM y
WHERE month >= '2025-01-01'
ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `, y AS (` | Continues the clause above (another expression/column, often with an alias). |
| `SELECT month, revenue, LAG(revenue, 12) OVER (ORDER BY month) AS last_year FROM m` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue, ROUND(last_year) AS last_year, ROUND(100 * (revenue - last_year) / last_year, 1) AS yoy_pct` | Chooses the columns/expressions to return. |
| `FROM y` | Names the source table(s) or subquery. |
| `WHERE month >= '2025-01-01'` | Filters individual rows before any grouping. |
| `ORDER BY month;` | Sorts the result. |

**Why it works:** LAG(x, 12) jumps back 12 rows = 12 months when there is one row per month.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q182. For customer 7 show each order date and the date of their next order (LEAD) and days between.

**Business problem:** Next purchase.

**Expected output:**
```text
 order_id | order_date | next_order | days_gap 
----------+------------+------------+----------
     1754 | 2023-04-20 | 2023-07-11 |       82
     2450 | 2023-07-11 | 2023-10-11 |       92
     3281 | 2023-10-11 | 2023-11-24 |       44
     3824 | 2023-11-24 | 2023-11-28 |        4
     3882 | 2023-11-28 | 2024-12-24 |      392
     8117 | 2024-12-24 |            |         
(6 rows)
```

**Correct SQL:**
```sql
SELECT order_id, order_date,
       LEAD(order_date) OVER (ORDER BY order_date, order_id) AS next_order,
       LEAD(order_date) OVER (ORDER BY order_date, order_id) - order_date AS days_gap
FROM orders
WHERE customer_id = 7 AND status <> 'Cancelled'
ORDER BY order_date, order_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT order_id, order_date,` | Chooses the columns/expressions to return. |
| `LEAD(order_date) OVER (ORDER BY order_date, order_id) AS next_order,` | Window function: computes a value across related rows without collapsing them. |
| `LEAD(order_date) OVER (ORDER BY order_date, order_id) - order_date AS days_gap` | Window function: computes a value across related rows without collapsing them. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE customer_id = 7 AND status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `ORDER BY order_date, order_id;` | Sorts the result. |

**Why it works:** LEAD looks forward; use PARTITION BY customer_id to do this for all customers.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q183. Average days between consecutive orders per customer overall (customers with 2+ orders).

**Business problem:** Average repurchase gap.

**Expected output:**
```text
 avg_days_between_orders | gaps 
-------------------------+------
                    64.3 | 9946
(1 row)
```

**Correct SQL:**
```sql
WITH g AS (
  SELECT customer_id, order_date - LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS gap
  FROM orders WHERE status <> 'Cancelled'
)
SELECT ROUND(AVG(gap), 1) AS avg_days_between_orders, COUNT(gap) AS gaps
FROM g;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH g AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, order_date - LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS gap` | Chooses the columns/expressions to return. |
| `FROM orders WHERE status <> 'Cancelled'` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT ROUND(AVG(gap), 1) AS avg_days_between_orders, COUNT(gap) AS gaps` | Chooses the columns/expressions to return. |
| `FROM g;` | Names the source table(s) or subquery. |

**Why it works:** PARTITION BY restarts LAG for every customer; the first order of each customer has NULL gap, which AVG ignores.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q184. Cumulative revenue by month for 2025.

**Business problem:** Running total.

**Expected output:**
```text
   month    | revenue | running_total 
------------+---------+---------------
 2025-01-01 | 1414708 |       1414708
 2025-02-01 | 1496365 |       2911072
 2025-03-01 | 1698306 |       4609378
 2025-04-01 | 1508046 |       6117424
 2025-05-01 | 1489537 |       7606960
 2025-06-01 | 1630587 |       9237547
 2025-07-01 | 1546277 |      10783824
 2025-08-01 | 1667659 |      12451483
 2025-09-01 | 1855033 |      14306516
 2025-10-01 | 2051606 |      16358122
 2025-11-01 | 2286992 |      18645114
 2025-12-01 | 2110352 |      20755466
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT month, ROUND(revenue) AS revenue,
       ROUND(SUM(revenue) OVER (ORDER BY month)) AS running_total
FROM m
WHERE month >= '2025-01-01'
ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(revenue) OVER (ORDER BY month)) AS running_total` | Window function: computes a value across related rows without collapsing them. |
| `FROM m` | Names the source table(s) or subquery. |
| `WHERE month >= '2025-01-01'` | Filters individual rows before any grouping. |
| `ORDER BY month;` | Sorts the result. |

**Why it works:** SUM() OVER (ORDER BY ...) accumulates from the first row to the current row.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q185. Cumulative revenue that restarts each year (year-to-date) - show 2025 months.

**Business problem:** Running total per year.

**Expected output:**
```text
   month    | revenue |   ytd    
------------+---------+----------
 2025-01-01 | 1414708 |  1414708
 2025-02-01 | 1496365 |  2911072
 2025-03-01 | 1698306 |  4609378
 2025-04-01 | 1508046 |  6117424
 2025-05-01 | 1489537 |  7606960
 2025-06-01 | 1630587 |  9237547
 2025-07-01 | 1546277 | 10783824
 2025-08-01 | 1667659 | 12451483
 2025-09-01 | 1855033 | 14306516
 2025-10-01 | 2051606 | 16358122
 2025-11-01 | 2286992 | 18645114
 2025-12-01 | 2110352 | 20755466
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT month, ROUND(revenue) AS revenue,
       ROUND(SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) AS ytd
FROM m
WHERE month >= '2025-01-01'
ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) AS ytd` | Window function: computes a value across related rows without collapsing them. |
| `FROM m` | Names the source table(s) or subquery. |
| `WHERE month >= '2025-01-01'` | Filters individual rows before any grouping. |
| `ORDER BY month;` | Sorts the result. |

**Why it works:** PARTITION BY year resets the running total, giving YTD.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q186. 3-month moving average of revenue for 2025.

**Business problem:** Moving average.

**Expected output:**
```text
   month    | revenue |  ma_3m  
------------+---------+---------
 2025-01-01 | 1414708 | 1780997
 2025-02-01 | 1496365 | 1632768
 2025-03-01 | 1698306 | 1536459
 2025-04-01 | 1508046 | 1567572
 2025-05-01 | 1489537 | 1565296
 2025-06-01 | 1630587 | 1542723
 2025-07-01 | 1546277 | 1555467
 2025-08-01 | 1667659 | 1614841
 2025-09-01 | 1855033 | 1689656
 2025-10-01 | 2051606 | 1858099
 2025-11-01 | 2286992 | 2064543
 2025-12-01 | 2110352 | 2149650
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
, ma AS (
  SELECT month, revenue,
         AVG(revenue) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS ma3
  FROM m
)
SELECT month, ROUND(revenue) AS revenue, ROUND(ma3) AS ma_3m
FROM ma WHERE month >= '2025-01-01' ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `, ma AS (` | Continues the clause above (another expression/column, often with an alias). |
| `SELECT month, revenue,` | Chooses the columns/expressions to return. |
| `AVG(revenue) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS ma3` | Window function: computes a value across related rows without collapsing them. |
| `FROM m` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue, ROUND(ma3) AS ma_3m` | Chooses the columns/expressions to return. |
| `FROM ma WHERE month >= '2025-01-01' ORDER BY month;` | Names the source table(s) or subquery. |

**Why it works:** The frame ROWS BETWEEN 2 PRECEDING AND CURRENT ROW averages the current and two previous months.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q187. Daily order counts with a 7-day rolling sum for the last 5 days of 2025.

**Business problem:** Rolling 7-day orders.

**Expected output:**
```text
 order_date | orders | rolling_7 
------------+--------+-----------
 2025-12-31 |     15 |       123
 2025-12-30 |     13 |       121
 2025-12-29 |     19 |       130
 2025-12-28 |     16 |       126
 2025-12-27 |     20 |       122
(5 rows)
```

**Correct SQL:**
```sql
WITH d AS (
  SELECT order_date, COUNT(*) AS orders FROM orders GROUP BY order_date
), r AS (
  SELECT order_date, orders, SUM(orders) OVER (ORDER BY order_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS rolling_7
  FROM d
)
SELECT * FROM r ORDER BY order_date DESC LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH d AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT order_date, COUNT(*) AS orders FROM orders GROUP BY order_date` | Chooses the columns/expressions to return. |
| `), r AS (` | Continues the statement above. |
| `SELECT order_date, orders, SUM(orders) OVER (ORDER BY order_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS rolling_7` | Chooses the columns/expressions to return. |
| `FROM d` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT * FROM r ORDER BY order_date DESC LIMIT 5;` | Chooses the columns/expressions to return. |

**Why it works:** Rolling windows are typical dashboard metrics.

**Alternative solution:** `Use RANGE with intervals if days can be missing.`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q188. For each channel show the first and last order date and the order count (using window functions, one row per channel).

**Business problem:** First and last value.

**Expected output:**
```text
   channel   | first_date | last_date  
-------------+------------+------------
 Marketplace | 2023-01-01 | 2025-12-31
 Mobile App  | 2023-01-01 | 2025-12-31
 Store       | 2023-01-01 | 2025-12-31
 Website     | 2023-01-01 | 2025-12-31
(4 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT channel,
       FIRST_VALUE(order_date) OVER w AS first_date,
       LAST_VALUE(order_date) OVER w AS last_date
FROM orders
WINDOW w AS (PARTITION BY channel ORDER BY order_date ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
ORDER BY channel;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT channel,` | Chooses the output columns and removes duplicate rows. |
| `FIRST_VALUE(order_date) OVER w AS first_date,` | Continues the clause above (another expression/column, often with an alias). |
| `LAST_VALUE(order_date) OVER w AS last_date` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders` | Names the source table(s) or subquery. |
| `WINDOW w AS (PARTITION BY channel ORDER BY order_date ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)` | Defines a reusable window specification. |
| `ORDER BY channel;` | Sorts the result. |

**Why it works:** LAST_VALUE needs an explicit frame to the end; the default frame stops at the current row (a classic bug).

**Alternative solution:** `MIN/MAX are simpler for this particular task.`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q189. The 3 highest paid employees in each department (Active only), show department, name, salary, rank.

**Business problem:** Top N per group.

**Expected output:**
```text
 department_name  | first_name | last_name  |  salary   | rn 
------------------+------------+------------+-----------+----
 Customer Support | Isha       | Sharma     |  66500.00 |  1
 Customer Support | Ananya     | Sandhu     |  63500.00 |  2
 Customer Support | Rahul      | Pillai     |  61500.00 |  3
 Data & Analytics | Aarav      | Yadav      | 144000.00 |  1
 Data & Analytics | Shreya     | Sandhu     | 112000.00 |  2
 Data & Analytics | Rahul      | Nair       |  99500.00 |  3
 Engineering      | Varun      | Reddy      | 186000.00 |  1
 Engineering      | Meera      | Desai      | 165500.00 |  2
 Engineering      | Zoya       | Patel      | 162500.00 |  3
 Finance          | Farhan     | Shah       | 124500.00 |  1
 Finance          | Imran      | Das        | 105000.00 |  2
 Finance          | Varun      | Ansari     | 101000.00 |  3
 Human Resources  | Vihaan     | Reddy      |  88500.00 |  1
 Human Resources  | Varun      | Das        |  79000.00 |  2
... (11 more lines)
```

**Correct SQL:**
```sql
SELECT department_name, first_name, last_name, salary, rn
FROM (
  SELECT d.department_name, e.first_name, e.last_name, e.salary,
         ROW_NUMBER() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC, e.employee_id) AS rn
  FROM employees e JOIN departments d USING (department_id)
  WHERE e.status = 'Active'
) t
WHERE rn <= 3
ORDER BY department_name, rn;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT department_name, first_name, last_name, salary, rn` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT d.department_name, e.first_name, e.last_name, e.salary,` | Chooses the columns/expressions to return. |
| `ROW_NUMBER() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC, e.employee_id) AS rn` | Window function: computes a value across related rows without collapsing them. |
| `FROM employees e JOIN departments d USING (department_id)` | Names the source table(s) or subquery. |
| `WHERE e.status = 'Active'` | Filters individual rows before any grouping. |
| `) t` | Continues the statement above. |
| `WHERE rn <= 3` | Filters individual rows before any grouping. |
| `ORDER BY department_name, rn;` | Sorts the result. |

**Why it works:** Top-N-per-group with ROW_NUMBER.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q190. Split customers (with orders) into 4 spend quartiles with NTILE and show the average spend in each.

**Business problem:** Percentile buckets.

**Expected output:**
```text
 quartile | customers | avg_spend | total_spend 
----------+-----------+-----------+-------------
        1 |       364 |    101313 |    36877857
        2 |       364 |     28113 |    10233076
        3 |       364 |     10192 |     3709852
        4 |       363 |      2103 |      763513
(4 rows)
```

**Correct SQL:**
```sql
WITH c AS (
  SELECT o.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS spend
  FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.customer_id
), q AS (SELECT *, NTILE(4) OVER (ORDER BY spend DESC) AS quartile FROM c)
SELECT quartile, COUNT(*) AS customers, ROUND(AVG(spend)) AS avg_spend, ROUND(SUM(spend)) AS total_spend
FROM q GROUP BY quartile ORDER BY quartile;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH c AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS spend` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.customer_id` | Names the source table(s) or subquery. |
| `), q AS (SELECT *, NTILE(4) OVER (ORDER BY spend DESC) AS quartile FROM c)` | Window function: computes a value across related rows without collapsing them. |
| `SELECT quartile, COUNT(*) AS customers, ROUND(AVG(spend)) AS avg_spend, ROUND(SUM(spend)) AS total_spend` | Chooses the columns/expressions to return. |
| `FROM q GROUP BY quartile ORDER BY quartile;` | Names the source table(s) or subquery. |

**Why it works:** NTILE(4) creates four equal-sized buckets; quartile 1 = top spenders.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q191. What percentage of revenue comes from the top 20% of customers?

**Business problem:** Pareto analysis.

**Expected output:**
```text
 top20_share_pct 
-----------------
            64.8
(1 row)
```

**Correct SQL:**
```sql
WITH c AS (
  SELECT o.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS spend
  FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.customer_id
), r AS (SELECT *, NTILE(5) OVER (ORDER BY spend DESC) AS fifth FROM c)
SELECT ROUND(100 * SUM(spend) FILTER (WHERE fifth = 1) / SUM(spend), 1) AS top20_share_pct
FROM r;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH c AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS spend` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.customer_id` | Names the source table(s) or subquery. |
| `), r AS (SELECT *, NTILE(5) OVER (ORDER BY spend DESC) AS fifth FROM c)` | Window function: computes a value across related rows without collapsing them. |
| `SELECT ROUND(100 * SUM(spend) FILTER (WHERE fifth = 1) / SUM(spend), 1) AS top20_share_pct` | Chooses the columns/expressions to return. |
| `FROM r;` | Names the source table(s) or subquery. |

**Why it works:** NTILE(5) = fifths; the first fifth is the top 20%.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q192. Cumulative revenue share of products ranked by revenue: how many products make up 80% of revenue?

**Business problem:** Cumulative share.

**Expected output:**
```text
 products_for_80pct 
--------------------
                 53
(1 row)
```

**Correct SQL:**
```sql
WITH p AS (
  SELECT s.product_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY s.product_id
), c AS (
  SELECT product_id, revenue, SUM(revenue) OVER (ORDER BY revenue DESC, product_id) / SUM(revenue) OVER () AS cum_share FROM p
)
SELECT COUNT(*) AS products_for_80pct FROM c WHERE cum_share <= 0.8;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH p AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT s.product_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY s.product_id` | Names the source table(s) or subquery. |
| `), c AS (` | Continues the statement above. |
| `SELECT product_id, revenue, SUM(revenue) OVER (ORDER BY revenue DESC, product_id) / SUM(revenue) OVER () AS cum_share FROM p` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT COUNT(*) AS products_for_80pct FROM c WHERE cum_share <= 0.8;` | Chooses the columns/expressions to return. |

**Why it works:** Running total divided by the grand total gives the cumulative share (ABC analysis).

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q193. Compute Recency (days since last order at 2025-12-31), Frequency and Monetary per customer and score each 1-5 with NTILE; show 5 customers with the best combined score.

**Business problem:** RFM scoring.

**Expected output:**
```text
 customer_id | recency | frequency | monetary | r | f | m | rfm_score 
-------------+---------+-----------+----------+---+---+---+-----------
        1586 |       1 |       119 |   653199 | 5 | 5 | 5 |        15
        1480 |       8 |       113 |   535490 | 5 | 5 | 5 |        15
        1376 |      13 |        98 |   405252 | 5 | 5 | 5 |        15
          70 |       5 |        97 |   379496 | 5 | 5 | 5 |        15
        1869 |       1 |        62 |   369533 | 5 | 5 | 5 |        15
(5 rows)
```

**Correct SQL:**
```sql
WITH base AS (
  SELECT o.customer_id,
         DATE '2025-12-31' - MAX(o.order_date) AS recency,
         COUNT(DISTINCT o.order_id) AS frequency,
         SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS monetary
  FROM orders o JOIN sales s USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY o.customer_id
), scored AS (
  SELECT *, NTILE(5) OVER (ORDER BY recency DESC) AS r,
            NTILE(5) OVER (ORDER BY frequency) AS f,
            NTILE(5) OVER (ORDER BY monetary) AS m
  FROM base
)
SELECT customer_id, recency, frequency, ROUND(monetary) AS monetary, r, f, m, r + f + m AS rfm_score
FROM scored
ORDER BY rfm_score DESC, monetary DESC, customer_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH base AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.customer_id,` | Chooses the columns/expressions to return. |
| `DATE '2025-12-31' - MAX(o.order_date) AS recency,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(DISTINCT o.order_id) AS frequency,` | Continues the clause above (another expression/column, often with an alias). |
| `SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS monetary` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders o JOIN sales s USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.customer_id` | Collapses rows into one row per group. |
| `), scored AS (` | Continues the statement above. |
| `SELECT *, NTILE(5) OVER (ORDER BY recency DESC) AS r,` | Chooses the columns/expressions to return. |
| `NTILE(5) OVER (ORDER BY frequency) AS f,` | Window function: computes a value across related rows without collapsing them. |
| `NTILE(5) OVER (ORDER BY monetary) AS m` | Window function: computes a value across related rows without collapsing them. |
| `FROM base` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT customer_id, recency, frequency, ROUND(monetary) AS monetary, r, f, m, r + f + m AS rfm_score` | Chooses the columns/expressions to return. |
| `FROM scored` | Names the source table(s) or subquery. |
| `ORDER BY rfm_score DESC, monetary DESC, customer_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** RFM is the standard customer segmentation; recent buyers get the highest R score because recency is sorted descending.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q194. Segment customers: Champions (R>=4 and F>=4), Loyal (F>=4), At risk (R<=2 and F>=3), Others; count each.

**Business problem:** RFM segments.

**Expected output:**
```text
  segment  | customers 
-----------+-----------
 Others    |       740
 Champions |       349
 Loyal     |       233
 At risk   |       133
(4 rows)
```

**Correct SQL:**
```sql
WITH base AS (
  SELECT o.customer_id, DATE '2025-12-31' - MAX(o.order_date) AS recency, COUNT(DISTINCT o.order_id) AS frequency
  FROM orders o WHERE o.status <> 'Cancelled' GROUP BY o.customer_id
), s AS (
  SELECT *, NTILE(5) OVER (ORDER BY recency DESC) AS r, NTILE(5) OVER (ORDER BY frequency, customer_id) AS f FROM base
)
SELECT CASE WHEN r >= 4 AND f >= 4 THEN 'Champions' WHEN f >= 4 THEN 'Loyal' WHEN r <= 2 AND f >= 3 THEN 'At risk' ELSE 'Others' END AS segment,
       COUNT(*) AS customers
FROM s GROUP BY 1 ORDER BY customers DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH base AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.customer_id, DATE '2025-12-31' - MAX(o.order_date) AS recency, COUNT(DISTINCT o.order_id) AS frequency` | Chooses the columns/expressions to return. |
| `FROM orders o WHERE o.status <> 'Cancelled' GROUP BY o.customer_id` | Names the source table(s) or subquery. |
| `), s AS (` | Continues the statement above. |
| `SELECT *, NTILE(5) OVER (ORDER BY recency DESC) AS r, NTILE(5) OVER (ORDER BY frequency, customer_id) AS f FROM base` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT CASE WHEN r >= 4 AND f >= 4 THEN 'Champions' WHEN f >= 4 THEN 'Loyal' WHEN r <= 2 AND f >= 3 THEN 'At risk' ELSE 'Others' END AS segment,` | Chooses the columns/expressions to return. |
| `COUNT(*) AS customers` | Continues the clause above (another expression/column, often with an alias). |
| `FROM s GROUP BY 1 ORDER BY customers DESC;` | Names the source table(s) or subquery. |

**Why it works:** Rules on top of scores create actionable segments.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q195. For customers by first-order month in 2024, show cohort size and how many ordered again in the following month (month 1 retention %), first 6 cohorts.

**Business problem:** Cohort retention.

**Expected output:**
```text
   cohort   | cohort_size | active_m1 | m1_retention_pct 
------------+-------------+-----------+------------------
 2024-01-01 |          40 |        11 |             27.5
 2024-02-01 |          37 |         7 |             18.9
 2024-03-01 |          37 |         7 |             18.9
 2024-04-01 |          42 |        10 |             23.8
 2024-05-01 |          37 |         7 |             18.9
 2024-06-01 |          46 |        11 |             23.9
(6 rows)
```

**Correct SQL:**
```sql
WITH f AS (
  SELECT customer_id, DATE_TRUNC('month', MIN(order_date))::date AS cohort
  FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id
), a AS (
  SELECT DISTINCT customer_id, DATE_TRUNC('month', order_date)::date AS act_month
  FROM orders WHERE status <> 'Cancelled'
)
SELECT f.cohort,
       COUNT(DISTINCT f.customer_id) AS cohort_size,
       COUNT(DISTINCT a.customer_id) FILTER (WHERE a.act_month = (f.cohort + INTERVAL '1 month')::date) AS active_m1,
       ROUND(100.0 * COUNT(DISTINCT a.customer_id) FILTER (WHERE a.act_month = (f.cohort + INTERVAL '1 month')::date) / COUNT(DISTINCT f.customer_id), 1) AS m1_retention_pct
FROM f LEFT JOIN a USING (customer_id)
WHERE f.cohort >= '2024-01-01' AND f.cohort < '2024-07-01'
GROUP BY f.cohort ORDER BY f.cohort;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH f AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, DATE_TRUNC('month', MIN(order_date))::date AS cohort` | Chooses the columns/expressions to return. |
| `FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id` | Names the source table(s) or subquery. |
| `), a AS (` | Continues the statement above. |
| `SELECT DISTINCT customer_id, DATE_TRUNC('month', order_date)::date AS act_month` | Chooses the output columns and removes duplicate rows. |
| `FROM orders WHERE status <> 'Cancelled'` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT f.cohort,` | Chooses the columns/expressions to return. |
| `COUNT(DISTINCT f.customer_id) AS cohort_size,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(DISTINCT a.customer_id) FILTER (WHERE a.act_month = (f.cohort + INTERVAL '1 month')::date) AS active_m1,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(100.0 * COUNT(DISTINCT a.customer_id) FILTER (WHERE a.act_month = (f.cohort + INTERVAL '1 month')::date) / COUNT(DISTINCT f.customer_id), 1) AS m1_retention_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM f LEFT JOIN a USING (customer_id)` | Names the source table(s) or subquery. |
| `WHERE f.cohort >= '2024-01-01' AND f.cohort < '2024-07-01'` | Filters individual rows before any grouping. |
| `GROUP BY f.cohort ORDER BY f.cohort;` | Collapses rows into one row per group. |

**Why it works:** Cohort = month of first order; retention = share active in a later month.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q196. Month-offset retention for the 2024-01 cohort: customers active in offsets 0 to 5.

**Business problem:** Cohort matrix.

**Expected output:**
```text
 month_offset | active_customers 
--------------+------------------
            0 |               40
            1 |               11
            2 |                9
            3 |                8
            4 |               15
            5 |                8
(6 rows)
```

**Correct SQL:**
```sql
WITH f AS (
  SELECT customer_id, DATE_TRUNC('month', MIN(order_date))::date AS cohort FROM orders WHERE status <> 'Cancelled' GROUP BY 1
), a AS (
  SELECT DISTINCT customer_id, DATE_TRUNC('month', order_date)::date AS m FROM orders WHERE status <> 'Cancelled'
)
SELECT (EXTRACT(YEAR FROM AGE(a.m, f.cohort)) * 12 + EXTRACT(MONTH FROM AGE(a.m, f.cohort)))::int AS month_offset,
       COUNT(DISTINCT a.customer_id) AS active_customers
FROM f JOIN a USING (customer_id)
WHERE f.cohort = '2024-01-01'
GROUP BY 1 HAVING (EXTRACT(YEAR FROM AGE(a.m, f.cohort)) * 12 + EXTRACT(MONTH FROM AGE(a.m, f.cohort)))::int <= 5
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH f AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, DATE_TRUNC('month', MIN(order_date))::date AS cohort FROM orders WHERE status <> 'Cancelled' GROUP BY 1` | Chooses the columns/expressions to return. |
| `), a AS (` | Continues the statement above. |
| `SELECT DISTINCT customer_id, DATE_TRUNC('month', order_date)::date AS m FROM orders WHERE status <> 'Cancelled'` | Chooses the output columns and removes duplicate rows. |
| `)` | Continues the statement above. |
| `SELECT (EXTRACT(YEAR FROM AGE(a.m, f.cohort)) * 12 + EXTRACT(MONTH FROM AGE(a.m, f.cohort)))::int AS month_offset,` | Chooses the columns/expressions to return. |
| `COUNT(DISTINCT a.customer_id) AS active_customers` | Continues the clause above (another expression/column, often with an alias). |
| `FROM f JOIN a USING (customer_id)` | Names the source table(s) or subquery. |
| `WHERE f.cohort = '2024-01-01'` | Filters individual rows before any grouping. |
| `GROUP BY 1 HAVING (EXTRACT(YEAR FROM AGE(a.m, f.cohort)) * 12 + EXTRACT(MONTH FROM AGE(a.m, f.cohort)))::int <= 5` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Offset = months since cohort start. The same logic over all cohorts builds the retention triangle.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q197. Order funnel: all orders -> shipped or delivered -> delivered (not returned/cancelled), with step conversion %.

**Business problem:** Funnel.

**Expected output:**
```text
 placed | fulfilled | fulfilled_pct | kept  | kept_pct 
--------+-----------+---------------+-------+----------
  12000 |     11401 |          95.0 | 10791 |     94.6
(1 row)
```

**Correct SQL:**
```sql
WITH s AS (
  SELECT COUNT(*) AS placed,
         COUNT(*) FILTER (WHERE status <> 'Cancelled') AS fulfilled,
         COUNT(*) FILTER (WHERE status IN ('Delivered','Shipped')) AS kept
  FROM orders
)
SELECT placed, fulfilled, ROUND(100.0 * fulfilled / placed, 1) AS fulfilled_pct, kept, ROUND(100.0 * kept / fulfilled, 1) AS kept_pct
FROM s;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH s AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT COUNT(*) AS placed,` | Chooses the columns/expressions to return. |
| `COUNT(*) FILTER (WHERE status <> 'Cancelled') AS fulfilled,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE status IN ('Delivered','Shipped')) AS kept` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT placed, fulfilled, ROUND(100.0 * fulfilled / placed, 1) AS fulfilled_pct, kept, ROUND(100.0 * kept / fulfilled, 1) AS kept_pct` | Chooses the columns/expressions to return. |
| `FROM s;` | Names the source table(s) or subquery. |

**Why it works:** A funnel counts how many survive each step.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q198. Find the longest streak of consecutive days with at least one order in 2025.

**Business problem:** Gaps and islands.

**Expected output:**
```text
 streak_start | streak_end | days 
--------------+------------+------
 2025-01-01   | 2025-12-31 |  365
(1 row)
```

**Correct SQL:**
```sql
WITH d AS (
  SELECT DISTINCT order_date FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'
), g AS (
  SELECT order_date, order_date - (ROW_NUMBER() OVER (ORDER BY order_date))::int AS grp FROM d
)
SELECT MIN(order_date) AS streak_start, MAX(order_date) AS streak_end, COUNT(*) AS days
FROM g GROUP BY grp ORDER BY days DESC, streak_start LIMIT 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH d AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DISTINCT order_date FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'` | Chooses the output columns and removes duplicate rows. |
| `), g AS (` | Continues the statement above. |
| `SELECT order_date, order_date - (ROW_NUMBER() OVER (ORDER BY order_date))::int AS grp FROM d` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT MIN(order_date) AS streak_start, MAX(order_date) AS streak_end, COUNT(*) AS days` | Chooses the columns/expressions to return. |
| `FROM g GROUP BY grp ORDER BY days DESC, streak_start LIMIT 1;` | Names the source table(s) or subquery. |

**Why it works:** Subtracting ROW_NUMBER from the date gives the same value for consecutive days (an 'island').

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q199. Show the reporting chain depth: count of employees at each level below employee 1.

**Business problem:** Recursive CTE hierarchy.

**Expected output:**
```text
 depth | employees 
-------+-----------
     0 |         1
     1 |        66
     2 |       233
(3 rows)
```

**Correct SQL:**
```sql
WITH RECURSIVE tree AS (
  SELECT employee_id, manager_id, 0 AS depth FROM employees WHERE employee_id = 1
  UNION ALL
  SELECT e.employee_id, e.manager_id, t.depth + 1
  FROM employees e JOIN tree t ON e.manager_id = t.employee_id
)
SELECT depth, COUNT(*) AS employees FROM tree GROUP BY depth ORDER BY depth;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH RECURSIVE tree AS (` | Starts a recursive CTE: an anchor query plus a part that refers to itself until no new rows appear. |
| `SELECT employee_id, manager_id, 0 AS depth FROM employees WHERE employee_id = 1` | Chooses the columns/expressions to return. |
| `UNION ALL` | Stacks two results, keeping duplicates. |
| `SELECT e.employee_id, e.manager_id, t.depth + 1` | Chooses the columns/expressions to return. |
| `FROM employees e JOIN tree t ON e.manager_id = t.employee_id` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT depth, COUNT(*) AS employees FROM tree GROUP BY depth ORDER BY depth;` | Chooses the columns/expressions to return. |

**Why it works:** A recursive CTE has an anchor (start) and a recursive part that repeats until no rows are added.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q200. Use a recursive CTE to generate dates 2025-12-25 to 2025-12-31 and attach order counts.

**Business problem:** Recursive calendar.

**Expected output:**
```text
     d      | orders 
------------+--------
 2025-12-25 |     21
 2025-12-26 |     19
 2025-12-27 |     20
 2025-12-28 |     16
 2025-12-29 |     19
 2025-12-30 |     13
 2025-12-31 |     15
(7 rows)
```

**Correct SQL:**
```sql
WITH RECURSIVE cal AS (
  SELECT DATE '2025-12-25' AS d
  UNION ALL
  SELECT d + 1 FROM cal WHERE d < DATE '2025-12-31'
)
SELECT cal.d, COUNT(o.order_id) AS orders
FROM cal LEFT JOIN orders o ON o.order_date = cal.d
GROUP BY cal.d ORDER BY cal.d;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH RECURSIVE cal AS (` | Starts a recursive CTE: an anchor query plus a part that refers to itself until no new rows appear. |
| `SELECT DATE '2025-12-25' AS d` | Chooses the columns/expressions to return. |
| `UNION ALL` | Stacks two results, keeping duplicates. |
| `SELECT d + 1 FROM cal WHERE d < DATE '2025-12-31'` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT cal.d, COUNT(o.order_id) AS orders` | Chooses the columns/expressions to return. |
| `FROM cal LEFT JOIN orders o ON o.order_date = cal.d` | Names the source table(s) or subquery. |
| `GROUP BY cal.d ORDER BY cal.d;` | Collapses rows into one row per group. |

**Why it works:** Recursive CTE generating a date spine; generate_series is the simpler built-in.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q201. Median salary by department.

**Business problem:** Median per group.

**Expected output:**
```text
 department_name  | median_salary 
------------------+---------------
 Engineering      |         88750
 Data & Analytics |         76500
 Finance          |         56000
 Operations       |         46500
 Sales            |         41750
 Marketing        |         41500
 Customer Support |         34750
 Human Resources  |         32250
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY e.salary) AS median_salary
FROM employees e JOIN departments d USING (department_id)
GROUP BY d.department_name
ORDER BY median_salary DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name,` | Chooses the columns/expressions to return. |
| `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY e.salary) AS median_salary` | Continues the clause above (another expression/column, often with an alias). |
| `FROM employees e JOIN departments d USING (department_id)` | Names the source table(s) or subquery. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY median_salary DESC;` | Sorts the result. |

**Why it works:** Ordered-set aggregate for medians.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q202. Orders whose total is more than 3 standard deviations above the mean (count).

**Business problem:** Outlier detection.

**Expected output:**
```text
 outlier_orders | largest 
----------------+---------
            299 |   63764
(1 row)
```

**Correct SQL:**
```sql
WITH t AS (
  SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.order_id
), z AS (
  SELECT order_id, total, (total - AVG(total) OVER ()) / STDDEV_SAMP(total) OVER () AS zscore FROM t
)
SELECT COUNT(*) AS outlier_orders, ROUND(MAX(total)) AS largest FROM z WHERE zscore > 3;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH t AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.order_id` | Chooses the columns/expressions to return. |
| `), z AS (` | Continues the statement above. |
| `SELECT order_id, total, (total - AVG(total) OVER ()) / STDDEV_SAMP(total) OVER () AS zscore FROM t` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT COUNT(*) AS outlier_orders, ROUND(MAX(total)) AS largest FROM z WHERE zscore > 3;` | Chooses the columns/expressions to return. |

**Why it works:** Z-score with window aggregates over the entire set.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q203. Each category's share of revenue within its region (top 6 rows by share).

**Business problem:** Share within group.

**Expected output:**
```text
 region  |  category   | share_in_region 
---------+-------------+-----------------
 West    | Electronics |            56.7
 North   | Electronics |            56.3
 South   | Electronics |            55.8
 Central | Electronics |            54.7
 East    | Electronics |            54.4
 Central | Fashion     |            17.9
(6 rows)
```

**Correct SQL:**
```sql
WITH x AS (
  SELECT c.region, p.category, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN customers c USING (customer_id) JOIN products p USING (product_id)
  WHERE o.status <> 'Cancelled' GROUP BY c.region, p.category
)
SELECT region, category, ROUND(100 * revenue / SUM(revenue) OVER (PARTITION BY region), 1) AS share_in_region
FROM x ORDER BY share_in_region DESC, region LIMIT 6;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH x AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT c.region, p.category, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN customers c USING (customer_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled' GROUP BY c.region, p.category` | Filters individual rows before any grouping. |
| `)` | Continues the statement above. |
| `SELECT region, category, ROUND(100 * revenue / SUM(revenue) OVER (PARTITION BY region), 1) AS share_in_region` | Chooses the columns/expressions to return. |
| `FROM x ORDER BY share_in_region DESC, region LIMIT 6;` | Names the source table(s) or subquery. |

**Why it works:** PARTITION BY region makes the denominator the region total.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q204. Employees' salary difference from their department average (top 5 above average).

**Business problem:** Difference from group average.

**Expected output:**
```text
 first_name | last_name | department_id |  salary   | diff_from_avg 
------------+-----------+---------------+-----------+---------------
 Varun      | Reddy     |             3 | 186000.00 |         94271
 Vikram     | Menon     |             3 | 181000.00 |         89271
 Meera      | Desai     |             3 | 165500.00 |         73771
 Zoya       | Patel     |             3 | 162500.00 |         70771
 Isha       | Iyer      |             3 | 157000.00 |         65271
(5 rows)
```

**Correct SQL:**
```sql
SELECT first_name, last_name, department_id, salary,
       ROUND(salary - AVG(salary) OVER (PARTITION BY department_id)) AS diff_from_avg
FROM employees
ORDER BY diff_from_avg DESC, employee_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT first_name, last_name, department_id, salary,` | Chooses the columns/expressions to return. |
| `ROUND(salary - AVG(salary) OVER (PARTITION BY department_id)) AS diff_from_avg` | Window function: computes a value across related rows without collapsing them. |
| `FROM employees` | Names the source table(s) or subquery. |
| `ORDER BY diff_from_avg DESC, employee_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Windows avoid a self join for group comparisons.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q205. First and last sale date per product for 5 products with ids 1-5.

**Business problem:** Product first and last sale.

**Expected output:**
```text
 product_id | first_sale | last_sale  
------------+------------+------------
          1 | 2023-01-01 | 2025-12-31
          2 | 2023-01-15 | 2025-12-25
          3 | 2023-01-31 | 2025-12-31
          4 | 2023-01-18 | 2025-12-31
          5 | 2023-01-06 | 2025-12-28
(5 rows)
```

**Correct SQL:**
```sql
SELECT s.product_id, MIN(o.order_date) AS first_sale, MAX(o.order_date) AS last_sale
FROM sales s JOIN orders o USING (order_id)
WHERE s.product_id <= 5 AND o.status <> 'Cancelled'
GROUP BY s.product_id ORDER BY s.product_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT s.product_id, MIN(o.order_date) AS first_sale, MAX(o.order_date) AS last_sale` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE s.product_id <= 5 AND o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY s.product_id ORDER BY s.product_id;` | Collapses rows into one row per group. |

**Why it works:** Product lifecycle dates.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q206. For each of the first 5 customers by id, show the details of their first order (order_id, date, channel).

**Business problem:** Customer first order details.

**Expected output:**
```text
 customer_id | order_id | order_date |   channel   
-------------+----------+------------+-------------
           2 |    12926 | 2025-12-27 | Mobile App
           3 |     1014 | 2023-01-03 | Mobile App
           5 |     3776 | 2023-11-21 | Marketplace
           7 |     1754 | 2023-04-20 | Mobile App
          10 |     4931 | 2024-03-23 | Website
(5 rows)
```

**Correct SQL:**
```sql
SELECT customer_id, order_id, order_date, channel
FROM (
  SELECT o.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn
  FROM orders o WHERE status <> 'Cancelled'
) t
WHERE rn = 1 AND customer_id <= 10
ORDER BY customer_id LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT customer_id, order_id, order_date, channel` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT o.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn` | Chooses the columns/expressions to return. |
| `FROM orders o WHERE status <> 'Cancelled'` | Names the source table(s) or subquery. |
| `) t` | Continues the statement above. |
| `WHERE rn = 1 AND customer_id <= 10` | Filters individual rows before any grouping. |
| `ORDER BY customer_id LIMIT 5;` | Sorts the result. |

**Why it works:** First row per customer via ROW_NUMBER.

**Alternative solution:** `DISTINCT ON (customer_id)`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q207. Count customers whose second order happened within 30 days of their first.

**Business problem:** Second purchase.

**Expected output:**
```text
 quick_repeaters 
-----------------
             376
(1 row)
```

**Correct SQL:**
```sql
WITH n AS (
  SELECT customer_id, order_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn
  FROM orders WHERE status <> 'Cancelled'
)
SELECT COUNT(*) AS quick_repeaters
FROM n a JOIN n b ON a.customer_id = b.customer_id AND a.rn = 1 AND b.rn = 2
WHERE b.order_date - a.order_date <= 30;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH n AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, order_date,` | Chooses the columns/expressions to return. |
| `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn` | Window function: computes a value across related rows without collapsing them. |
| `FROM orders WHERE status <> 'Cancelled'` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT COUNT(*) AS quick_repeaters` | Chooses the columns/expressions to return. |
| `FROM n a JOIN n b ON a.customer_id = b.customer_id AND a.rn = 1 AND b.rn = 2` | Names the source table(s) or subquery. |
| `WHERE b.order_date - a.order_date <= 30;` | Filters individual rows before any grouping. |

**Why it works:** Compare row 1 and row 2 per customer via a self join of the numbered CTE.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q208. Cumulative number of customers who signed up by month for 2025.

**Business problem:** Cumulative customers.

**Expected output:**
```text
   month    | new_customers | total_customers 
------------+---------------+-----------------
 2025-01-01 |            41 |              41
 2025-02-01 |            43 |              84
 2025-03-01 |            36 |             120
 2025-04-01 |            34 |             154
 2025-05-01 |            30 |             184
 2025-06-01 |            20 |             204
 2025-07-01 |            18 |             222
 2025-08-01 |            23 |             245
 2025-09-01 |            13 |             258
 2025-10-01 |             8 |             266
 2025-11-01 |             2 |             268
(11 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', signup_date)::date AS month, COUNT(*) AS new_customers FROM customers GROUP BY 1
)
SELECT month, new_customers, SUM(new_customers) OVER (ORDER BY month) AS total_customers
FROM m WHERE month >= '2025-01-01' ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', signup_date)::date AS month, COUNT(*) AS new_customers FROM customers GROUP BY 1` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT month, new_customers, SUM(new_customers) OVER (ORDER BY month) AS total_customers` | Chooses the columns/expressions to return. |
| `FROM m WHERE month >= '2025-01-01' ORDER BY month;` | Names the source table(s) or subquery. |

**Why it works:** The running total is computed over all months; the filter shows 2025.

**Performance considerations:** Window functions run after WHERE, so filtering inside the CTE would reset the total. Here the filter is applied after.

## Q209. Months where revenue was more than 15% above the trail_avg 3-month average (before the month).

**Business problem:** Percent change vs average.

**Expected output:**
```text
   month    | revenue | trail_avg_avg | pct_above 
------------+---------+---------------+-----------
 2023-04-01 | 1063219 |        909294 |      16.9
 2023-05-01 | 1139595 |        936341 |      21.7
 2023-08-01 | 1315149 |       1105767 |      18.9
 2023-11-01 | 1788287 |       1219237 |      46.7
 2024-05-01 | 1286430 |       1009546 |      27.4
 2024-06-01 | 1407369 |       1099680 |      28.0
 2024-10-01 | 1849636 |       1474420 |      25.4
 2024-11-01 | 1941050 |       1651013 |      17.6
(8 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
, t AS (
  SELECT month, revenue, AVG(revenue) OVER (ORDER BY month ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS trail_avg
  FROM m
)
SELECT month, ROUND(revenue) AS revenue, ROUND(trail_avg) AS trail_avg_avg, ROUND(100 * (revenue - trail_avg) / trail_avg, 1) AS pct_above
FROM t WHERE revenue > 1.15 * trail_avg ORDER BY month LIMIT 8;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `, t AS (` | Continues the clause above (another expression/column, often with an alias). |
| `SELECT month, revenue, AVG(revenue) OVER (ORDER BY month ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS trail_avg` | Chooses the columns/expressions to return. |
| `FROM m` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue, ROUND(trail_avg) AS trail_avg_avg, ROUND(100 * (revenue - trail_avg) / trail_avg, 1) AS pct_above` | Chooses the columns/expressions to return. |
| `FROM t WHERE revenue > 1.15 * trail_avg ORDER BY month LIMIT 8;` | Names the source table(s) or subquery. |

**Why it works:** The frame excludes the current row, which is the correct baseline for anomaly flags.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q210. The best revenue month in each year.

**Business problem:** Best month per year.

**Expected output:**
```text
 year |   month    | revenue 
------+------------+---------
 2023 | 2023-11-01 | 1788287
 2024 | 2024-12-01 | 1987232
 2025 | 2025-11-01 | 2286992
(3 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT DISTINCT ON (EXTRACT(YEAR FROM month)) EXTRACT(YEAR FROM month)::int AS year, month, ROUND(revenue) AS revenue
FROM m ORDER BY EXTRACT(YEAR FROM month), revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT DISTINCT ON (EXTRACT(YEAR FROM month)) EXTRACT(YEAR FROM month)::int AS year, month, ROUND(revenue) AS revenue` | Chooses the output columns and removes duplicate rows. |
| `FROM m ORDER BY EXTRACT(YEAR FROM month), revenue DESC;` | Names the source table(s) or subquery. |

**Why it works:** Best-per-group with DISTINCT ON.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q211. Top 2 customers by revenue in each region.

**Business problem:** Rank customers within region.

**Expected output:**
```text
 region  | customer_id | revenue 
---------+-------------+---------
 Central |        1376 |  405252
 Central |        1169 |  366230
 East    |         946 |  299963
 East    |         739 |  241683
 North   |        1586 |  653199
 North   |        1869 |  369533
 South   |        1218 |  349257
 South   |          39 |  340655
 West    |        1480 |  535490
 West    |          70 |  379496
(10 rows)
```

**Correct SQL:**
```sql
WITH c AS (
  SELECT cu.region, cu.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN customers cu USING (customer_id)
  WHERE o.status <> 'Cancelled' GROUP BY cu.region, cu.customer_id
)
SELECT region, customer_id, ROUND(revenue) AS revenue
FROM (SELECT *, RANK() OVER (PARTITION BY region ORDER BY revenue DESC) AS rk FROM c) t
WHERE rk <= 2 ORDER BY region, rk, customer_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH c AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT cu.region, cu.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN customers cu USING (customer_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled' GROUP BY cu.region, cu.customer_id` | Filters individual rows before any grouping. |
| `)` | Continues the statement above. |
| `SELECT region, customer_id, ROUND(revenue) AS revenue` | Chooses the columns/expressions to return. |
| `FROM (SELECT *, RANK() OVER (PARTITION BY region ORDER BY revenue DESC) AS rk FROM c) t` | Names the source table(s) or subquery. |
| `WHERE rk <= 2 ORDER BY region, rk, customer_id;` | Filters individual rows before any grouping. |

**Why it works:** RANK allows ties at the cutoff.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q212. Count orders by value deciles (NTILE 10) and the min/max total in each.

**Business problem:** Basket value distribution.

**Expected output:**
```text
 decile | orders | min_total | max_total 
--------+--------+-----------+-----------
      1 |   1141 |        72 |       356
      2 |   1140 |       356 |       615
      3 |   1140 |       616 |       979
      4 |   1140 |       979 |      1493
      5 |   1140 |      1493 |      2098
      6 |   1140 |      2100 |      3113
      7 |   1140 |      3113 |      4383
      8 |   1140 |      4383 |      6245
      9 |   1140 |      6245 |     11164
     10 |   1140 |     11169 |     63764
(10 rows)
```

**Correct SQL:**
```sql
WITH t AS (
  SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.order_id
)
SELECT decile, COUNT(*) AS orders, ROUND(MIN(total)) AS min_total, ROUND(MAX(total)) AS max_total
FROM (SELECT total, NTILE(10) OVER (ORDER BY total) AS decile FROM t) x
GROUP BY decile ORDER BY decile;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH t AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY o.order_id` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT decile, COUNT(*) AS orders, ROUND(MIN(total)) AS min_total, ROUND(MAX(total)) AS max_total` | Chooses the columns/expressions to return. |
| `FROM (SELECT total, NTILE(10) OVER (ORDER BY total) AS decile FROM t) x` | Names the source table(s) or subquery. |
| `GROUP BY decile ORDER BY decile;` | Collapses rows into one row per group. |

**Why it works:** Deciles reveal skew.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q213. Customers by months since last order bucket: 0-3, 4-6, 7-12, 12+ (as of 2025-12-31).

**Business problem:** Customer ageing.

**Expected output:**
```text
 recency_bucket | customers 
----------------+-----------
 0-3m           |       749
 4-6m           |       226
 7-12m          |       223
 12m+           |       257
(4 rows)
```

**Correct SQL:**
```sql
WITH l AS (
  SELECT customer_id, DATE '2025-12-31' - MAX(order_date) AS days FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id
)
SELECT CASE WHEN days <= 90 THEN '0-3m' WHEN days <= 180 THEN '4-6m' WHEN days <= 365 THEN '7-12m' ELSE '12m+' END AS recency_bucket, COUNT(*) AS customers
FROM l GROUP BY 1 ORDER BY MIN(days);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH l AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, DATE '2025-12-31' - MAX(order_date) AS days FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT CASE WHEN days <= 90 THEN '0-3m' WHEN days <= 180 THEN '4-6m' WHEN days <= 365 THEN '7-12m' ELSE '12m+' END AS recency_bucket, COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM l GROUP BY 1 ORDER BY MIN(days);` | Names the source table(s) or subquery. |

**Why it works:** Recency buckets for win-back campaigns.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q214. Contribution of each category to total 2025 vs 2024 revenue growth (percentage points).

**Business problem:** Contribution to growth.

**Expected output:**
```text
      category      | change  | contribution_pp 
--------------------+---------+-----------------
 Electronics        | 2473093 |            14.6
 Home & Kitchen     |  586570 |             3.5
 Fashion            |  483798 |             2.9
 Beauty             |  111830 |             0.7
 Sports             |   80096 |             0.5
 Books & Stationery |   64402 |             0.4
(6 rows)
```

**Correct SQL:**
```sql
WITH r AS (
  SELECT p.category, EXTRACT(YEAR FROM o.order_date)::int AS yr, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
  WHERE o.status <> 'Cancelled' AND o.order_date >= '2024-01-01' GROUP BY 1, 2
), p AS (
  SELECT category, MAX(revenue) FILTER (WHERE yr = 2024) AS r24, MAX(revenue) FILTER (WHERE yr = 2025) AS r25 FROM r GROUP BY category
)
SELECT category, ROUND(r25 - r24) AS change, ROUND(100 * (r25 - r24) / SUM(r24) OVER (), 1) AS contribution_pp
FROM p ORDER BY change DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH r AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT p.category, EXTRACT(YEAR FROM o.order_date)::int AS yr, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled' AND o.order_date >= '2024-01-01' GROUP BY 1, 2` | Filters individual rows before any grouping. |
| `), p AS (` | Continues the statement above. |
| `SELECT category, MAX(revenue) FILTER (WHERE yr = 2024) AS r24, MAX(revenue) FILTER (WHERE yr = 2025) AS r25 FROM r GROUP BY category` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT category, ROUND(r25 - r24) AS change, ROUND(100 * (r25 - r24) / SUM(r24) OVER (), 1) AS contribution_pp` | Chooses the columns/expressions to return. |
| `FROM p ORDER BY change DESC;` | Names the source table(s) or subquery. |

**Why it works:** Contribution = category change / total base-year revenue, so the points add up to total growth %.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q215. Revenue by price band of product (<500, 500-2000, 2000-10000, 10000+).

**Business problem:** Price band analysis.

**Expected output:**
```text
    band    | revenue  | units 
------------+----------+-------
 <500       |  2660967 |  8751
 500-2000   | 10676912 | 10331
 2000-10000 | 19943819 |  5206
 10000+     | 18302601 |   928
(4 rows)
```

**Correct SQL:**
```sql
SELECT CASE WHEN p.unit_price < 500 THEN '<500' WHEN p.unit_price < 2000 THEN '500-2000' WHEN p.unit_price < 10000 THEN '2000-10000' ELSE '10000+' END AS band,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue, SUM(s.quantity) AS units
FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
WHERE o.status <> 'Cancelled'
GROUP BY 1 ORDER BY MIN(p.unit_price);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT CASE WHEN p.unit_price < 500 THEN '<500' WHEN p.unit_price < 2000 THEN '500-2000' WHEN p.unit_price < 10000 THEN '2000-10000' ELSE '10000+' END AS band,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue, SUM(s.quantity) AS units` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1 ORDER BY MIN(p.unit_price);` | Collapses rows into one row per group. |

**Why it works:** Banding a dimension for pricing analysis.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q216. Employees earning more than their manager (count).

**Business problem:** Self-join employee comparison.

**Expected output:**
```text
 earn_more_than_manager 
------------------------
                     22
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS earn_more_than_manager
FROM employees e JOIN employees m ON m.employee_id = e.manager_id
WHERE e.salary > m.salary;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS earn_more_than_manager` | Chooses the columns/expressions to return. |
| `FROM employees e JOIN employees m ON m.employee_id = e.manager_id` | Names the source table(s) or subquery. |
| `WHERE e.salary > m.salary;` | Filters individual rows before any grouping. |

**Why it works:** Classic interview question.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q217. Second highest salary in the company (no ties handling needed) using DENSE_RANK.

**Business problem:** Second highest.

**Expected output:**
```text
  salary   
-----------
 181000.00
(1 row)
```

**Correct SQL:**
```sql
SELECT DISTINCT salary
FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rk FROM employees) t
WHERE rk = 2;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT salary` | Chooses the output columns and removes duplicate rows. |
| `FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rk FROM employees) t` | Names the source table(s) or subquery. |
| `WHERE rk = 2;` | Filters individual rows before any grouping. |

**Why it works:** DENSE_RANK handles ties; the equivalent without windows is a subquery using MAX < MAX.

**Alternative solution:** `SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q218. Third highest distinct salary in the Engineering department.

**Business problem:** Nth highest.

**Expected output:**
```text
  salary   
-----------
 165500.00
(1 row)
```

**Correct SQL:**
```sql
SELECT salary FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rk FROM employees WHERE department_id = 3
) t WHERE rk = 3 LIMIT 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT salary FROM (` | Chooses the columns/expressions to return. |
| `SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rk FROM employees WHERE department_id = 3` | Chooses the columns/expressions to return. |
| `) t WHERE rk = 3 LIMIT 1;` | Continues the statement above. |

**Why it works:** Parameterise the rank for any N.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q219. Using ROW_NUMBER find rows that would be deleted if you kept only the earliest payment per order (count of extras).

**Business problem:** Duplicate removal pattern.

**Expected output:**
```text
 duplicate_payments 
--------------------
                  0
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS duplicate_payments
FROM (SELECT ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY payment_id) AS rn FROM payments) t
WHERE rn > 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS duplicate_payments` | Chooses the columns/expressions to return. |
| `FROM (SELECT ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY payment_id) AS rn FROM payments) t` | Names the source table(s) or subquery. |
| `WHERE rn > 1;` | Filters individual rows before any grouping. |

**Why it works:** Number duplicates and delete rn > 1; here the result should be 0 because each order has one payment.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q220. For 3 customers (ids 1-3) show their 2 most recent orders using LATERAL.

**Business problem:** Lateral join.

**Expected output:**
```text
 customer_id | order_id | order_date 
-------------+----------+------------
           2 |    12926 | 2025-12-27
           3 |    11545 | 2025-10-04
           3 |    11033 | 2025-08-30
(3 rows)
```

**Correct SQL:**
```sql
SELECT c.customer_id, x.order_id, x.order_date
FROM customers c
CROSS JOIN LATERAL (
  SELECT order_id, order_date FROM orders o WHERE o.customer_id = c.customer_id ORDER BY order_date DESC, order_id DESC LIMIT 2
) x
WHERE c.customer_id <= 3
ORDER BY c.customer_id, x.order_date DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT c.customer_id, x.order_id, x.order_date` | Chooses the columns/expressions to return. |
| `FROM customers c` | Names the source table(s) or subquery. |
| `CROSS JOIN LATERAL (` | Pairs every row with every row of the other table. |
| `SELECT order_id, order_date FROM orders o WHERE o.customer_id = c.customer_id ORDER BY order_date DESC, order_id DESC LIMIT 2` | Chooses the columns/expressions to return. |
| `) x` | Continues the statement above. |
| `WHERE c.customer_id <= 3` | Filters individual rows before any grouping. |
| `ORDER BY c.customer_id, x.order_date DESC;` | Sorts the result. |

**Why it works:** LATERAL lets the subquery use columns from the preceding table - the flexible top-N-per-group tool.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q221. Payment amount by method (rows) and status (columns Success/Failed/Refunded).

**Business problem:** Pivot payments.

**Expected output:**
```text
   method    | success  | failed | refunded 
-------------+----------+--------+----------
 COD         |  6229091 |  69434 |   309686
 Credit Card |  9434435 | 194539 |   431873
 Debit Card  |  7835922 | 148733 |   375812
 Net Banking |  4116521 | 100515 |   322155
 UPI         | 19010346 | 248514 |   944139
 Wallet      |  2970033 | 118861 |   191480
(6 rows)
```

**Correct SQL:**
```sql
SELECT method,
       ROUND(SUM(amount) FILTER (WHERE status = 'Success')) AS success,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'Failed'), 0)) AS failed,
       ROUND(SUM(amount) FILTER (WHERE status = 'Refunded')) AS refunded
FROM payments GROUP BY method ORDER BY method;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT method,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(amount) FILTER (WHERE status = 'Success')) AS success,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'Failed'), 0)) AS failed,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(SUM(amount) FILTER (WHERE status = 'Refunded')) AS refunded` | Continues the clause above (another expression/column, often with an alias). |
| `FROM payments GROUP BY method ORDER BY method;` | Names the source table(s) or subquery. |

**Why it works:** Conditional aggregation pivot.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q222. Correlation between product price and total units sold across products.

**Business problem:** Statistical correlation.

**Expected output:**
```text
 correlation 
-------------
      -0.448
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(CORR(p.unit_price, u.units)::numeric, 3) AS correlation
FROM products p JOIN (SELECT product_id, SUM(quantity) AS units FROM sales GROUP BY product_id) u USING (product_id);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(CORR(p.unit_price, u.units)::numeric, 3) AS correlation` | Chooses the columns/expressions to return. |
| `FROM products p JOIN (SELECT product_id, SUM(quantity) AS units FROM sales GROUP BY product_id) u USING (product_id);` | Names the source table(s) or subquery. |

**Why it works:** CORR is a built-in aggregate; the negative value reflects cheaper products selling more.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q223. Linear trend of monthly orders over 2023-2025: slope (orders per month) using REGR_SLOPE.

**Business problem:** Regression slope.

**Expected output:**
```text
 slope_orders_per_month | r_squared 
------------------------+-----------
                   6.68 |     0.665
(1 row)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT ROW_NUMBER() OVER (ORDER BY DATE_TRUNC('month', order_date)) AS t, COUNT(*) AS orders
  FROM orders GROUP BY DATE_TRUNC('month', order_date)
)
SELECT ROUND(REGR_SLOPE(orders, t)::numeric, 2) AS slope_orders_per_month, ROUND(REGR_R2(orders, t)::numeric, 3) AS r_squared FROM m;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT ROW_NUMBER() OVER (ORDER BY DATE_TRUNC('month', order_date)) AS t, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders GROUP BY DATE_TRUNC('month', order_date)` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT ROUND(REGR_SLOPE(orders, t)::numeric, 2) AS slope_orders_per_month, ROUND(REGR_R2(orders, t)::numeric, 3) AS r_squared FROM m;` | Chooses the columns/expressions to return. |

**Why it works:** REGR_SLOPE/REGR_R2 provide simple trend fits inside SQL.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q224. Naive forecast: average of the last 3 months' revenue as the next month's estimate.

**Business problem:** Forecast naive.

**Expected output:**
```text
 forecast_next_month 
---------------------
             2149650
(1 row)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT ROUND(AVG(revenue)) AS forecast_next_month
FROM (SELECT revenue FROM m ORDER BY month DESC LIMIT 3) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT ROUND(AVG(revenue)) AS forecast_next_month` | Chooses the columns/expressions to return. |
| `FROM (SELECT revenue FROM m ORDER BY month DESC LIMIT 3) t;` | Names the source table(s) or subquery. |

**Why it works:** A transparent baseline forecast that any model must beat.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q225. Show the plan for finding all orders of customer 100; confirm it uses idx_orders_customer.

**Business problem:** Index effect (plan).

**Expected output:**
```text
                   QUERY PLAN                   
------------------------------------------------
 Bitmap Heap Scan on orders
   Recheck Cond: (customer_id = 100)
   ->  Bitmap Index Scan on idx_orders_customer
         Index Cond: (customer_id = 100)
(4 rows)
```

**Correct SQL:**
```sql
EXPLAIN (COSTS OFF)
SELECT * FROM orders WHERE customer_id = 100;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `EXPLAIN (COSTS OFF)` | Shows the execution plan instead of running the query. |
| `SELECT * FROM orders WHERE customer_id = 100;` | Chooses the columns/expressions to return. |

**Why it works:** The plan should show a Bitmap/Index scan on idx_orders_customer instead of a full Seq Scan.

**Performance considerations:** Indexes speed lookups and joins but slow writes and use disk; index columns used in WHERE/JOIN.

## Q226. Show the plan (no costs) for revenue by category and identify the join types.

**Business problem:** Plan for a join.

**Expected output:**
```text
                    QUERY PLAN                    
--------------------------------------------------
 HashAggregate
   Group Key: p.category
   ->  Hash Join
         Hash Cond: (s.product_id = p.product_id)
         ->  Seq Scan on sales s
         ->  Hash
               ->  Seq Scan on products p
(7 rows)
```

**Correct SQL:**
```sql
EXPLAIN (COSTS OFF)
SELECT p.category, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))
FROM sales s JOIN products p USING (product_id)
GROUP BY p.category;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `EXPLAIN (COSTS OFF)` | Shows the execution plan instead of running the query. |
| `SELECT p.category, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `GROUP BY p.category;` | Collapses rows into one row per group. |

**Why it works:** Hash Join + HashAggregate are typical; read plans from the innermost line outward.

**Performance considerations:** Use EXPLAIN (ANALYZE, BUFFERS) on a copy of production data to see actual timings.

## Q227. Rewrite WHERE EXTRACT(YEAR FROM order_date)=2025 to a range and check both return the same count.

**Business problem:** Sargable filters.

**Expected output:**
```text
 with_function | with_range 
---------------+------------
          4776 |       4776
(1 row)
```

**Correct SQL:**
```sql
SELECT (SELECT COUNT(*) FROM orders WHERE EXTRACT(YEAR FROM order_date) = 2025) AS with_function,
       (SELECT COUNT(*) FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01') AS with_range;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT (SELECT COUNT(*) FROM orders WHERE EXTRACT(YEAR FROM order_date) = 2025) AS with_function,` | Chooses the columns/expressions to return. |
| `(SELECT COUNT(*) FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01') AS with_range;` | Continues the clause above (another expression/column, often with an alias). |

**Why it works:** Both are correct; the range version can use an index on order_date (sargable).

**Performance considerations:** Avoid wrapping indexed columns in functions in WHERE.

## Q228. Create a materialized view of monthly revenue, query it, then refresh it.

**Business problem:** Materialized view.

**Expected output:**
```text
 months_stored 
---------------
            36
(1 row)
```

**Correct SQL:**
```sql
CREATE MATERIALIZED VIEW mv_monthly_revenue AS
WITH m AS (
  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT month, revenue FROM m;
SELECT COUNT(*) AS months_stored FROM mv_monthly_revenue;
REFRESH MATERIALIZED VIEW mv_monthly_revenue;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE MATERIALIZED VIEW mv_monthly_revenue AS` | Creates a database object. |
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT month, revenue FROM m;` | Chooses the columns/expressions to return. |
| `SELECT COUNT(*) AS months_stored FROM mv_monthly_revenue;` | Chooses the columns/expressions to return. |
| `REFRESH MATERIALIZED VIEW mv_monthly_revenue;` | Recomputes a materialized view. |

**Why it works:** A materialized view stores the result; refresh when data changes.

**Performance considerations:** Great for dashboards that run expensive aggregates repeatedly.

## Q229. In a transaction update a temp copy, create a savepoint, update again, roll back to the savepoint, and show the final value.

**Business problem:** Transaction with savepoint.

**Expected output:**
```text
 unit_price 
------------
     100.00
(1 row)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE pc AS SELECT product_id, unit_price FROM products WHERE product_id = 1;
UPDATE pc SET unit_price = 100;
SAVEPOINT sp1;
UPDATE pc SET unit_price = 999;
ROLLBACK TO SAVEPOINT sp1;
SELECT unit_price FROM pc;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE pc AS SELECT product_id, unit_price FROM products WHERE product_id = 1;` | Creates a database object. |
| `UPDATE pc SET unit_price = 100;` | Changes existing rows. |
| `SAVEPOINT sp1;` | Marks a point to roll back to. |
| `UPDATE pc SET unit_price = 999;` | Changes existing rows. |
| `ROLLBACK TO SAVEPOINT sp1;` | Undoes work. |
| `SELECT unit_price FROM pc;` | Chooses the columns/expressions to return. |

**Why it works:** A savepoint lets you undo part of a transaction.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q230. Demonstrate INSERT ... ON CONFLICT DO UPDATE on a temp table keyed by product_id.

**Business problem:** Upsert.

**Expected output:**
```text
 product_id | price 
------------+-------
          1 |   120
(1 row)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE price_list (product_id INT PRIMARY KEY, price NUMERIC);
INSERT INTO price_list VALUES (1, 100);
INSERT INTO price_list VALUES (1, 120) ON CONFLICT (product_id) DO UPDATE SET price = EXCLUDED.price;
SELECT * FROM price_list;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE price_list (product_id INT PRIMARY KEY, price NUMERIC);` | Creates a database object. |
| `INSERT INTO price_list VALUES (1, 100);` | Adds rows. |
| `INSERT INTO price_list VALUES (1, 120) ON CONFLICT (product_id) DO UPDATE SET price = EXCLUDED.price;` | Adds rows. |
| `SELECT * FROM price_list;` | Chooses the columns/expressions to return. |

**Why it works:** Upsert inserts new keys and updates existing ones.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q231. One query that returns counts of: customers without email, orders without ship_date but not cancelled, products with cost > price, employees without manager (excluding the CEO).

**Business problem:** Data quality audit.

**Expected output:**
```text
 no_email | missing_ship_date | bad_pricing | orphan_employees 
----------+-------------------+-------------+------------------
      132 |                 0 |           0 |                0
(1 row)
```

**Correct SQL:**
```sql
SELECT (SELECT COUNT(*) FROM customers WHERE email IS NULL) AS no_email,
       (SELECT COUNT(*) FROM orders WHERE ship_date IS NULL AND status <> 'Cancelled') AS missing_ship_date,
       (SELECT COUNT(*) FROM products WHERE unit_cost > unit_price) AS bad_pricing,
       (SELECT COUNT(*) FROM employees WHERE manager_id IS NULL AND employee_id <> 1) AS orphan_employees;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT (SELECT COUNT(*) FROM customers WHERE email IS NULL) AS no_email,` | Chooses the columns/expressions to return. |
| `(SELECT COUNT(*) FROM orders WHERE ship_date IS NULL AND status <> 'Cancelled') AS missing_ship_date,` | Continues the clause above (another expression/column, often with an alias). |
| `(SELECT COUNT(*) FROM products WHERE unit_cost > unit_price) AS bad_pricing,` | Continues the clause above (another expression/column, often with an alias). |
| `(SELECT COUNT(*) FROM employees WHERE manager_id IS NULL AND employee_id <> 1) AS orphan_employees;` | Continues the clause above (another expression/column, often with an alias). |

**Why it works:** Audit queries belong in every analyst's toolkit.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q232. One row per year with revenue, orders, customers, AOV and YoY revenue growth.

**Business problem:** Executive summary.

**Expected output:**
```text
  yr  | revenue  | orders | customers | aov  | yoy_pct 
------+----------+--------+-----------+------+---------
 2023 | 13873157 |   3080 |       618 | 4504 |        
 2024 | 16955676 |   3787 |       981 | 4477 |    22.2
 2025 | 20755466 |   4534 |      1195 | 4578 |    22.4
(3 rows)
```

**Correct SQL:**
```sql
WITH y AS (
  SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue, COUNT(DISTINCT o.order_id) AS orders, COUNT(DISTINCT o.customer_id) AS customers
  FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY 1
)
SELECT yr, ROUND(revenue) AS revenue, orders, customers, ROUND(revenue / orders) AS aov,
       ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY yr)) / LAG(revenue) OVER (ORDER BY yr), 1) AS yoy_pct
FROM y ORDER BY yr;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH y AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue, COUNT(DISTINCT o.order_id) AS orders, COUNT(DISTINCT o.customer_id) AS customers` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY 1` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT yr, ROUND(revenue) AS revenue, orders, customers, ROUND(revenue / orders) AS aov,` | Chooses the columns/expressions to return. |
| `ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY yr)) / LAG(revenue) OVER (ORDER BY yr), 1) AS yoy_pct` | Window function: computes a value across related rows without collapsing them. |
| `FROM y ORDER BY yr;` | Names the source table(s) or subquery. |

**Why it works:** This is the kind of query behind an executive KPI card.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q233. Define churned customers as no order in the last 180 days of data (as of 2025-12-31) among customers with 2+ orders; count and share.

**Business problem:** Churn definition.

**Expected output:**
```text
 churned | eligible | churn_pct 
---------+----------+-----------
     287 |     1142 |      25.1
(1 row)
```

**Correct SQL:**
```sql
WITH c AS (
  SELECT customer_id, COUNT(*) AS n, MAX(order_date) AS last_order FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id HAVING COUNT(*) >= 2
)
SELECT COUNT(*) FILTER (WHERE DATE '2025-12-31' - last_order > 180) AS churned, COUNT(*) AS eligible,
       ROUND(100.0 * COUNT(*) FILTER (WHERE DATE '2025-12-31' - last_order > 180) / COUNT(*), 1) AS churn_pct
FROM c;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH c AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, COUNT(*) AS n, MAX(order_date) AS last_order FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id HAVING COUNT(*) >= 2` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT COUNT(*) FILTER (WHERE DATE '2025-12-31' - last_order > 180) AS churned, COUNT(*) AS eligible,` | Chooses the columns/expressions to return. |
| `ROUND(100.0 * COUNT(*) FILTER (WHERE DATE '2025-12-31' - last_order > 180) / COUNT(*), 1) AS churn_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM c;` | Names the source table(s) or subquery. |

**Why it works:** Churn needs an explicit, written definition; this one is activity-based.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q234. Support of the pair (Electronics, Beauty) - share of orders containing both categories.

**Business problem:** Market basket lift.

**Expected output:**
```text
 support_pct 
-------------
        4.88
(1 row)
```

**Correct SQL:**
```sql
WITH o AS (
  SELECT s.order_id, BOOL_OR(p.category = 'Electronics') AS has_e, BOOL_OR(p.category = 'Beauty') AS has_b
  FROM sales s JOIN products p USING (product_id) GROUP BY s.order_id
)
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE has_e AND has_b) / COUNT(*), 2) AS support_pct FROM o;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH o AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT s.order_id, BOOL_OR(p.category = 'Electronics') AS has_e, BOOL_OR(p.category = 'Beauty') AS has_b` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN products p USING (product_id) GROUP BY s.order_id` | Names the source table(s) or subquery. |
| `)` | Continues the statement above. |
| `SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE has_e AND has_b) / COUNT(*), 2) AS support_pct FROM o;` | Chooses the columns/expressions to return. |

**Why it works:** BOOL_OR flags categories present per order; support = pair frequency.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q235. Weekly orders for the last 4 weeks of 2025 with WoW change.

**Business problem:** Week-over-week.

**Expected output:**
```text
    week    | orders | prev | wow_pct 
------------+--------+------+---------
 2025-12-29 |     47 |  126 |   -62.7
 2025-12-22 |    126 |  112 |    12.5
 2025-12-15 |    112 |  102 |     9.8
 2025-12-08 |    102 |  111 |    -8.1
(4 rows)
```

**Correct SQL:**
```sql
WITH w AS (
  SELECT DATE_TRUNC('week', order_date)::date AS week, COUNT(*) AS orders FROM orders WHERE order_date >= '2025-10-01' GROUP BY 1
), x AS (SELECT week, orders, LAG(orders) OVER (ORDER BY week) AS prev FROM w)
SELECT week, orders, prev, ROUND(100.0 * (orders - prev) / prev, 1) AS wow_pct FROM x ORDER BY week DESC LIMIT 4;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH w AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT DATE_TRUNC('week', order_date)::date AS week, COUNT(*) AS orders FROM orders WHERE order_date >= '2025-10-01' GROUP BY 1` | Chooses the columns/expressions to return. |
| `), x AS (SELECT week, orders, LAG(orders) OVER (ORDER BY week) AS prev FROM w)` | Window function: computes a value across related rows without collapsing them. |
| `SELECT week, orders, prev, ROUND(100.0 * (orders - prev) / prev, 1) AS wow_pct FROM x ORDER BY week DESC LIMIT 4;` | Chooses the columns/expressions to return. |

**Why it works:** Weeks start Monday in DATE_TRUNC; the last week may be partial.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q236. Verify that revenue from sales_detail view equals the sum computed directly (difference should be 0).

**Business problem:** Cross-check totals.

**Expected output:**
```text
 difference 
------------
       0.00
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND((SELECT SUM(line_revenue) FROM sales_detail) - (SELECT SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) FROM sales s), 2) AS difference;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND((SELECT SUM(line_revenue) FROM sales_detail) - (SELECT SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) FROM sales s), 2) AS difference;` | Chooses the columns/expressions to return. |

**Why it works:** Always reconcile a view with its base logic.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.
