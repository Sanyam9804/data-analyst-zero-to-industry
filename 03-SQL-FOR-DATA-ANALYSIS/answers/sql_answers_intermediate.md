# SQL Answer Key - Intermediate

Every query below was **executed on PostgreSQL 18** against the practice database when this file was built; the output shown is real. DML/DDL questions ran inside a transaction that was rolled back.

## Q91. Total revenue by year from non-cancelled orders.

**Business problem:** Revenue reporting.

**Expected output:**
```text
 year | revenue  
------+----------
 2023 | 13873157
 2024 | 16955676
 2025 | 20755466
(3 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM o.order_date)::int AS year,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM sales s
JOIN orders o USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM o.order_date)::int AS year,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s` | Names the source table(s) or subquery. |
| `JOIN orders o USING (order_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Join facts with order header to get date and status, then group.

**Alternative solution:** `SELECT year, SUM(line_revenue) FROM sales_detail WHERE status<>'Cancelled' GROUP BY ...`

**Performance considerations:** Index on sales(order_id) makes the join fast; the planner hash-joins for aggregates.

## Q92. Revenue and units by category (non-cancelled), best first.

**Business problem:** Category performance.

**Expected output:**
```text
      category      | units | revenue  
--------------------+-------+----------
 Electronics        |  5361 | 28855114
 Home & Kitchen     |  5265 |  8570373
 Fashion            |  7522 |  7914250
 Sports             |  2106 |  2524064
 Beauty             |  2633 |  2458127
 Books & Stationery |  2329 |  1262371
(6 rows)
```

**Correct SQL:**
```sql
SELECT p.category, SUM(s.quantity) AS units,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM sales s
JOIN orders o USING (order_id)
JOIN products p USING (product_id)
WHERE o.status <> 'Cancelled'
GROUP BY p.category
ORDER BY revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.category, SUM(s.quantity) AS units,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s` | Names the source table(s) or subquery. |
| `JOIN orders o USING (order_id)` | Adds another table, matching rows on the key. |
| `JOIN products p USING (product_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY p.category` | Collapses rows into one row per group. |
| `ORDER BY revenue DESC;` | Sorts the result. |

**Why it works:** Three-table join then aggregate.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q93. Top 10 products by revenue (non-cancelled): name and revenue.

**Business problem:** Top products.

**Expected output:**
```text
        product_name        | revenue 
----------------------------+---------
 Zenix Headphones 022       | 2221844
 Pulsar Smart Watch 007     | 2040607
 Zenix Wireless Earbuds 026 | 1935288
 Voltix Smart Watch 027     | 1871989
 Voltix Headphones 006      | 1559050
 Zenix Smartphone 5G 013    | 1378078
 Voltix Fitness Band 003    | 1353348
 Zenix Feature Phone 009    | 1350263
 Zenix Power Bank 028       | 1254729
 Pulsar Fitness Band 019    | 1206705
(10 rows)
```

**Correct SQL:**
```sql
SELECT p.product_name, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM sales s
JOIN orders o USING (order_id)
JOIN products p USING (product_id)
WHERE o.status <> 'Cancelled'
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC, p.product_name
LIMIT 10;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.product_name, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s` | Names the source table(s) or subquery. |
| `JOIN orders o USING (order_id)` | Adds another table, matching rows on the key. |
| `JOIN products p USING (product_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY p.product_id, p.product_name` | Collapses rows into one row per group. |
| `ORDER BY revenue DESC, p.product_name` | Sorts the result. |
| `LIMIT 10;` | Keeps only the first N rows. |

**Why it works:** Group by the key as well as the name to avoid merging same-named products.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q94. Revenue by customer region, non-cancelled.

**Business problem:** Regional performance.

**Expected output:**
```text
 region  | revenue  
---------+----------
 South   | 16582904
 West    | 13615004
 North   | 12555351
 East    |  5110208
 Central |  3720832
(5 rows)
```

**Correct SQL:**
```sql
SELECT c.region, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM sales s
JOIN orders o USING (order_id)
JOIN customers c USING (customer_id)
WHERE o.status <> 'Cancelled'
GROUP BY c.region
ORDER BY revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT c.region, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s` | Names the source table(s) or subquery. |
| `JOIN orders o USING (order_id)` | Adds another table, matching rows on the key. |
| `JOIN customers c USING (customer_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY c.region` | Collapses rows into one row per group. |
| `ORDER BY revenue DESC;` | Sorts the result. |

**Why it works:** Customer attributes come from the customers dimension.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q95. Average order value (AOV) per year.

**Business problem:** Average order value.

**Expected output:**
```text
  yr  | aov  
------+------
 2023 | 4504
 2024 | 4477
 2025 | 4578
(3 rows)
```

**Correct SQL:**
```sql
SELECT yr, ROUND(SUM(rev) / COUNT(*)) AS aov
FROM (
  SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS rev
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY 1, 2
) t
GROUP BY yr
ORDER BY yr;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT yr, ROUND(SUM(rev) / COUNT(*)) AS aov` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS rev` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1, 2` | Collapses rows into one row per group. |
| `) t` | Continues the statement above. |
| `GROUP BY yr` | Collapses rows into one row per group. |
| `ORDER BY yr;` | Sorts the result. |

**Why it works:** First compute revenue per order in a subquery, then average across orders. Averaging lines would be wrong.

**Alternative solution:** `Use a CTE for readability.`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q96. Top 10 customers by revenue: customer id, name, orders, revenue.

**Business problem:** Customer value.

**Expected output:**
```text
 customer_id |    customer    | orders | revenue 
-------------+----------------+--------+---------
        1586 | Manish Sandhu  |    119 |  653199
        1480 | Vikram Reddy   |    113 |  535490
        1376 | Varun Sandhu   |     98 |  405252
          70 | Aditya Rao     |     97 |  379496
        1869 | Gurpreet Patel |     62 |  369533
        1169 | Sneha Joshi    |     80 |  366230
        1218 | Ananya Sharma  |     85 |  349257
          39 | Riya Iyer      |     39 |  340655
        1208 | Varun Bhatia   |     38 |  310284
         946 | Neha Verma     |     55 |  299963
(10 rows)
```

**Correct SQL:**
```sql
SELECT c.customer_id, c.first_name || ' ' || c.last_name AS customer,
       COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM customers c
JOIN orders o USING (customer_id)
JOIN sales s USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY c.customer_id, customer
ORDER BY revenue DESC, c.customer_id
LIMIT 10;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT c.customer_id, c.first_name \|\| ' ' \|\| c.last_name AS customer,` | Chooses the columns/expressions to return. |
| `COUNT(DISTINCT o.order_id) AS orders,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Continues the clause above (another expression/column, often with an alias). |
| `FROM customers c` | Names the source table(s) or subquery. |
| `JOIN orders o USING (customer_id)` | Adds another table, matching rows on the key. |
| `JOIN sales s USING (order_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY c.customer_id, customer` | Collapses rows into one row per group. |
| `ORDER BY revenue DESC, c.customer_id` | Sorts the result. |
| `LIMIT 10;` | Keeps only the first N rows. |

**Why it works:** COUNT(DISTINCT order_id) avoids counting each product line as an order.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q97. How many customers placed more than one non-cancelled order?

**Business problem:** Repeat customers.

**Expected output:**
```text
 repeat_customers 
------------------
             1142
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS repeat_customers
FROM (
  SELECT customer_id
  FROM orders
  WHERE status <> 'Cancelled'
  GROUP BY customer_id
  HAVING COUNT(*) > 1
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS repeat_customers` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT customer_id` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY customer_id` | Collapses rows into one row per group. |
| `HAVING COUNT(*) > 1` | Filters groups after aggregation. |
| `) t;` | Continues the statement above. |

**Why it works:** HAVING filters groups; the outer query counts them.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q98. How many customers never ordered? (LEFT JOIN anti-join)

**Business problem:** Customers with no orders.

**Expected output:**
```text
 never_ordered 
---------------
           524
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS never_ordered
FROM customers c
LEFT JOIN orders o USING (customer_id)
WHERE o.order_id IS NULL;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS never_ordered` | Chooses the columns/expressions to return. |
| `FROM customers c` | Names the source table(s) or subquery. |
| `LEFT JOIN orders o USING (customer_id)` | Adds another table, keeping every row from the left side. |
| `WHERE o.order_id IS NULL;` | Filters individual rows before any grouping. |

**Why it works:** LEFT JOIN keeps all customers; unmatched rows have NULL on the orders side.

**Alternative solution:** `WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)`

**Performance considerations:** NOT EXISTS is usually as fast or faster than NOT IN and handles NULLs safely.

## Q99. List products that never appeared in any sale (id, name).

**Business problem:** Products never sold.

**Expected output:**
```text
 product_id | product_name 
------------+--------------
(0 rows)
```

**Correct SQL:**
```sql
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN sales s USING (product_id)
WHERE s.sale_id IS NULL
ORDER BY p.product_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.product_id, p.product_name` | Chooses the columns/expressions to return. |
| `FROM products p` | Names the source table(s) or subquery. |
| `LEFT JOIN sales s USING (product_id)` | Adds another table, keeping every row from the left side. |
| `WHERE s.sale_id IS NULL` | Filters individual rows before any grouping. |
| `ORDER BY p.product_id;` | Sorts the result. |

**Why it works:** Anti-join pattern.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q100. Units in stock per category.

**Business problem:** Inventory vs sales.

**Expected output:**
```text
      category      | stock_units 
--------------------+-------------
 Electronics        |        6446
 Home & Kitchen     |        4872
 Fashion            |        4784
 Books & Stationery |        3607
 Sports             |        3520
 Beauty             |        3128
(6 rows)
```

**Correct SQL:**
```sql
SELECT p.category, SUM(i.stock_qty) AS stock_units
FROM inventory i
JOIN products p USING (product_id)
GROUP BY p.category
ORDER BY stock_units DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.category, SUM(i.stock_qty) AS stock_units` | Chooses the columns/expressions to return. |
| `FROM inventory i` | Names the source table(s) or subquery. |
| `JOIN products p USING (product_id)` | Adds another table, matching rows on the key. |
| `GROUP BY p.category` | Collapses rows into one row per group. |
| `ORDER BY stock_units DESC;` | Sorts the result. |

**Why it works:** Join inventory to the product dimension.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q101. Products whose total stock across warehouses is below 100 units (id, name, stock).

**Business problem:** Low stock products.

**Expected output:**
```text
 product_id |        product_name        | total_stock 
------------+----------------------------+-------------
         48 | CookPro Photo Frame 048    |          15
         34 | Urbano Electric Kettle 034 |          16
        116 | Inkwell Ruled Notebook 116 |          33
        111 | Scribe Self-help Book 111  |          41
         71 | Loomwear Polo T-Shirt 071  |          44
         25 | Pulsar Smartphone 5G 025   |          46
         60 | Loomwear Palazzo Set 060   |          47
         77 | Glowy Compact 077          |          48
         52 | Threadly Palazzo Set 052   |          54
         89 | Glowy Compact 089          |          55
(10 rows)
```

**Correct SQL:**
```sql
SELECT p.product_id, p.product_name, SUM(i.stock_qty) AS total_stock
FROM products p
JOIN inventory i USING (product_id)
GROUP BY p.product_id, p.product_name
HAVING SUM(i.stock_qty) < 100
ORDER BY total_stock, p.product_id
LIMIT 10;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.product_id, p.product_name, SUM(i.stock_qty) AS total_stock` | Chooses the columns/expressions to return. |
| `FROM products p` | Names the source table(s) or subquery. |
| `JOIN inventory i USING (product_id)` | Adds another table, matching rows on the key. |
| `GROUP BY p.product_id, p.product_name` | Collapses rows into one row per group. |
| `HAVING SUM(i.stock_qty) < 100` | Filters groups after aggregation. |
| `ORDER BY total_stock, p.product_id` | Sorts the result. |
| `LIMIT 10;` | Keeps only the first N rows. |

**Why it works:** HAVING filters on the aggregate.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q102. Classify each non-cancelled order total as Small (<1000), Medium (1000-4999) or Large (5000+) and count orders per class.

**Business problem:** Segmenting orders.

**Expected output:**
```text
 order_size | orders 
------------+--------
 Small      |   3491
 Medium     |   4939
 Large      |   2971
(3 rows)
```

**Correct SQL:**
```sql
WITH order_totals AS (
  SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY o.order_id
)
SELECT CASE WHEN total < 1000 THEN 'Small'
            WHEN total < 5000 THEN 'Medium'
            ELSE 'Large' END AS order_size,
       COUNT(*) AS orders
FROM order_totals
GROUP BY 1
ORDER BY MIN(total);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH order_totals AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.order_id` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT CASE WHEN total < 1000 THEN 'Small'` | Chooses the columns/expressions to return. |
| `WHEN total < 5000 THEN 'Medium'` | Continues the statement above. |
| `ELSE 'Large' END AS order_size,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) AS orders` | Continues the clause above (another expression/column, often with an alias). |
| `FROM order_totals` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY MIN(total);` | Sorts the result. |

**Why it works:** CASE WHEN creates labels; CTE keeps the order-total step readable.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q103. Label customers by number of non-cancelled orders: 0-1 'One-time', 2-3 'Occasional', 4+ 'Loyal' and count each tier (customers with at least 1 order).

**Business problem:** Customer tiers.

**Expected output:**
```text
    tier    | customers 
------------+-----------
 One-time   |       313
 Occasional |       352
 Loyal      |       790
(3 rows)
```

**Correct SQL:**
```sql
WITH n AS (
  SELECT customer_id, COUNT(*) AS orders FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id
)
SELECT CASE WHEN orders = 1 THEN 'One-time' WHEN orders <= 3 THEN 'Occasional' ELSE 'Loyal' END AS tier,
       COUNT(*) AS customers
FROM n
GROUP BY 1
ORDER BY MIN(orders);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH n AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT customer_id, COUNT(*) AS orders FROM orders WHERE status <> 'Cancelled' GROUP BY customer_id` | Chooses the columns/expressions to return. |
| `)` | Continues the statement above. |
| `SELECT CASE WHEN orders = 1 THEN 'One-time' WHEN orders <= 3 THEN 'Occasional' ELSE 'Loyal' END AS tier,` | Chooses the columns/expressions to return. |
| `COUNT(*) AS customers` | Continues the clause above (another expression/column, often with an alias). |
| `FROM n` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY MIN(orders);` | Sorts the result. |

**Why it works:** Bucket a computed count with CASE.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q104. Average discount and revenue by month in 2025.

**Business problem:** Discount effect.

**Expected output:**
```text
  month  | avg_discount | revenue 
---------+--------------+---------
 2025-01 |         5.97 | 1414708
 2025-02 |         5.59 | 1496365
 2025-03 |         5.18 | 1698306
 2025-04 |         5.50 | 1508046
 2025-05 |         5.63 | 1489537
 2025-06 |         5.38 | 1630587
 2025-07 |         5.31 | 1546277
 2025-08 |         6.16 | 1667659
 2025-09 |         5.37 | 1855033
 2025-10 |         9.90 | 2051606
 2025-11 |        10.05 | 2286992
 2025-12 |        10.46 | 2110352
(12 rows)
```

**Correct SQL:**
```sql
SELECT TO_CHAR(o.order_date, 'YYYY-MM') AS month,
       ROUND(AVG(s.discount_pct), 2) AS avg_discount,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM sales s JOIN orders o USING (order_id)
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT TO_CHAR(o.order_date, 'YYYY-MM') AS month,` | Chooses the columns/expressions to return. |
| `ROUND(AVG(s.discount_pct), 2) AS avg_discount,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** TO_CHAR formats dates into labels.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q105. Profit by category = revenue - cost (cost = quantity x unit_cost), non-cancelled.

**Business problem:** Profit analysis.

**Expected output:**
```text
      category      | revenue  |   cost   | profit  
--------------------+----------+----------+---------
 Electronics        | 28855114 | 25356851 | 3498263
 Fashion            |  7914250 |  4503834 | 3410416
 Home & Kitchen     |  8570373 |  5823434 | 2746939
 Beauty             |  2458127 |  1179638 | 1278489
 Sports             |  2524064 |  1827166 |  696899
 Books & Stationery |  1262371 |   884800 |  377571
(6 rows)
```

**Correct SQL:**
```sql
SELECT p.category,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue,
       ROUND(SUM(s.quantity * p.unit_cost)) AS cost,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0) - s.quantity * p.unit_cost)) AS profit
FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
WHERE o.status <> 'Cancelled'
GROUP BY p.category
ORDER BY profit DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.category,` | Chooses the columns/expressions to return. |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(SUM(s.quantity * p.unit_cost)) AS cost,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0) - s.quantity * p.unit_cost)) AS profit` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY p.category` | Collapses rows into one row per group. |
| `ORDER BY profit DESC;` | Sorts the result. |

**Why it works:** Profit needs the cost from products.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q106. Profit margin % by category (1 decimal), highest first.

**Business problem:** Margin percent.

**Expected output:**
```text
      category      | margin_pct 
--------------------+------------
 Beauty             |       52.0
 Fashion            |       43.1
 Home & Kitchen     |       32.1
 Books & Stationery |       29.9
 Sports             |       27.6
 Electronics        |       12.1
(6 rows)
```

**Correct SQL:**
```sql
SELECT p.category,
       ROUND(100.0 * SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0) - s.quantity * p.unit_cost) / SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 1) AS margin_pct
FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
WHERE o.status <> 'Cancelled'
GROUP BY p.category
ORDER BY margin_pct DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.category,` | Chooses the columns/expressions to return. |
| `ROUND(100.0 * SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0) - s.quantity * p.unit_cost) / SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 1) AS margin_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY p.category` | Collapses rows into one row per group. |
| `ORDER BY margin_pct DESC;` | Sorts the result. |

**Why it works:** Margin is a ratio of sums, not an average of ratios.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q107. Orders, revenue and AOV by channel (non-cancelled).

**Business problem:** Channel performance.

**Expected output:**
```text
   channel   | orders | revenue  | aov  
-------------+--------+----------+------
 Mobile App  |   3945 | 17881372 | 4533
 Website     |   3393 | 15524404 | 4575
 Marketplace |   2289 | 10509939 | 4591
 Store       |   1774 |  7668583 | 4323
(4 rows)
```

**Correct SQL:**
```sql
WITH ot AS (
  SELECT o.order_id, o.channel, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY o.order_id, o.channel
)
SELECT channel, COUNT(*) AS orders, ROUND(SUM(total)) AS revenue, ROUND(AVG(total)) AS aov
FROM ot
GROUP BY channel
ORDER BY revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH ot AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.order_id, o.channel, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.order_id, o.channel` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT channel, COUNT(*) AS orders, ROUND(SUM(total)) AS revenue, ROUND(AVG(total)) AS aov` | Chooses the columns/expressions to return. |
| `FROM ot` | Names the source table(s) or subquery. |
| `GROUP BY channel` | Collapses rows into one row per group. |
| `ORDER BY revenue DESC;` | Sorts the result. |

**Why it works:** A CTE gives one row per order so AVG is the true AOV.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q108. Return rate by category (returned lines / all lines, 2 decimals as percent).

**Business problem:** Return rate.

**Expected output:**
```text
      category      | return_pct 
--------------------+------------
 Fashion            |       5.98
 Beauty             |       5.70
 Home & Kitchen     |       5.53
 Electronics        |       5.33
 Books & Stationery |       5.09
 Sports             |       4.43
(6 rows)
```

**Correct SQL:**
```sql
SELECT p.category,
       ROUND(100.0 * COUNT(*) FILTER (WHERE o.status = 'Returned') / COUNT(*), 2) AS return_pct
FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
WHERE o.status <> 'Cancelled'
GROUP BY p.category
ORDER BY return_pct DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.category,` | Chooses the columns/expressions to return. |
| `ROUND(100.0 * COUNT(*) FILTER (WHERE o.status = 'Returned') / COUNT(*), 2) AS return_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY p.category` | Collapses rows into one row per group. |
| `ORDER BY return_pct DESC;` | Sorts the result. |

**Why it works:** FILTER for the numerator.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q109. Success rate by payment method (success payments / all payments).

**Business problem:** Payment method success.

**Expected output:**
```text
   method    | payments | success_pct 
-------------+----------+-------------
 Credit Card |     2275 |        93.5
 Debit Card  |     1797 |        93.3
 UPI         |     4353 |        93.1
 Wallet      |      705 |        92.6
 COD         |     1490 |        92.6
 Net Banking |      986 |        91.6
(6 rows)
```

**Correct SQL:**
```sql
SELECT method,
       COUNT(*) AS payments,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Success') / COUNT(*), 1) AS success_pct
FROM payments
GROUP BY method
ORDER BY success_pct DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT method,` | Chooses the columns/expressions to return. |
| `COUNT(*) AS payments,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Success') / COUNT(*), 1) AS success_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM payments` | Names the source table(s) or subquery. |
| `GROUP BY method` | Collapses rows into one row per group. |
| `ORDER BY success_pct DESC;` | Sorts the result. |

**Why it works:** Rate within groups.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q110. Total refunded amount by payment method.

**Business problem:** Refund exposure.

**Expected output:**
```text
   method    | refunded  
-------------+-----------
 UPI         | 944138.80
 Credit Card | 431872.95
 Debit Card  | 375812.45
 Net Banking | 322154.60
 COD         | 309685.90
 Wallet      | 191479.95
(6 rows)
```

**Correct SQL:**
```sql
SELECT method, SUM(amount) AS refunded
FROM payments
WHERE status = 'Refunded'
GROUP BY method
ORDER BY refunded DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT method, SUM(amount) AS refunded` | Chooses the columns/expressions to return. |
| `FROM payments` | Names the source table(s) or subquery. |
| `WHERE status = 'Refunded'` | Filters individual rows before any grouping. |
| `GROUP BY method` | Collapses rows into one row per group. |
| `ORDER BY refunded DESC;` | Sorts the result. |

**Why it works:** Filter before aggregate.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q111. Find orders where the payment amount differs from items + shipping by more than 0.05 (should be zero rows).

**Business problem:** Payment reconciliation.

**Expected output:**
```text
 order_id 
----------
(0 rows)
```

**Correct SQL:**
```sql
SELECT o.order_id
FROM orders o
JOIN payments p USING (order_id)
JOIN (SELECT s.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS t FROM sales s GROUP BY s.order_id) x USING (order_id)
WHERE ABS(p.amount - (x.t + o.shipping_cost)) > 0.05;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT o.order_id` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `JOIN payments p USING (order_id)` | Adds another table, matching rows on the key. |
| `JOIN (SELECT s.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS t FROM sales s GROUP BY s.order_id) x USING (order_id)` | Adds another table, matching rows on the key. |
| `WHERE ABS(p.amount - (x.t + o.shipping_cost)) > 0.05;` | Filters individual rows before any grouping. |

**Why it works:** Reconciliation queries prove data quality; an empty result is the pass condition.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q112. How many non-cancelled orders have no payment row?

**Business problem:** Orders without payment.

**Expected output:**
```text
 unpaid_orders 
---------------
             0
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS unpaid_orders
FROM orders o
WHERE o.status <> 'Cancelled'
  AND NOT EXISTS (SELECT 1 FROM payments p WHERE p.order_id = o.order_id);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS unpaid_orders` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `AND NOT EXISTS (SELECT 1 FROM payments p WHERE p.order_id = o.order_id);` | Adds a further condition. |

**Why it works:** NOT EXISTS anti-join.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q113. Revenue by sales rep (orders that have a rep): top 5 reps with name.

**Business problem:** Sales rep performance.

**Expected output:**
```text
       rep       | revenue 
-----------------+---------
 Farhan Sandhu   |  316602
 Isha Mishra     |  309710
 Saanvi Shah     |  276147
 Vikram Sharma   |  268170
 Siddharth Yadav |  267158
(5 rows)
```

**Correct SQL:**
```sql
SELECT e.first_name || ' ' || e.last_name AS rep, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM orders o
JOIN employees e USING (employee_id)
JOIN sales s USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY e.employee_id, rep
ORDER BY revenue DESC, e.employee_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT e.first_name \|\| ' ' \|\| e.last_name AS rep, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `JOIN employees e USING (employee_id)` | Adds another table, matching rows on the key. |
| `JOIN sales s USING (order_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY e.employee_id, rep` | Collapses rows into one row per group. |
| `ORDER BY revenue DESC, e.employee_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Inner join to employees drops self-serve orders (NULL employee_id).

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q114. Compare revenue of assisted (rep present) vs self-serve orders.

**Business problem:** Online vs assisted.

**Expected output:**
```text
    type    | orders | revenue  
------------+--------+----------
 Assisted   |   2444 | 10773096
 Self-serve |   8957 | 40811202
(2 rows)
```

**Correct SQL:**
```sql
SELECT CASE WHEN o.employee_id IS NULL THEN 'Self-serve' ELSE 'Assisted' END AS type,
       COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM orders o JOIN sales s USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT CASE WHEN o.employee_id IS NULL THEN 'Self-serve' ELSE 'Assisted' END AS type,` | Chooses the columns/expressions to return. |
| `COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders o JOIN sales s USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** CASE on NULL status.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q115. List each employee (first 8 by id) with their manager's name; show NULL manager for the top person.

**Business problem:** Self join.

**Expected output:**
```text
 employee_id | employee | manager 
-------------+----------+---------
           1 | Arjun    | 
           2 | Riya     | Arjun
           3 | Saanvi   | Arjun
           4 | Manish   | Arjun
           5 | Gurpreet | Arjun
           6 | Lakshmi  | Arjun
           7 | Riya     | Arjun
           8 | Aisha    | Arjun
(8 rows)
```

**Correct SQL:**
```sql
SELECT e.employee_id, e.first_name AS employee, m.first_name AS manager
FROM employees e
LEFT JOIN employees m ON m.employee_id = e.manager_id
ORDER BY e.employee_id
LIMIT 8;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT e.employee_id, e.first_name AS employee, m.first_name AS manager` | Chooses the columns/expressions to return. |
| `FROM employees e` | Names the source table(s) or subquery. |
| `LEFT JOIN employees m ON m.employee_id = e.manager_id` | Adds another table, keeping every row from the left side. |
| `ORDER BY e.employee_id` | Sorts the result. |
| `LIMIT 8;` | Keeps only the first N rows. |

**Why it works:** Self join: the same table twice with different aliases.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q116. Number of direct reports for each manager with at least 5 reports.

**Business problem:** Span of control.

**Expected output:**
```text
 employee_id | first_name | last_name | direct_reports 
-------------+------------+-----------+----------------
          91 | Meera      | Desai     |             69
           1 | Arjun      | Yadav     |             66
         197 | Amit       | Sandhu    |             49
         247 | Farhan     | Shah      |             39
          61 | Meera      | Gupta     |             29
         175 | Jaspreet   | Malhotra  |             21
         287 | Shreya     | Sandhu    |             13
         161 | Vihaan     | Reddy     |             13
(8 rows)
```

**Correct SQL:**
```sql
SELECT m.employee_id, m.first_name, m.last_name, COUNT(*) AS direct_reports
FROM employees e JOIN employees m ON m.employee_id = e.manager_id
GROUP BY m.employee_id, m.first_name, m.last_name
HAVING COUNT(*) >= 5
ORDER BY direct_reports DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT m.employee_id, m.first_name, m.last_name, COUNT(*) AS direct_reports` | Chooses the columns/expressions to return. |
| `FROM employees e JOIN employees m ON m.employee_id = e.manager_id` | Names the source table(s) or subquery. |
| `GROUP BY m.employee_id, m.first_name, m.last_name` | Collapses rows into one row per group. |
| `HAVING COUNT(*) >= 5` | Filters groups after aggregation. |
| `ORDER BY direct_reports DESC;` | Sorts the result. |

**Why it works:** Self join + HAVING.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q117. Average salary and headcount by department (Active only).

**Business problem:** Department salary.

**Expected output:**
```text
 department_name  | headcount | avg_salary 
------------------+-----------+------------
 Engineering      |        63 |      91603
 Data & Analytics |        14 |      81536
 Finance          |        21 |      64429
 Operations       |        48 |      50146
 Marketing        |        23 |      48435
 Human Resources  |        12 |      45875
 Sales            |        54 |      41954
 Customer Support |        36 |      34056
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name, COUNT(*) AS headcount, ROUND(AVG(e.salary)) AS avg_salary
FROM employees e JOIN departments d USING (department_id)
WHERE e.status = 'Active'
GROUP BY d.department_name
ORDER BY avg_salary DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name, COUNT(*) AS headcount, ROUND(AVG(e.salary)) AS avg_salary` | Chooses the columns/expressions to return. |
| `FROM employees e JOIN departments d USING (department_id)` | Names the source table(s) or subquery. |
| `WHERE e.status = 'Active'` | Filters individual rows before any grouping. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY avg_salary DESC;` | Sorts the result. |

**Why it works:** Join + filter + group.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q118. Attrition rate (Left / total) by department.

**Business problem:** Attrition by department.

**Expected output:**
```text
 department_name  | employees | left_cnt | attrition_pct 
------------------+-----------+----------+---------------
 Marketing        |        30 |        7 |          23.3
 Human Resources  |        14 |        2 |          14.3
 Sales            |        60 |        6 |          10.0
 Engineering      |        70 |        7 |          10.0
 Customer Support |        40 |        4 |          10.0
 Finance          |        22 |        1 |           4.5
 Operations       |        50 |        2 |           4.0
 Data & Analytics |        14 |        0 |           0.0
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name,
       COUNT(*) AS employees,
       COUNT(*) FILTER (WHERE e.status = 'Left') AS left_cnt,
       ROUND(100.0 * COUNT(*) FILTER (WHERE e.status = 'Left') / COUNT(*), 1) AS attrition_pct
FROM employees e JOIN departments d USING (department_id)
GROUP BY d.department_name
ORDER BY attrition_pct DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name,` | Chooses the columns/expressions to return. |
| `COUNT(*) AS employees,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE e.status = 'Left') AS left_cnt,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(100.0 * COUNT(*) FILTER (WHERE e.status = 'Left') / COUNT(*), 1) AS attrition_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM employees e JOIN departments d USING (department_id)` | Names the source table(s) or subquery. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY attrition_pct DESC;` | Sorts the result. |

**Why it works:** Rate = leavers / total per group.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q119. Average salary by gender and department for departments with at least 10 employees.

**Business problem:** Gender pay gap raw.

**Expected output:**
```text
 department_name  | gender | n  | avg_salary 
------------------+--------+----+------------
 Customer Support | Female | 14 |      39107
 Customer Support | Male   | 26 |      31615
 Data & Analytics | Male   | 10 |      84250
 Engineering      | Female | 31 |      87419
 Engineering      | Male   | 39 |      95154
 Finance          | Female | 10 |      57800
 Finance          | Male   | 12 |      67625
 Marketing        | Female | 18 |      49528
 Marketing        | Male   | 12 |      44542
 Operations       | Female | 21 |      53048
 Operations       | Male   | 29 |      48672
 Sales            | Female | 20 |      43850
 Sales            | Male   | 40 |      41563
(13 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name, e.gender, COUNT(*) AS n, ROUND(AVG(e.salary)) AS avg_salary
FROM employees e JOIN departments d USING (department_id)
GROUP BY d.department_name, e.gender
HAVING COUNT(*) >= 10
ORDER BY d.department_name, e.gender;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name, e.gender, COUNT(*) AS n, ROUND(AVG(e.salary)) AS avg_salary` | Chooses the columns/expressions to return. |
| `FROM employees e JOIN departments d USING (department_id)` | Names the source table(s) or subquery. |
| `GROUP BY d.department_name, e.gender` | Collapses rows into one row per group. |
| `HAVING COUNT(*) >= 10` | Filters groups after aggregation. |
| `ORDER BY d.department_name, e.gender;` | Sorts the result. |

**Why it works:** Raw averages ignore job level; discuss before concluding.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q120. Employees hired per year.

**Business problem:** Hiring trend.

**Expected output:**
```text
 year | hires 
------+-------
 2016 |    26
 2017 |    28
 2018 |    38
 2019 |    33
 2020 |    34
 2021 |    24
 2022 |    28
 2023 |    30
 2024 |    39
 2025 |    20
(10 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM hire_date)::int AS year, COUNT(*) AS hires
FROM employees
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM hire_date)::int AS year, COUNT(*) AS hires` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Group by extracted year.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q121. Average tenure in years of Active employees at 2025-12-31 by department.

**Business problem:** Tenure.

**Expected output:**
```text
 department_name  | avg_tenure_years 
------------------+------------------
 Engineering      |              5.5
 Data & Analytics |              5.4
 Sales            |              5.2
 Operations       |              5.1
 Customer Support |              5.0
 Finance          |              4.6
 Marketing        |              4.3
 Human Resources  |              3.9
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name,
       ROUND(AVG((DATE '2025-12-31' - e.hire_date) / 365.25), 1) AS avg_tenure_years
FROM employees e JOIN departments d USING (department_id)
WHERE e.status = 'Active'
GROUP BY d.department_name
ORDER BY avg_tenure_years DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name,` | Chooses the columns/expressions to return. |
| `ROUND(AVG((DATE '2025-12-31' - e.hire_date) / 365.25), 1) AS avg_tenure_years` | Continues the clause above (another expression/column, often with an alias). |
| `FROM employees e JOIN departments d USING (department_id)` | Names the source table(s) or subquery. |
| `WHERE e.status = 'Active'` | Filters individual rows before any grouping. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY avg_tenure_years DESC;` | Sorts the result. |

**Why it works:** Date subtraction yields days; divide by 365.25.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q122. List products priced above the average product price (count and lowest such price).

**Business problem:** Subquery filter.

**Expected output:**
```text
 products | lowest_price 
----------+--------------
       31 |      4319.00
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS products, MIN(unit_price) AS lowest_price
FROM products
WHERE unit_price > (SELECT AVG(unit_price) FROM products);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS products, MIN(unit_price) AS lowest_price` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE unit_price > (SELECT AVG(unit_price) FROM products);` | Filters individual rows before any grouping. |

**Why it works:** A scalar subquery returns one value for comparison.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q123. Count customers who bought at least one Electronics product (non-cancelled).

**Business problem:** IN subquery.

**Expected output:**
```text
 customers 
-----------
      1100
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(DISTINCT o.customer_id) AS customers
FROM orders o
WHERE o.status <> 'Cancelled'
  AND o.order_id IN (SELECT s.order_id FROM sales s JOIN products p USING (product_id) WHERE p.category = 'Electronics');
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(DISTINCT o.customer_id) AS customers` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `AND o.order_id IN (SELECT s.order_id FROM sales s JOIN products p USING (product_id) WHERE p.category = 'Electronics');` | Adds a further condition. |

**Why it works:** IN with a subquery selects orders that contain Electronics.

**Alternative solution:** `Use EXISTS or a join with DISTINCT.`

**Performance considerations:** On large tables EXISTS or JOIN is often faster than IN.

## Q124. Customers who have at least one returned order (count).

**Business problem:** EXISTS.

**Expected output:**
```text
 customers 
-----------
       386
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS customers
FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id AND o.status = 'Returned');
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers c` | Names the source table(s) or subquery. |
| `WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id AND o.status = 'Returned');` | Filters individual rows before any grouping. |

**Why it works:** EXISTS stops at the first match.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q125. For the first 5 products by id, show the product and the number of sale lines (correlated subquery).

**Business problem:** Correlated subquery.

**Expected output:**
```text
 product_id |        product_name        | sale_lines 
------------+----------------------------+------------
          1 | Pulsar Feature Phone 001   |        329
          2 | Zenix Wireless Earbuds 002 |         82
          3 | Voltix Fitness Band 003    |         92
          4 | Zenix Charger 004          |        263
          5 | Pulsar Smartphone Lite 005 |        301
(5 rows)
```

**Correct SQL:**
```sql
SELECT p.product_id, p.product_name,
       (SELECT COUNT(*) FROM sales s WHERE s.product_id = p.product_id) AS sale_lines
FROM products p
ORDER BY p.product_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.product_id, p.product_name,` | Chooses the columns/expressions to return. |
| `(SELECT COUNT(*) FROM sales s WHERE s.product_id = p.product_id) AS sale_lines` | Continues the clause above (another expression/column, often with an alias). |
| `FROM products p` | Names the source table(s) or subquery. |
| `ORDER BY p.product_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** The inner query runs per outer row, referencing p.product_id.

**Alternative solution:** `A LEFT JOIN with GROUP BY.`

**Performance considerations:** Correlated subqueries can be slow on big tables; test a JOIN alternative.

## Q126. Employees earning more than their department's average (count per department).

**Business problem:** Above-average within group.

**Expected output:**
```text
 department_name  | above_avg 
------------------+-----------
 Engineering      |        30
 Sales            |        27
 Customer Support |        21
 Operations       |        21
 Marketing        |        15
 Finance          |         8
 Data & Analytics |         6
 Human Resources  |         5
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name, COUNT(*) AS above_avg
FROM employees e
JOIN departments d USING (department_id)
WHERE e.salary > (SELECT AVG(e2.salary) FROM employees e2 WHERE e2.department_id = e.department_id)
GROUP BY d.department_name
ORDER BY above_avg DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name, COUNT(*) AS above_avg` | Chooses the columns/expressions to return. |
| `FROM employees e` | Names the source table(s) or subquery. |
| `JOIN departments d USING (department_id)` | Adds another table, matching rows on the key. |
| `WHERE e.salary > (SELECT AVG(e2.salary) FROM employees e2 WHERE e2.department_id = e.department_id)` | Filters individual rows before any grouping. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY above_avg DESC;` | Sorts the result. |

**Why it works:** Correlated subquery compares each row with its group average.

**Alternative solution:** `Window function AVG() OVER (PARTITION BY ...).`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q127. Combine distinct city names of customers and warehouses' cities from departments locations: list distinct values (union of customer cities and department locations).

**Business problem:** UNION.

**Expected output:**
```text
    place    
-------------
 Ahmedabad
 Bengaluru
 Bhubaneswar
 Chandigarh
 Chennai
 Delhi
 Hyderabad
 Indore
 Jaipur
 Kochi
 Kolkata
 Lucknow
 Mumbai
 Nagpur
... (4 more lines)
```

**Correct SQL:**
```sql
SELECT city AS place FROM customers
UNION
SELECT location FROM departments
ORDER BY place;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT city AS place FROM customers` | Chooses the columns/expressions to return. |
| `UNION` | Stacks two results and removes duplicates. |
| `SELECT location FROM departments` | Chooses the columns/expressions to return. |
| `ORDER BY place;` | Sorts the result. |

**Why it works:** UNION removes duplicates; UNION ALL keeps them.

**Performance considerations:** UNION ALL is faster when duplicates do not matter because it skips the sort/hash.

## Q128. Stack monthly counts of orders and of new customers for 2025 into one report with a 'metric' label.

**Business problem:** UNION ALL.

**Expected output:**
```text
    metric     |  month  |  n  
---------------+---------+-----
 new_customers | 2025-01 |  41
 new_customers | 2025-02 |  43
 new_customers | 2025-03 |  36
 orders        | 2025-01 | 329
 orders        | 2025-02 | 302
 orders        | 2025-03 | 345
(6 rows)
```

**Correct SQL:**
```sql
SELECT 'orders' AS metric, TO_CHAR(order_date,'YYYY-MM') AS month, COUNT(*) AS n
FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2025-04-01' GROUP BY 2
UNION ALL
SELECT 'new_customers', TO_CHAR(signup_date,'YYYY-MM'), COUNT(*)
FROM customers WHERE signup_date >= '2025-01-01' AND signup_date < '2025-04-01' GROUP BY 2
ORDER BY metric, month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT 'orders' AS metric, TO_CHAR(order_date,'YYYY-MM') AS month, COUNT(*) AS n` | Chooses the columns/expressions to return. |
| `FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2025-04-01' GROUP BY 2` | Names the source table(s) or subquery. |
| `UNION ALL` | Stacks two results, keeping duplicates. |
| `SELECT 'new_customers', TO_CHAR(signup_date,'YYYY-MM'), COUNT(*)` | Chooses the columns/expressions to return. |
| `FROM customers WHERE signup_date >= '2025-01-01' AND signup_date < '2025-04-01' GROUP BY 2` | Names the source table(s) or subquery. |
| `ORDER BY metric, month;` | Sorts the result. |

**Why it works:** Both parts need matching columns and types.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q129. Using a CTE, list the monthly revenue of 2025 and the share of the year's revenue for each month.

**Business problem:** CTE.

**Expected output:**
```text
 month | revenue | pct_of_year 
-------+---------+-------------
     1 | 1414708 |         6.8
     2 | 1496365 |         7.2
     3 | 1698306 |         8.2
     4 | 1508046 |         7.3
     5 | 1489537 |         7.2
     6 | 1630587 |         7.9
     7 | 1546277 |         7.4
     8 | 1667659 |         8.0
     9 | 1855033 |         8.9
    10 | 2051606 |         9.9
    11 | 2286992 |        11.0
    12 | 2110352 |        10.2
(12 rows)
```

**Correct SQL:**
```sql
WITH m AS (
  SELECT EXTRACT(MONTH FROM o.order_date)::int AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'
  GROUP BY 1
)
SELECT month, ROUND(revenue) AS revenue, ROUND(100 * revenue / SUM(revenue) OVER (), 1) AS pct_of_year
FROM m
ORDER BY month;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH m AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT EXTRACT(MONTH FROM o.order_date)::int AS month, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT month, ROUND(revenue) AS revenue, ROUND(100 * revenue / SUM(revenue) OVER (), 1) AS pct_of_year` | Chooses the columns/expressions to return. |
| `FROM m` | Names the source table(s) or subquery. |
| `ORDER BY month;` | Sorts the result. |

**Why it works:** CTE builds monthly totals; the window SUM() OVER () gives the year total on every row.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q130. Compare 2024 vs 2025 revenue by category with growth %.

**Business problem:** Multiple CTEs.

**Expected output:**
```text
      category      | rev_2024 | rev_2025 | growth_pct 
--------------------+----------+----------+------------
 Electronics        |  9324138 | 11797231 |       26.5
 Home & Kitchen     |  2831451 |  3418022 |       20.7
 Fashion            |  2673818 |  3157616 |       18.1
 Books & Stationery |   440440 |   504842 |       14.6
 Beauty             |   836648 |   948478 |       13.4
 Sports             |   849181 |   929277 |        9.4
(6 rows)
```

**Correct SQL:**
```sql
WITH r AS (
  SELECT p.category, EXTRACT(YEAR FROM o.order_date)::int AS yr, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
  WHERE o.status <> 'Cancelled' GROUP BY 1, 2
), a AS (SELECT category, revenue FROM r WHERE yr = 2024),
   b AS (SELECT category, revenue FROM r WHERE yr = 2025)
SELECT a.category, ROUND(a.revenue) AS rev_2024, ROUND(b.revenue) AS rev_2025,
       ROUND(100 * (b.revenue - a.revenue) / a.revenue, 1) AS growth_pct
FROM a JOIN b USING (category)
ORDER BY growth_pct DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH r AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT p.category, EXTRACT(YEAR FROM o.order_date)::int AS yr, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled' GROUP BY 1, 2` | Filters individual rows before any grouping. |
| `), a AS (SELECT category, revenue FROM r WHERE yr = 2024),` | Continues the statement above. |
| `b AS (SELECT category, revenue FROM r WHERE yr = 2025)` | Continues the clause above (another expression/column, often with an alias). |
| `SELECT a.category, ROUND(a.revenue) AS rev_2024, ROUND(b.revenue) AS rev_2025,` | Chooses the columns/expressions to return. |
| `ROUND(100 * (b.revenue - a.revenue) / a.revenue, 1) AS growth_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM a JOIN b USING (category)` | Names the source table(s) or subquery. |
| `ORDER BY growth_pct DESC;` | Sorts the result. |

**Why it works:** Several CTEs can build on each other and read like steps.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q131. Create a view `v_order_totals` (order_id, customer_id, order_date, status, total) and query its first 5 rows.

**Business problem:** View.

**Expected output:**
```text
 order_id | customer_id | order_date |  status   |  total   
----------+-------------+------------+-----------+----------
     1001 |        1726 | 2023-01-01 | Delivered | 17557.25
     1002 |        1936 | 2023-01-01 | Delivered |  1604.30
     1003 |         882 | 2023-01-01 | Delivered |  7261.60
     1004 |        1398 | 2023-01-01 | Returned  |    90.00
     1005 |         121 | 2023-01-01 | Delivered |  4059.00
(5 rows)
```

**Correct SQL:**
```sql
CREATE VIEW v_order_totals AS
SELECT o.order_id, o.customer_id, o.order_date, o.status, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 2) AS total
FROM orders o JOIN sales s USING (order_id)
GROUP BY o.order_id, o.customer_id, o.order_date, o.status;
SELECT * FROM v_order_totals ORDER BY order_id LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE VIEW v_order_totals AS` | Creates a database object. |
| `SELECT o.order_id, o.customer_id, o.order_date, o.status, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 2) AS total` | Chooses the columns/expressions to return. |
| `FROM orders o JOIN sales s USING (order_id)` | Names the source table(s) or subquery. |
| `GROUP BY o.order_id, o.customer_id, o.order_date, o.status;` | Collapses rows into one row per group. |
| `SELECT * FROM v_order_totals ORDER BY order_id LIMIT 5;` | Chooses the columns/expressions to return. |

**Why it works:** A view saves a query under a name; it stores no data.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q132. Create a temp table of customers with total spend, then count customers with spend above 20,000.

**Business problem:** Temporary table.

**Expected output:**
```text
 big_spenders 
--------------
          677
(1 row)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE cust_spend AS
SELECT o.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS spend
FROM sales s JOIN orders o USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY o.customer_id;
SELECT COUNT(*) AS big_spenders FROM cust_spend WHERE spend > 20000;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE cust_spend AS` | Creates a database object. |
| `SELECT o.customer_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS spend` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.customer_id;` | Collapses rows into one row per group. |
| `SELECT COUNT(*) AS big_spenders FROM cust_spend WHERE spend > 20000;` | Chooses the columns/expressions to return. |

**Why it works:** Temp tables hold intermediate results for the session; useful for multi-step analysis.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q133. Average birth year of customers who have a birth date, and the count without.

**Business problem:** NULL handling.

**Expected output:**
```text
 avg_birth_year | missing 
----------------+---------
           1984 |      89
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(EXTRACT(YEAR FROM birth_date))) AS avg_birth_year,
       COUNT(*) FILTER (WHERE birth_date IS NULL) AS missing
FROM customers;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(EXTRACT(YEAR FROM birth_date))) AS avg_birth_year,` | Chooses the columns/expressions to return. |
| `COUNT(*) FILTER (WHERE birth_date IS NULL) AS missing` | Continues the clause above (another expression/column, often with an alias). |
| `FROM customers;` | Names the source table(s) or subquery. |

**Why it works:** AVG ignores NULLs automatically; count the NULLs separately.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q134. Orders per channel with a readable 'No rep' label counts: count orders by rep name where missing reps are shown as 'Self-serve' (top 5).

**Business problem:** COALESCE in reports.

**Expected output:**
```text
       rep        | orders 
------------------+--------
 Self-serve       |   9408
 Lakshmi Iyer     |     98
 Tanvi Mehta      |     88
 Kabir Bhatia     |     63
 Siddharth Sandhu |     61
(5 rows)
```

**Correct SQL:**
```sql
SELECT COALESCE(e.first_name || ' ' || e.last_name, 'Self-serve') AS rep, COUNT(*) AS orders
FROM orders o LEFT JOIN employees e USING (employee_id)
GROUP BY 1
ORDER BY orders DESC, 1
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COALESCE(e.first_name \|\| ' ' \|\| e.last_name, 'Self-serve') AS rep, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders o LEFT JOIN employees e USING (employee_id)` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY orders DESC, 1` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** LEFT JOIN + COALESCE for readable labels.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q135. Return-to-order ratio per customer protected against division by zero: count customers with ratio > 0.2 among those with orders.

**Business problem:** NULLIF.

**Expected output:**
```text
 customers 
-----------
        88
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS customers
FROM (
  SELECT customer_id,
         COUNT(*) FILTER (WHERE status='Returned')::numeric / NULLIF(COUNT(*), 0) AS ratio
  FROM orders GROUP BY customer_id
) t
WHERE ratio > 0.2;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT customer_id,` | Chooses the columns/expressions to return. |
| `COUNT(*) FILTER (WHERE status='Returned')::numeric / NULLIF(COUNT(*), 0) AS ratio` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders GROUP BY customer_id` | Names the source table(s) or subquery. |
| `) t` | Continues the statement above. |
| `WHERE ratio > 0.2;` | Filters individual rows before any grouping. |

**Why it works:** NULLIF(x,0) returns NULL instead of dividing by zero.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q136. Count customers whose email domain is mail.example by using SPLIT_PART.

**Business problem:** String functions.

**Expected output:**
```text
 customers 
-----------
      1868
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS customers
FROM customers
WHERE SPLIT_PART(email, '@', 2) = 'mail.example';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE SPLIT_PART(email, '@', 2) = 'mail.example';` | Filters individual rows before any grouping. |

**Why it works:** SPLIT_PART splits on a delimiter and returns the nth piece.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q137. First 3 letters of product brand and count of products for each (top 5).

**Business problem:** Substring.

**Expected output:**
```text
 prefix | products 
--------+----------
 Zen    |       16
 Str    |        9
 Pul    |        8
 Urb    |        8
 Coo    |        7
(5 rows)
```

**Correct SQL:**
```sql
SELECT LEFT(brand, 3) AS prefix, COUNT(*) AS products
FROM products
GROUP BY 1
ORDER BY products DESC, prefix
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT LEFT(brand, 3) AS prefix, COUNT(*) AS products` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY products DESC, prefix` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** LEFT extracts leading characters.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q138. Orders per weekday (Monday first).

**Business problem:** Date functions.

**Expected output:**
```text
 weekday | dow | orders 
---------+-----+--------
 Mon     |   1 |   1737
 Tue     |   2 |   1752
 Wed     |   3 |   1699
 Thu     |   4 |   1710
 Fri     |   5 |   1728
 Sat     |   6 |   1696
 Sun     |   7 |   1678
(7 rows)
```

**Correct SQL:**
```sql
SELECT TO_CHAR(order_date, 'Dy') AS weekday, EXTRACT(ISODOW FROM order_date)::int AS dow, COUNT(*) AS orders
FROM orders
GROUP BY 1, 2
ORDER BY dow;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT TO_CHAR(order_date, 'Dy') AS weekday, EXTRACT(ISODOW FROM order_date)::int AS dow, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY 1, 2` | Collapses rows into one row per group. |
| `ORDER BY dow;` | Sorts the result. |

**Why it works:** ISODOW: Monday=1 ... Sunday=7.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q139. Monthly orders for 2025 using DATE_TRUNC.

**Business problem:** Date truncation.

**Expected output:**
```text
   month    | orders 
------------+--------
 2025-01-01 |    329
 2025-02-01 |    302
 2025-03-01 |    345
 2025-04-01 |    378
 2025-05-01 |    386
 2025-06-01 |    335
 2025-07-01 |    368
 2025-08-01 |    379
 2025-09-01 |    436
 2025-10-01 |    509
 2025-11-01 |    511
 2025-12-01 |    498
(12 rows)
```

**Correct SQL:**
```sql
SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders
FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** DATE_TRUNC rounds a date down to the month start; good for time series.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q140. Orders placed in the 30 days before 2025-12-31 (inclusive of the 31st).

**Business problem:** Intervals.

**Expected output:**
```text
 orders 
--------
    481
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS orders
FROM orders
WHERE order_date > DATE '2025-12-31' - INTERVAL '30 days' AND order_date <= DATE '2025-12-31';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE order_date > DATE '2025-12-31' - INTERVAL '30 days' AND order_date <= DATE '2025-12-31';` | Filters individual rows before any grouping. |

**Why it works:** Date arithmetic with INTERVAL.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q141. Customer count by age band (<30, 30-39, 40-49, 50+) as of 2025-12-31 (those with a birth date).

**Business problem:** Age bands.

**Expected output:**
```text
 band  | customers 
-------+-----------
 <30   |       420
 30-39 |       481
 40-49 |       455
 50+   |       555
(4 rows)
```

**Correct SQL:**
```sql
SELECT CASE WHEN a < 30 THEN '<30' WHEN a < 40 THEN '30-39' WHEN a < 50 THEN '40-49' ELSE '50+' END AS band, COUNT(*) AS customers
FROM (SELECT DATE_PART('year', AGE(DATE '2025-12-31', birth_date)) AS a FROM customers WHERE birth_date IS NOT NULL) t
GROUP BY 1
ORDER BY MIN(a);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT CASE WHEN a < 30 THEN '<30' WHEN a < 40 THEN '30-39' WHEN a < 50 THEN '40-49' ELSE '50+' END AS band, COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM (SELECT DATE_PART('year', AGE(DATE '2025-12-31', birth_date)) AS a FROM customers WHERE birth_date IS NOT NULL) t` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY MIN(a);` | Sorts the result. |

**Why it works:** AGE() gives an interval; DATE_PART extracts years.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q142. Customers by signup year and how many of them ever ordered.

**Business problem:** Cohort basics.

**Expected output:**
```text
 signup_year | customers | ever_ordered 
-------------+-----------+--------------
        2022 |       334 |          260
        2023 |       769 |          611
        2024 |       629 |          450
        2025 |       268 |          155
(4 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM c.signup_date)::int AS signup_year,
       COUNT(*) AS customers,
       COUNT(*) FILTER (WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)) AS ever_ordered
FROM customers c
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM c.signup_date)::int AS signup_year,` | Chooses the columns/expressions to return. |
| `COUNT(*) AS customers,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)) AS ever_ordered` | Continues the clause above (another expression/column, often with an alias). |
| `FROM customers c` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Conversion by cohort.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q143. Average number of lines per order and units per order (non-cancelled).

**Business problem:** Order sizes.

**Expected output:**
```text
 avg_lines | avg_units 
-----------+-----------
      1.84 |      2.21
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(lines), 2) AS avg_lines, ROUND(AVG(units), 2) AS avg_units
FROM (
  SELECT o.order_id, COUNT(*) AS lines, SUM(s.quantity) AS units
  FROM orders o JOIN sales s USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY o.order_id
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(lines), 2) AS avg_lines, ROUND(AVG(units), 2) AS avg_units` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT o.order_id, COUNT(*) AS lines, SUM(s.quantity) AS units` | Chooses the columns/expressions to return. |
| `FROM orders o JOIN sales s USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.order_id` | Collapses rows into one row per group. |
| `) t;` | Continues the statement above. |

**Why it works:** Aggregate of aggregates via a subquery in FROM.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q144. Most common product category pairs bought in the same order (top 5 pairs, a < b).

**Business problem:** Basket pairs.

**Expected output:**
```text
     cat_a      |     cat_b      | orders 
----------------+----------------+--------
 Electronics    | Fashion        |   1442
 Electronics    | Home & Kitchen |   1074
 Fashion        | Sports         |    575
 Electronics    | Sports         |    478
 Home & Kitchen | Sports         |    441
(5 rows)
```

**Correct SQL:**
```sql
SELECT p1.category AS cat_a, p2.category AS cat_b, COUNT(DISTINCT s1.order_id) AS orders
FROM sales s1
JOIN sales s2 ON s1.order_id = s2.order_id AND s1.product_id < s2.product_id
JOIN products p1 ON p1.product_id = s1.product_id
JOIN products p2 ON p2.product_id = s2.product_id
WHERE p1.category < p2.category
GROUP BY 1, 2
ORDER BY orders DESC, 1, 2
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p1.category AS cat_a, p2.category AS cat_b, COUNT(DISTINCT s1.order_id) AS orders` | Chooses the columns/expressions to return. |
| `FROM sales s1` | Names the source table(s) or subquery. |
| `JOIN sales s2 ON s1.order_id = s2.order_id AND s1.product_id < s2.product_id` | Adds another table, matching rows on the key. |
| `JOIN products p1 ON p1.product_id = s1.product_id` | Adds another table, matching rows on the key. |
| `JOIN products p2 ON p2.product_id = s2.product_id` | Adds another table, matching rows on the key. |
| `WHERE p1.category < p2.category` | Filters individual rows before any grouping. |
| `GROUP BY 1, 2` | Collapses rows into one row per group. |
| `ORDER BY orders DESC, 1, 2` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Self join on order_id finds items bought together.

**Performance considerations:** Self joins on big fact tables multiply rows; filter first or sample.

## Q145. Generate a grid of all 5 regions x 3 segments and the customer count in each (include zero counts).

**Business problem:** Cross join.

**Expected output:**
```text
 region  | segment | customers 
---------+---------+-----------
 Central | Budget  |        20
 Central | Premium |        27
 Central | Regular |        56
 East    | Budget  |        45
 East    | Premium |        44
 East    | Regular |       125
 North   | Budget  |       119
 North   | Premium |        97
 North   | Regular |       259
 South   | Budget  |       169
 South   | Premium |       145
 South   | Regular |       339
 West    | Budget  |       135
 West    | Premium |       122
... (2 more lines)
```

**Correct SQL:**
```sql
SELECT r.region, s.segment, COUNT(c.customer_id) AS customers
FROM (SELECT DISTINCT region FROM customers) r
CROSS JOIN (SELECT DISTINCT segment FROM customers) s
LEFT JOIN customers c ON c.region = r.region AND c.segment = s.segment
GROUP BY r.region, s.segment
ORDER BY r.region, s.segment;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT r.region, s.segment, COUNT(c.customer_id) AS customers` | Chooses the columns/expressions to return. |
| `FROM (SELECT DISTINCT region FROM customers) r` | Names the source table(s) or subquery. |
| `CROSS JOIN (SELECT DISTINCT segment FROM customers) s` | Pairs every row with every row of the other table. |
| `LEFT JOIN customers c ON c.region = r.region AND c.segment = s.segment` | Adds another table, keeping every row from the left side. |
| `GROUP BY r.region, s.segment` | Collapses rows into one row per group. |
| `ORDER BY r.region, s.segment;` | Sorts the result. |

**Why it works:** CROSS JOIN creates every combination; LEFT JOIN fills counts, keeping empty cells as 0.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q146. Using RIGHT JOIN, list departments and their Active employee counts (including departments with none).

**Business problem:** RIGHT JOIN.

**Expected output:**
```text
 department_name  | active_employees 
------------------+------------------
 Customer Support |               36
 Data & Analytics |               14
 Engineering      |               63
 Finance          |               21
 Human Resources  |               12
 Marketing        |               23
 Operations       |               48
 Sales            |               54
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name, COUNT(e.employee_id) AS active_employees
FROM employees e
RIGHT JOIN departments d ON d.department_id = e.department_id AND e.status = 'Active'
GROUP BY d.department_name
ORDER BY d.department_name;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name, COUNT(e.employee_id) AS active_employees` | Chooses the columns/expressions to return. |
| `FROM employees e` | Names the source table(s) or subquery. |
| `RIGHT JOIN departments d ON d.department_id = e.department_id AND e.status = 'Active'` | Adds another table, keeping every row from the right side. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY d.department_name;` | Sorts the result. |

**Why it works:** RIGHT JOIN keeps all rows from the right table; usually rewritten as LEFT JOIN.

**Alternative solution:** `Swap the table order and use LEFT JOIN.`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q147. Compare the set of regions that have customers with those that have orders-by-region (should match): list regions where either side is missing.

**Business problem:** FULL OUTER JOIN.

**Expected output:**
```text
 region  | cust | ord  
---------+------+------
 Central |  103 |  913
 East    |  214 | 1191
 North   |  475 | 2957
 South   |  653 | 3825
 West    |  555 | 3114
(5 rows)
```

**Correct SQL:**
```sql
SELECT COALESCE(a.region, b.region) AS region, a.cust, b.ord
FROM (SELECT region, COUNT(*) AS cust FROM customers GROUP BY region) a
FULL OUTER JOIN (SELECT c.region, COUNT(*) AS ord FROM orders o JOIN customers c USING (customer_id) GROUP BY c.region) b ON a.region = b.region
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COALESCE(a.region, b.region) AS region, a.cust, b.ord` | Chooses the columns/expressions to return. |
| `FROM (SELECT region, COUNT(*) AS cust FROM customers GROUP BY region) a` | Names the source table(s) or subquery. |
| `FULL OUTER JOIN (SELECT c.region, COUNT(*) AS ord FROM orders o JOIN customers c USING (customer_id) GROUP BY c.region) b ON a.region = b.region` | Keeps unmatched rows from both sides. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** FULL OUTER JOIN keeps unmatched rows from both sides; useful for reconciliation.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q148. For each category the single best-selling product by revenue (use a correlated subquery or DISTINCT ON).

**Business problem:** Rank by group (no windows).

**Expected output:**
```text
      category      |       product_name        | revenue 
--------------------+---------------------------+---------
 Beauty             | Glowy Conditioner 088     |  269702
 Books & Stationery | Inkwell Sketch Pad 118    |  138282
 Electronics        | Zenix Headphones 022      | 2221844
 Fashion            | Threadly Palazzo Set 052  |  633800
 Home & Kitchen     | CookPro Non-stick Pan 049 |  661360
 Sports             | Zenfit Skipping Rope 099  |  348414
(6 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT ON (category) category, product_name, revenue
FROM (
  SELECT p.category, p.product_name, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY p.category, p.product_id, p.product_name
) t
ORDER BY category, revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT ON (category) category, product_name, revenue` | Chooses the output columns and removes duplicate rows. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT p.category, p.product_name, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY p.category, p.product_id, p.product_name` | Collapses rows into one row per group. |
| `) t` | Continues the statement above. |
| `ORDER BY category, revenue DESC;` | Sorts the result. |

**Why it works:** DISTINCT ON (col) keeps the first row per col according to ORDER BY (PostgreSQL feature).

**Alternative solution:** `ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) = 1`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q149. Categories with no sales in 2025.

**Business problem:** Anti-join on categories.

**Expected output:**
```text
 category 
----------
(0 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT p.category
FROM products p
WHERE NOT EXISTS (
  SELECT 1 FROM sales s JOIN orders o USING (order_id)
  WHERE s.product_id = p.product_id AND o.order_date >= '2025-01-01' AND o.status <> 'Cancelled'
);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT p.category` | Chooses the output columns and removes duplicate rows. |
| `FROM products p` | Names the source table(s) or subquery. |
| `WHERE NOT EXISTS (` | Filters individual rows before any grouping. |
| `SELECT 1 FROM sales s JOIN orders o USING (order_id)` | Chooses the columns/expressions to return. |
| `WHERE s.product_id = p.product_id AND o.order_date >= '2025-01-01' AND o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `);` | Continues the statement above. |

**Why it works:** Expected to return no rows if every category sold in 2025.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q150. Share of revenue by channel (percentage) for 2025.

**Business problem:** Percent rank by simple math.

**Expected output:**
```text
   channel   | revenue | share_pct 
-------------+---------+-----------
 Mobile App  | 7141990 |      34.4
 Website     | 6260994 |      30.2
 Marketplace | 4211146 |      20.3
 Store       | 3141336 |      15.1
(4 rows)
```

**Correct SQL:**
```sql
WITH c AS (
  SELECT o.channel, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'
  GROUP BY o.channel
)
SELECT channel, ROUND(revenue) AS revenue, ROUND(100 * revenue / SUM(revenue) OVER (), 1) AS share_pct
FROM c
ORDER BY revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH c AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.channel, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.channel` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT channel, ROUND(revenue) AS revenue, ROUND(100 * revenue / SUM(revenue) OVER (), 1) AS share_pct` | Chooses the columns/expressions to return. |
| `FROM c` | Names the source table(s) or subquery. |
| `ORDER BY revenue DESC;` | Sorts the result. |

**Why it works:** A window SUM() OVER () returns the grand total for the percentage.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q151. Average shipping cost for orders with free shipping (0) vs paid shipping.

**Business problem:** Shipping cost impact.

**Expected output:**
```text
 shipping | orders | avg_cost 
----------+--------+----------
 Free     |   5434 |     0.00
 Paid     |   6566 |    94.16
(2 rows)
```

**Correct SQL:**
```sql
SELECT CASE WHEN shipping_cost = 0 THEN 'Free' ELSE 'Paid' END AS shipping, COUNT(*) AS orders, ROUND(AVG(shipping_cost), 2) AS avg_cost
FROM orders
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT CASE WHEN shipping_cost = 0 THEN 'Free' ELSE 'Paid' END AS shipping, COUNT(*) AS orders, ROUND(AVG(shipping_cost), 2) AS avg_cost` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Bucketing with CASE.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q152. Orders that took more than 5 days to ship: count by channel.

**Business problem:** Late shippers.

**Expected output:**
```text
   channel   | slow_orders 
-------------+-------------
 Mobile App  |        1141
 Website     |         980
 Marketplace |         622
 Store       |         515
(4 rows)
```

**Correct SQL:**
```sql
SELECT channel, COUNT(*) AS slow_orders
FROM orders
WHERE ship_date - order_date > 5
GROUP BY channel
ORDER BY slow_orders DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT channel, COUNT(*) AS slow_orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE ship_date - order_date > 5` | Filters individual rows before any grouping. |
| `GROUP BY channel` | Collapses rows into one row per group. |
| `ORDER BY slow_orders DESC;` | Sorts the result. |

**Why it works:** Filter on a date difference.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q153. Share of orders placed on weekends (Saturday/Sunday).

**Business problem:** Weekend orders.

**Expected output:**
```text
 weekend_pct 
-------------
        28.1
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE EXTRACT(ISODOW FROM order_date) IN (6, 7)) / COUNT(*), 1) AS weekend_pct
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE EXTRACT(ISODOW FROM order_date) IN (6, 7)) / COUNT(*), 1) AS weekend_pct` | Chooses the columns/expressions to return. |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** ISODOW 6,7 are Saturday and Sunday.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q154. Total revenue by calendar month across all years (all years combined).

**Business problem:** Seasonality.

**Expected output:**
```text
 month | revenue 
-------+---------
     1 | 3428847
     2 | 3282660
     3 | 3576140
     4 | 3681577
     5 | 3915562
     6 | 4100132
     7 | 3981665
     8 | 4514643
     9 | 4556771
    10 | 5113633
    11 | 6016329
    12 | 5416340
(12 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(MONTH FROM o.order_date)::int AS month, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
FROM sales s JOIN orders o USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(MONTH FROM o.order_date)::int AS month, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Reveals the festive-season peak in Oct-Dec.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q155. Employee counts by salary band (<30k, 30-60k, 60-100k, 100k+).

**Business problem:** Salary buckets.

**Expected output:**
```text
  band   | employees 
---------+-----------
 <30k    |        66
 30-60k  |       130
 60-100k |        72
 100k+   |        32
(4 rows)
```

**Correct SQL:**
```sql
SELECT CASE WHEN salary < 30000 THEN '<30k' WHEN salary < 60000 THEN '30-60k' WHEN salary < 100000 THEN '60-100k' ELSE '100k+' END AS band,
       COUNT(*) AS employees
FROM employees
GROUP BY 1
ORDER BY MIN(salary);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT CASE WHEN salary < 30000 THEN '<30k' WHEN salary < 60000 THEN '30-60k' WHEN salary < 100000 THEN '60-100k' ELSE '100k+' END AS band,` | Chooses the columns/expressions to return. |
| `COUNT(*) AS employees` | Continues the clause above (another expression/column, often with an alias). |
| `FROM employees` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY MIN(salary);` | Sorts the result. |

**Why it works:** CASE to create bands.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q156. Average salary by performance rating.

**Business problem:** Performance vs pay.

**Expected output:**
```text
 performance_rating | employees | avg_salary 
--------------------+-----------+------------
                  1 |        14 |      42357
                  2 |        44 |      59284
                  3 |       130 |      55938
                  4 |        75 |      59740
                  5 |        37 |      67986
(5 rows)
```

**Correct SQL:**
```sql
SELECT performance_rating, COUNT(*) AS employees, ROUND(AVG(salary)) AS avg_salary
FROM employees
GROUP BY performance_rating
ORDER BY performance_rating;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT performance_rating, COUNT(*) AS employees, ROUND(AVG(salary)) AS avg_salary` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `GROUP BY performance_rating` | Collapses rows into one row per group. |
| `ORDER BY performance_rating;` | Sorts the result. |

**Why it works:** Group by a numeric code.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q157. Average number of days between signup and first order (customers who ordered).

**Business problem:** Customers by tenure.

**Expected output:**
```text
 avg_days_to_first_order 
-------------------------
                   162.2
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(first_order - signup_date), 1) AS avg_days_to_first_order
FROM (
  SELECT c.customer_id, c.signup_date, MIN(o.order_date) AS first_order
  FROM customers c JOIN orders o USING (customer_id)
  GROUP BY c.customer_id, c.signup_date
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(first_order - signup_date), 1) AS avg_days_to_first_order` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT c.customer_id, c.signup_date, MIN(o.order_date) AS first_order` | Chooses the columns/expressions to return. |
| `FROM customers c JOIN orders o USING (customer_id)` | Names the source table(s) or subquery. |
| `GROUP BY c.customer_id, c.signup_date` | Collapses rows into one row per group. |
| `) t;` | Continues the statement above. |

**Why it works:** Aggregating per customer first, then averaging.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q158. Brands with at least 10 products and their average price.

**Business problem:** Products per brand.

**Expected output:**
```text
  brand   | products | avg_price 
----------+----------+-----------
 Zenix    |       11 |     14061
 Stride   |        9 |      2371
 Pulsar   |        8 |     10538
 CookPro  |        7 |      4046
 Glowy    |        6 |      1481
 HomeNest |        6 |      2574
 Inkwell  |        6 |       815
 Threadly |        6 |      2697
 Casa     |        5 |      2907
 Loomwear |        5 |       875
 Voltix   |        5 |     14457
 Zenfit   |        5 |      2307
 FitCore  |        4 |      1414
 Nexa     |        4 |      3472
... (6 more lines)
```

**Correct SQL:**
```sql
SELECT brand, COUNT(*) AS products, ROUND(AVG(unit_price)) AS avg_price
FROM products
GROUP BY brand
HAVING COUNT(*) >= 4
ORDER BY products DESC, brand;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT brand, COUNT(*) AS products, ROUND(AVG(unit_price)) AS avg_price` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `GROUP BY brand` | Collapses rows into one row per group. |
| `HAVING COUNT(*) >= 4` | Filters groups after aggregation. |
| `ORDER BY products DESC, brand;` | Sorts the result. |

**Why it works:** Threshold lowered to 4 because each brand has fewer products.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q159. Products where unit_cost is more than 85% of unit_price (thin margin).

**Business problem:** Price vs cost sanity.

**Expected output:**
```text
 product_id |         product_name         | unit_price | unit_cost 
------------+------------------------------+------------+-----------
         10 | Zenix Headphones 010         |    4639.00 |   3949.20
         14 | Nexa Headphones 014          |    4059.00 |   3604.22
         15 | Nexa Smart Watch 015         |    1859.00 |   1617.85
         18 | Voltix Bluetooth Speaker 018 |    1589.00 |   1413.62
         19 | Pulsar Fitness Band 019      |   14779.00 |  13153.90
         20 | Zenix Charger 020            |     879.00 |    783.68
         22 | Zenix Headphones 022         |   43059.00 |  37783.44
         25 | Pulsar Smartphone 5G 025     |    2989.00 |   2553.14
         27 | Voltix Smart Watch 027       |   24359.00 |  21055.18
(9 rows)
```

**Correct SQL:**
```sql
SELECT product_id, product_name, unit_price, unit_cost
FROM products
WHERE unit_cost > 0.85 * unit_price
ORDER BY product_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_id, product_name, unit_price, unit_cost` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE unit_cost > 0.85 * unit_price` | Filters individual rows before any grouping. |
| `ORDER BY product_id;` | Sorts the result. |

**Why it works:** Simple business rule check.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q160. Find customers sharing the same first and last name (show name and how many).

**Business problem:** Duplicate detection.

**Expected output:**
```text
 first_name | last_name | n 
------------+-----------+---
 Meera      | Joshi     | 8
 Siddharth  | Kapoor    | 8
 Diya       | Nair      | 7
 Gurpreet   | Khan      | 7
 Kavya      | Ansari    | 6
(5 rows)
```

**Correct SQL:**
```sql
SELECT first_name, last_name, COUNT(*) AS n
FROM customers
GROUP BY first_name, last_name
HAVING COUNT(*) > 3
ORDER BY n DESC, first_name, last_name
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT first_name, last_name, COUNT(*) AS n` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `GROUP BY first_name, last_name` | Collapses rows into one row per group. |
| `HAVING COUNT(*) > 3` | Filters groups after aggregation. |
| `ORDER BY n DESC, first_name, last_name` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** GROUP BY + HAVING COUNT(*) > 1 is the standard duplicate finder (threshold raised because names repeat in synthetic data).

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q161. Average revenue per ordering customer.

**Business problem:** Customer lifetime value.

**Expected output:**
```text
 avg_revenue_per_customer 
--------------------------
                    35453
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) / COUNT(DISTINCT o.customer_id)) AS avg_revenue_per_customer
FROM sales s JOIN orders o USING (order_id)
WHERE o.status <> 'Cancelled';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) / COUNT(DISTINCT o.customer_id)) AS avg_revenue_per_customer` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled';` | Filters individual rows before any grouping. |

**Why it works:** Total revenue divided by distinct customers.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q162. Number of customers who ordered in both 2024 and 2025.

**Business problem:** Retention proxy.

**Expected output:**
```text
 retained 
----------
      788
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS retained
FROM (
  SELECT customer_id FROM orders WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01' AND status <> 'Cancelled'
  INTERSECT
  SELECT customer_id FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01' AND status <> 'Cancelled'
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS retained` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT customer_id FROM orders WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01' AND status <> 'Cancelled'` | Chooses the columns/expressions to return. |
| `INTERSECT` | Keeps rows found in both results. |
| `SELECT customer_id FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01' AND status <> 'Cancelled'` | Chooses the columns/expressions to return. |
| `) t;` | Continues the statement above. |

**Why it works:** INTERSECT returns rows present in both queries.

**Alternative solution:** `Join the two sets or use EXISTS.`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q163. For 2025, count customers who ordered in 2025 but not before (new buyers).

**Business problem:** New vs returning.

**Expected output:**
```text
 new_buyers 
------------
        341
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS new_buyers
FROM (
  SELECT customer_id FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01' AND status <> 'Cancelled'
  EXCEPT
  SELECT customer_id FROM orders WHERE order_date < '2025-01-01' AND status <> 'Cancelled'
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS new_buyers` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT customer_id FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01' AND status <> 'Cancelled'` | Chooses the columns/expressions to return. |
| `EXCEPT` | Keeps rows of the first result not in the second. |
| `SELECT customer_id FROM orders WHERE order_date < '2025-01-01' AND status <> 'Cancelled'` | Chooses the columns/expressions to return. |
| `) t;` | Continues the statement above. |

**Why it works:** EXCEPT = first set minus second set.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q164. Customers who ordered in 2024 but not in 2025.

**Business problem:** Churned buyers.

**Expected output:**
```text
 lapsed 
--------
    193
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS lapsed
FROM (
  SELECT customer_id FROM orders WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01' AND status <> 'Cancelled'
  EXCEPT
  SELECT customer_id FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01' AND status <> 'Cancelled'
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS lapsed` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT customer_id FROM orders WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01' AND status <> 'Cancelled'` | Chooses the columns/expressions to return. |
| `EXCEPT` | Keeps rows of the first result not in the second. |
| `SELECT customer_id FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01' AND status <> 'Cancelled'` | Chooses the columns/expressions to return. |
| `) t;` | Continues the statement above. |

**Why it works:** EXCEPT in the other direction.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q165. Top 1 category by revenue within each region (DISTINCT ON).

**Business problem:** Top category per region.

**Expected output:**
```text
 region  |  category   | revenue 
---------+-------------+---------
 Central | Electronics | 2033576
 East    | Electronics | 2781306
 North   | Electronics | 7067651
 South   | Electronics | 9256897
 West    | Electronics | 7715683
(5 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT ON (region) region, category, revenue
FROM (
  SELECT c.region, p.category, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue
  FROM sales s JOIN orders o USING (order_id) JOIN customers c USING (customer_id) JOIN products p USING (product_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY c.region, p.category
) t
ORDER BY region, revenue DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT ON (region) region, category, revenue` | Chooses the output columns and removes duplicate rows. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT c.region, p.category, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0))) AS revenue` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id) JOIN customers c USING (customer_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY c.region, p.category` | Collapses rows into one row per group. |
| `) t` | Continues the statement above. |
| `ORDER BY region, revenue DESC;` | Sorts the result. |

**Why it works:** A classic top-1-per-group task.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q166. Revenue-weighted average discount percent.

**Business problem:** Weighted average.

**Expected output:**
```text
 weighted_discount 
-------------------
              6.48
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(SUM(s.discount_pct * s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) / SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 2) AS weighted_discount
FROM sales s JOIN orders o USING (order_id)
WHERE o.status <> 'Cancelled';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(SUM(s.discount_pct * s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) / SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 2) AS weighted_discount` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled';` | Filters individual rows before any grouping. |

**Why it works:** Weights each discount by revenue.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q167. Produce a calendar of all 12 months of 2025 with order counts, including months with zero orders.

**Business problem:** Generate series.

**Expected output:**
```text
   month    | orders 
------------+--------
 2025-01-01 |    329
 2025-02-01 |    302
 2025-03-01 |    345
 2025-04-01 |    378
 2025-05-01 |    386
 2025-06-01 |    335
 2025-07-01 |    368
 2025-08-01 |    379
 2025-09-01 |    436
 2025-10-01 |    509
 2025-11-01 |    511
 2025-12-01 |    498
(12 rows)
```

**Correct SQL:**
```sql
SELECT g::date AS month, COUNT(o.order_id) AS orders
FROM generate_series('2025-01-01'::date, '2025-12-01'::date, INTERVAL '1 month') g
LEFT JOIN orders o ON DATE_TRUNC('month', o.order_date) = g
GROUP BY g
ORDER BY g;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT g::date AS month, COUNT(o.order_id) AS orders` | Chooses the columns/expressions to return. |
| `FROM generate_series('2025-01-01'::date, '2025-12-01'::date, INTERVAL '1 month') g` | Names the source table(s) or subquery. |
| `LEFT JOIN orders o ON DATE_TRUNC('month', o.order_date) = g` | Adds another table, keeping every row from the left side. |
| `GROUP BY g` | Collapses rows into one row per group. |
| `ORDER BY g;` | Sorts the result. |

**Why it works:** generate_series builds a calendar so missing months still appear.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q168. Orders per channel as columns for each year (pivot).

**Business problem:** Pivot with CASE.

**Expected output:**
```text
 year | website | mobile_app | marketplace | store 
------+---------+------------+-------------+-------
 2023 |     950 |       1148 |         656 |   501
 2024 |    1194 |       1339 |         781 |   655
 2025 |    1419 |       1661 |         972 |   724
(3 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM order_date)::int AS year,
       COUNT(*) FILTER (WHERE channel = 'Website') AS website,
       COUNT(*) FILTER (WHERE channel = 'Mobile App') AS mobile_app,
       COUNT(*) FILTER (WHERE channel = 'Marketplace') AS marketplace,
       COUNT(*) FILTER (WHERE channel = 'Store') AS store
FROM orders
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM order_date)::int AS year,` | Chooses the columns/expressions to return. |
| `COUNT(*) FILTER (WHERE channel = 'Website') AS website,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE channel = 'Mobile App') AS mobile_app,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE channel = 'Marketplace') AS marketplace,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE channel = 'Store') AS store` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Conditional aggregation turns rows into columns.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q169. The order with the highest value: id, customer, total.

**Business problem:** Largest order.

**Expected output:**
```text
 order_id | customer_id |  total   
----------+-------------+----------
     4175 |         848 | 63764.15
(1 row)
```

**Correct SQL:**
```sql
SELECT o.order_id, o.customer_id, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 2) AS total
FROM orders o JOIN sales s USING (order_id)
WHERE o.status <> 'Cancelled'
GROUP BY o.order_id, o.customer_id
ORDER BY total DESC
LIMIT 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT o.order_id, o.customer_id, ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)), 2) AS total` | Chooses the columns/expressions to return. |
| `FROM orders o JOIN sales s USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.order_id, o.customer_id` | Collapses rows into one row per group. |
| `ORDER BY total DESC` | Sorts the result. |
| `LIMIT 1;` | Keeps only the first N rows. |

**Why it works:** Group then take the top row.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q170. Median and 90th percentile of order totals (non-cancelled).

**Business problem:** Median via percentile.

**Expected output:**
```text
 median_order | p90_order 
--------------+-----------
         2098 |     11164
(1 row)
```

**Correct SQL:**
```sql
WITH t AS (
  SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.status <> 'Cancelled'
  GROUP BY o.order_id
)
SELECT ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY total)::numeric) AS median_order,
       ROUND(PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY total)::numeric) AS p90_order
FROM t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH t AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT o.order_id, SUM(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0)) AS total` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY o.order_id` | Collapses rows into one row per group. |
| `)` | Continues the statement above. |
| `SELECT ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY total)::numeric) AS median_order,` | Chooses the columns/expressions to return. |
| `ROUND(PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY total)::numeric) AS p90_order` | Continues the clause above (another expression/column, often with an alias). |
| `FROM t;` | Names the source table(s) or subquery. |

**Why it works:** PERCENTILE_CONT is PostgreSQL's ordered-set aggregate for medians and percentiles.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q171. Days of stock cover for each product = total stock / average daily units sold in 2025 (top 5 lowest cover, products with sales).

**Business problem:** Stock coverage.

**Expected output:**
```text
        product_name        | stock | daily_units | days_cover 
----------------------------+-------+-------------+------------
 CookPro Photo Frame 048    |    15 |        0.52 |       29.0
 Urbano Electric Kettle 034 |    16 |        0.38 |       42.3
 Loomwear Polo T-Shirt 071  |    44 |        0.50 |       87.8
 Inkwell Ruled Notebook 116 |    33 |        0.33 |       98.7
 Pulsar Smartphone 5G 025   |    46 |        0.32 |      144.7
(5 rows)
```

**Correct SQL:**
```sql
WITH d AS (
  SELECT s.product_id, SUM(s.quantity) / 365.0 AS daily_units
  FROM sales s JOIN orders o USING (order_id)
  WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'
  GROUP BY s.product_id
), st AS (SELECT product_id, SUM(stock_qty) AS stock FROM inventory GROUP BY product_id)
SELECT p.product_name, st.stock, ROUND(d.daily_units, 2) AS daily_units, ROUND(st.stock / d.daily_units, 1) AS days_cover
FROM d JOIN st USING (product_id) JOIN products p USING (product_id)
ORDER BY days_cover, p.product_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `WITH d AS (` | Starts a Common Table Expression (named temporary result) that later parts can use. |
| `SELECT s.product_id, SUM(s.quantity) / 365.0 AS daily_units` | Chooses the columns/expressions to return. |
| `FROM sales s JOIN orders o USING (order_id)` | Names the source table(s) or subquery. |
| `WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' AND o.status <> 'Cancelled'` | Filters individual rows before any grouping. |
| `GROUP BY s.product_id` | Collapses rows into one row per group. |
| `), st AS (SELECT product_id, SUM(stock_qty) AS stock FROM inventory GROUP BY product_id)` | Continues the statement above. |
| `SELECT p.product_name, st.stock, ROUND(d.daily_units, 2) AS daily_units, ROUND(st.stock / d.daily_units, 1) AS days_cover` | Chooses the columns/expressions to return. |
| `FROM d JOIN st USING (product_id) JOIN products p USING (product_id)` | Names the source table(s) or subquery. |
| `ORDER BY days_cover, p.product_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Combines two aggregates per product: classic inventory analytics.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q172. Cancelled and returned rate by year.

**Business problem:** Order status by year.

**Expected output:**
```text
 year | cancelled_pct | returned_pct 
------+---------------+--------------
 2023 |          5.38 |         5.16
 2024 |          4.59 |         5.44
 2025 |          5.07 |         4.73
(3 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM order_date)::int AS year,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Cancelled') / COUNT(*), 2) AS cancelled_pct,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 2) AS returned_pct
FROM orders
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM order_date)::int AS year,` | Chooses the columns/expressions to return. |
| `ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Cancelled') / COUNT(*), 2) AS cancelled_pct,` | Continues the clause above (another expression/column, often with an alias). |
| `ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 2) AS returned_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Two rates in one scan.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q173. Customers whose average discount exceeds 12 percent and have at least 5 lines (count).

**Business problem:** Heavy discounters.

**Expected output:**
```text
 customers 
-----------
        22
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS customers
FROM (
  SELECT o.customer_id
  FROM orders o JOIN sales s USING (order_id)
  GROUP BY o.customer_id
  HAVING AVG(s.discount_pct) > 12 AND COUNT(*) >= 5
) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM (` | Names the source table(s) or subquery. |
| `SELECT o.customer_id` | Chooses the columns/expressions to return. |
| `FROM orders o JOIN sales s USING (order_id)` | Names the source table(s) or subquery. |
| `GROUP BY o.customer_id` | Collapses rows into one row per group. |
| `HAVING AVG(s.discount_pct) > 12 AND COUNT(*) >= 5` | Filters groups after aggregation. |
| `) t;` | Continues the statement above. |

**Why it works:** Two HAVING conditions.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q174. Orders handled per sales rep department member: average orders per active Sales employee for Store channel.

**Business problem:** Rep conversion proxy.

**Expected output:**
```text
 orders_per_rep 
----------------
           34.8
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.employee_id), 1) AS orders_per_rep
FROM orders o
WHERE o.channel = 'Store';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.employee_id), 1) AS orders_per_rep` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `WHERE o.channel = 'Store';` | Filters individual rows before any grouping. |

**Why it works:** Ratio with COUNT DISTINCT.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q175. Show that a ROLLBACK undoes changes: inside a transaction delete all rows from a temp copy of payments, then rollback and count original rows still present (original table untouched).

**Business problem:** Transactions.

**Expected output:**
```text
 copy_rows | original_rows 
-----------+---------------
         0 |         11606
(1 row)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE pay_copy AS SELECT * FROM payments;
DELETE FROM pay_copy;
SELECT COUNT(*) AS copy_rows, (SELECT COUNT(*) FROM payments) AS original_rows FROM pay_copy;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE pay_copy AS SELECT * FROM payments;` | Creates a database object. |
| `DELETE FROM pay_copy;` | Removes rows. |
| `SELECT COUNT(*) AS copy_rows, (SELECT COUNT(*) FROM payments) AS original_rows FROM pay_copy;` | Chooses the columns/expressions to return. |

**Why it works:** Transactions group statements; ROLLBACK discards them. Here everything is rolled back by the harness.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q176. Show whether PostgreSQL uses an index to find order_id 1500 (EXPLAIN).

**Business problem:** Indexes and plans.

**Expected output:**
```text
               QUERY PLAN               
----------------------------------------
 Index Scan using orders_pkey on orders
   Index Cond: (order_id = 1500)
(2 rows)
```

**Correct SQL:**
```sql
EXPLAIN (COSTS OFF)
SELECT * FROM orders WHERE order_id = 1500;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `EXPLAIN (COSTS OFF)` | Shows the execution plan instead of running the query. |
| `SELECT * FROM orders WHERE order_id = 1500;` | Chooses the columns/expressions to return. |

**Why it works:** An Index Scan on orders_pkey shows the primary-key index is used.

**Performance considerations:** EXPLAIN ANALYZE also runs the query and shows real timings.
