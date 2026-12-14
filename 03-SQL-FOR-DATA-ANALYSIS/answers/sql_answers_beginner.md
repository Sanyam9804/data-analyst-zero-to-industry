# SQL Answer Key - Beginner

Every query below was **executed on PostgreSQL 18** against the practice database when this file was built; the output shown is real. DML/DDL questions ran inside a transaction that was rolled back.

## Q1. Show the first 5 rows of customers (all columns).

**Business problem:** A new analyst wants to see what the customers table looks like.

**Expected output:**
```text
 customer_id | first_name | last_name | gender | birth_date |    city    |    state    | region | signup_date | segment | acquisition_channel |            email             
-------------+------------+-----------+--------+------------+------------+-------------+--------+-------------+---------+---------------------+------------------------------
           1 | Riya       | Malhotra  | Male   | 1979-11-30 | Delhi      | Delhi       | North  | 2023-10-12  | Regular | Email               | riya.malhotra1@mail.example
           2 | Vihaan     | Chauhan   | Male   | 1979-09-07 | Bengaluru  | Karnataka   | South  | 2024-08-07  | Regular | Referral            | vihaan.chauhan2@mail.example
           3 | Isha       | Chauhan   | Male   | 1983-10-03 | Chandigarh | Chandigarh  | North  | 2022-11-02  | Budget  | Email               | isha.chauhan3@mail.example
           4 | Saanvi     | Desai     | Female | 2004-10-21 | Mumbai     | Maharashtra | West   | 2023-05-20  | Budget  | Organic Search      | 
           5 | Saanvi     | Ansari    | Female | 1965-02-23 | Mumbai     | Maharashtra | West   | 2023-09-16  | Regular | Referral            | saanvi.ansari5@mail.example
(5 rows)
```

**Correct SQL:**
```sql
SELECT *
FROM customers
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT *` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** `LIMIT` restricts rows; without ORDER BY the 5 rows are arbitrary.

**Performance considerations:** Avoid SELECT * in production queries; list columns to reduce data transfer.

## Q2. List customer first name, last name and city for the first 10 customers by customer_id.

**Business problem:** Marketing needs a list of cities.

**Expected output:**
```text
 first_name | last_name |    city    
------------+-----------+------------
 Riya       | Malhotra  | Delhi
 Vihaan     | Chauhan   | Bengaluru
 Isha       | Chauhan   | Chandigarh
 Saanvi     | Desai     | Mumbai
 Saanvi     | Ansari    | Mumbai
 Farhan     | Joshi     | Hyderabad
 Lakshmi    | Menon     | Lucknow
 Varun      | Bhatia    | Jaipur
 Arjun      | Rao       | Delhi
 Priya      | Bhatia    | Kolkata
(10 rows)
```

**Correct SQL:**
```sql
SELECT first_name, last_name, city
FROM customers
ORDER BY customer_id
LIMIT 10;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT first_name, last_name, city` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `ORDER BY customer_id` | Sorts the result. |
| `LIMIT 10;` | Keeps only the first N rows. |

**Why it works:** Selecting only the needed columns and ordering makes the result stable.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q3. List the distinct order channels.

**Business problem:** Operations wants to know all sales channels.

**Expected output:**
```text
   channel   
-------------
 Marketplace
 Mobile App
 Store
 Website
(4 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT channel
FROM orders
ORDER BY channel;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT channel` | Chooses the output columns and removes duplicate rows. |
| `FROM orders` | Names the source table(s) or subquery. |
| `ORDER BY channel;` | Sorts the result. |

**Why it works:** DISTINCT removes duplicates.

**Alternative solution:** `SELECT channel FROM orders GROUP BY channel ORDER BY channel;`

**Performance considerations:** DISTINCT and GROUP BY use the same plan for this case.

## Q4. Count all rows in orders.

**Business problem:** Finance asks how many orders exist.

**Expected output:**
```text
 total_orders 
--------------
        12000
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS total_orders
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS total_orders` | Chooses the columns/expressions to return. |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** COUNT(*) counts every row.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q5. List product name and price for the 10 most expensive products.

**Business problem:** The team wants the price list sorted.

**Expected output:**
```text
        product_name        | unit_price 
----------------------------+------------
 Zenix Headphones 022       |   43059.00
 Pulsar Smart Watch 007     |   40209.00
 Voltix Headphones 006      |   28659.00
 Zenix Wireless Earbuds 026 |   26879.00
 Voltix Smart Watch 027     |   24359.00
 Zenix Smartphone 5G 013    |   17389.00
 Zenix Power Bank 028       |   17259.00
 Voltix Fitness Band 003    |   16739.00
 Zenix Feature Phone 009    |   15129.00
 Pulsar Fitness Band 019    |   14779.00
(10 rows)
```

**Correct SQL:**
```sql
SELECT product_name, unit_price
FROM products
ORDER BY unit_price DESC
LIMIT 10;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_name, unit_price` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `ORDER BY unit_price DESC` | Sorts the result. |
| `LIMIT 10;` | Keeps only the first N rows. |

**Why it works:** ORDER BY ... DESC then LIMIT gives top-N.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q6. List products with a unit price below 300, cheapest first.

**Business problem:** A buyer needs cheap items.

**Expected output:**
```text
        product_name        | unit_price 
----------------------------+------------
 Inkwell Stapler 109        |      90.00
 Scribe Fiction Novel 107   |     110.00
 Inkwell Ruled Notebook 116 |     114.00
 Petal Moisturiser 075      |     198.00
 Glowy Compact 077          |     239.00
 Scribe Planner 112         |     239.00
 Glowy Hair Oil 084         |     289.00
 CookPro Photo Frame 048    |     299.00
(8 rows)
```

**Correct SQL:**
```sql
SELECT product_name, unit_price
FROM products
WHERE unit_price < 300
ORDER BY unit_price;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_name, unit_price` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE unit_price < 300` | Filters individual rows before any grouping. |
| `ORDER BY unit_price;` | Sorts the result. |

**Why it works:** WHERE filters rows before ordering.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q7. List first name, last name of customers living in Pune, ordered by last name then first name.

**Business problem:** Customer support needs customers from one city.

**Expected output:**
```text
 first_name | last_name  
------------+------------
 Aditya     | Ansari
 Harpreet   | Ansari
 Jaspreet   | Ansari
 Sneha      | Ansari
 Varun      | Ansari
 Lakshmi    | Banerjee
 Rahul      | Banerjee
 Karan      | Bhatia
 Rohan      | Bhatia
 Sneha      | Bhatia
 Sneha      | Bhatia
 Vikram     | Bhatia
 Harpreet   | Chatterjee
 Jaspreet   | Chatterjee
... (88 more lines)
```

**Correct SQL:**
```sql
SELECT first_name, last_name
FROM customers
WHERE city = 'Pune'
ORDER BY last_name, first_name;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT first_name, last_name` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE city = 'Pune'` | Filters individual rows before any grouping. |
| `ORDER BY last_name, first_name;` | Sorts the result. |

**Why it works:** Text values use single quotes; ORDER BY accepts several columns.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q8. Count the Active employees.

**Business problem:** HR wants current staff.

**Expected output:**
```text
 active_employees 
------------------
              271
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS active_employees
FROM employees
WHERE status = 'Active';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS active_employees` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `WHERE status = 'Active';` | Filters individual rows before any grouping. |

**Why it works:** Filter then count.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q9. How many orders were placed in January 2025? (use BETWEEN)

**Business problem:** Sales wants an unusual date range.

**Expected output:**
```text
 jan_2025_orders 
-----------------
             329
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS jan_2025_orders
FROM orders
WHERE order_date BETWEEN '2025-01-01' AND '2025-01-31';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS jan_2025_orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE order_date BETWEEN '2025-01-01' AND '2025-01-31';` | Filters individual rows before any grouping. |

**Why it works:** BETWEEN is inclusive on both ends; safe for DATE columns.

**Alternative solution:** `WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01'`

**Performance considerations:** Half-open ranges (>= and <) are safest for timestamps.

## Q10. Count customers in Delhi, Mumbai or Bengaluru (use IN).

**Business problem:** Marketing targets some cities.

**Expected output:**
```text
 customers 
-----------
       746
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS customers
FROM customers
WHERE city IN ('Delhi', 'Mumbai', 'Bengaluru');
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE city IN ('Delhi', 'Mumbai', 'Bengaluru');` | Filters individual rows before any grouping. |

**Why it works:** IN is a short form of several OR conditions.

**Alternative solution:** `WHERE city = 'Delhi' OR city = 'Mumbai' OR city = 'Bengaluru'`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q11. List distinct brands whose name starts with 'Z' or 'P'.

**Business problem:** A promotion targets certain brands.

**Expected output:**
```text
  brand   
----------
 PageTurn
 Peak
 Petal
 Pulsar
 Zenfit
 Zenix
(6 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT brand
FROM products
WHERE brand LIKE 'Z%' OR brand LIKE 'P%'
ORDER BY brand;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT brand` | Chooses the output columns and removes duplicate rows. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE brand LIKE 'Z%' OR brand LIKE 'P%'` | Filters individual rows before any grouping. |
| `ORDER BY brand;` | Sorts the result. |

**Why it works:** LIKE 'Z%' = starts with Z; % means any characters.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q12. Find products whose name contains 'watch' regardless of case.

**Business problem:** Search box needs case-insensitive matching.

**Expected output:**
```text
 product_id |      product_name      
------------+------------------------
          7 | Pulsar Smart Watch 007
         15 | Nexa Smart Watch 015
         27 | Voltix Smart Watch 027
(3 rows)
```

**Correct SQL:**
```sql
SELECT product_id, product_name
FROM products
WHERE product_name ILIKE '%watch%'
ORDER BY product_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_id, product_name` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE product_name ILIKE '%watch%'` | Filters individual rows before any grouping. |
| `ORDER BY product_id;` | Sorts the result. |

**Why it works:** ILIKE is PostgreSQL's case-insensitive LIKE.

**Alternative solution:** `WHERE LOWER(product_name) LIKE '%watch%'`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q13. How many customers have no email recorded?

**Business problem:** Data quality check.

**Expected output:**
```text
 missing_email 
---------------
           132
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS missing_email
FROM customers
WHERE email IS NULL;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS missing_email` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE email IS NULL;` | Filters individual rows before any grouping. |

**Why it works:** NULL means unknown; test with IS NULL, never = NULL.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q14. How many customers do have a birth date?

**Business problem:** Data quality check.

**Expected output:**
```text
 with_birth_date 
-----------------
            1911
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(birth_date) AS with_birth_date
FROM customers;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(birth_date) AS with_birth_date` | Chooses the columns/expressions to return. |
| `FROM customers;` | Names the source table(s) or subquery. |

**Why it works:** COUNT(column) ignores NULLs; COUNT(*) does not.

**Alternative solution:** `SELECT COUNT(*) FROM customers WHERE birth_date IS NOT NULL;`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q15. Sum shipping_cost for all orders.

**Business problem:** Finance wants the total shipping charged.

**Expected output:**
```text
 total_shipping 
----------------
      618274.00
(1 row)
```

**Correct SQL:**
```sql
SELECT SUM(shipping_cost) AS total_shipping
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT SUM(shipping_cost) AS total_shipping` | Chooses the columns/expressions to return. |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** SUM adds values, ignoring NULLs.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q16. Find the average, minimum and maximum unit price of products.

**Business problem:** Pricing review.

**Expected output:**
```text
 avg_price | min_price | max_price 
-----------+-----------+-----------
   4218.38 |     90.00 |  43059.00
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(unit_price), 2) AS avg_price,
       MIN(unit_price) AS min_price,
       MAX(unit_price) AS max_price
FROM products;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(unit_price), 2) AS avg_price,` | Chooses the columns/expressions to return. |
| `MIN(unit_price) AS min_price,` | Continues the clause above (another expression/column, often with an alias). |
| `MAX(unit_price) AS max_price` | Continues the clause above (another expression/column, often with an alias). |
| `FROM products;` | Names the source table(s) or subquery. |

**Why it works:** Several aggregates can be computed in one scan.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q17. Count products per category, largest category first.

**Business problem:** Catalogue overview.

**Expected output:**
```text
      category      | products 
--------------------+----------
 Electronics        |       28
 Fashion            |       24
 Home & Kitchen     |       22
 Beauty             |       16
 Sports             |       16
 Books & Stationery |       14
(6 rows)
```

**Correct SQL:**
```sql
SELECT category, COUNT(*) AS products
FROM products
GROUP BY category
ORDER BY products DESC, category;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT category, COUNT(*) AS products` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `GROUP BY category` | Collapses rows into one row per group. |
| `ORDER BY products DESC, category;` | Sorts the result. |

**Why it works:** GROUP BY makes one row per category; every non-aggregate column must be in GROUP BY.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q18. Count orders by status.

**Business problem:** Order status monitoring.

**Expected output:**
```text
  status   | orders 
-----------+--------
 Delivered |  10665
 Returned  |    610
 Cancelled |    599
 Shipped   |    126
(4 rows)
```

**Correct SQL:**
```sql
SELECT status, COUNT(*) AS orders
FROM orders
GROUP BY status
ORDER BY orders DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT status, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY status` | Collapses rows into one row per group. |
| `ORDER BY orders DESC;` | Sorts the result. |

**Why it works:** Typical status distribution check.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q19. Count orders by channel, most to least.

**Business problem:** Channel mix.

**Expected output:**
```text
   channel   | orders 
-------------+--------
 Mobile App  |   4148
 Website     |   3563
 Marketplace |   2409
 Store       |   1880
(4 rows)
```

**Correct SQL:**
```sql
SELECT channel, COUNT(*) AS orders
FROM orders
GROUP BY channel
ORDER BY orders DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT channel, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY channel` | Collapses rows into one row per group. |
| `ORDER BY orders DESC;` | Sorts the result. |

**Why it works:** Group and sort.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q20. Count customers per segment.

**Business problem:** Segment mix.

**Expected output:**
```text
 segment | customers 
---------+-----------
 Regular |      1077
 Budget  |       488
 Premium |       435
(3 rows)
```

**Correct SQL:**
```sql
SELECT segment, COUNT(*) AS customers
FROM customers
GROUP BY segment
ORDER BY customers DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT segment, COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `GROUP BY segment` | Collapses rows into one row per group. |
| `ORDER BY customers DESC;` | Sorts the result. |

**Why it works:** Group and count.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q21. Show categories having more than 20 products.

**Business problem:** Large categories only.

**Expected output:**
```text
    category    | products 
----------------+----------
 Electronics    |       28
 Fashion        |       24
 Home & Kitchen |       22
(3 rows)
```

**Correct SQL:**
```sql
SELECT category, COUNT(*) AS products
FROM products
GROUP BY category
HAVING COUNT(*) > 20
ORDER BY products DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT category, COUNT(*) AS products` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `GROUP BY category` | Collapses rows into one row per group. |
| `HAVING COUNT(*) > 20` | Filters groups after aggregation. |
| `ORDER BY products DESC;` | Sorts the result. |

**Why it works:** HAVING filters groups after aggregation; WHERE filters rows before.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q22. Count customers by region, then by state within region; show the first 8 rows.

**Business problem:** Customer geography.

**Expected output:**
```text
 region |     state     | customers 
--------+---------------+-----------
 West   | Maharashtra   |       362
 South  | Karnataka     |       260
 North  | Delhi         |       225
 West   | Gujarat       |       193
 South  | Tamil Nadu    |       170
 South  | Telangana     |       154
 East   | West Bengal   |       125
 North  | Uttar Pradesh |        97
(8 rows)
```

**Correct SQL:**
```sql
SELECT region, state, COUNT(*) AS customers
FROM customers
GROUP BY region, state
ORDER BY customers DESC, state
LIMIT 8;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT region, state, COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `GROUP BY region, state` | Collapses rows into one row per group. |
| `ORDER BY customers DESC, state` | Sorts the result. |
| `LIMIT 8;` | Keeps only the first N rows. |

**Why it works:** Grouping by two columns gives one row per combination.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q23. Show products 11 to 20 when sorted by product_id (page 2 of 10 rows).

**Business problem:** Pagination for a report.

**Expected output:**
```text
 product_id |         product_name         
------------+------------------------------
         11 | Pulsar Fitness Band 011
         12 | Pulsar Charger 012
         13 | Zenix Smartphone 5G 013
         14 | Nexa Headphones 014
         15 | Nexa Smart Watch 015
         16 | Nexa Phone Case 016
         17 | Pulsar Feature Phone 017
         18 | Voltix Bluetooth Speaker 018
         19 | Pulsar Fitness Band 019
         20 | Zenix Charger 020
(10 rows)
```

**Correct SQL:**
```sql
SELECT product_id, product_name
FROM products
ORDER BY product_id
LIMIT 10 OFFSET 10;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_id, product_name` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `ORDER BY product_id` | Sorts the result. |
| `LIMIT 10 OFFSET 10;` | Keeps only the first N rows. |

**Why it works:** OFFSET skips rows; always combine with ORDER BY.

**Performance considerations:** Large OFFSET values are slow; use keyset pagination (WHERE id > last_id) for big tables.

## Q24. Show product_name as 'Product' and unit_price as 'Price (Rs)' for 3 products by id.

**Business problem:** Readable report headings.

**Expected output:**
```text
          Product           | Price (Rs) 
----------------------------+------------
 Pulsar Feature Phone 001   |    1159.00
 Zenix Wireless Earbuds 002 |   14759.00
 Voltix Fitness Band 003    |   16739.00
(3 rows)
```

**Correct SQL:**
```sql
SELECT product_name AS "Product",
       unit_price AS "Price (Rs)"
FROM products
ORDER BY product_id
LIMIT 3;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_name AS "Product",` | Chooses the columns/expressions to return. |
| `unit_price AS "Price (Rs)"` | Continues the clause above (another expression/column, often with an alias). |
| `FROM products` | Names the source table(s) or subquery. |
| `ORDER BY product_id` | Sorts the result. |
| `LIMIT 3;` | Keeps only the first N rows. |

**Why it works:** AS creates aliases; double quotes allow spaces/case.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q25. For the first 5 products show name, price, cost and margin (price - cost).

**Business problem:** Margin estimate.

**Expected output:**
```text
        product_name        | unit_price | unit_cost | margin  
----------------------------+------------+-----------+---------
 Pulsar Feature Phone 001   |    1159.00 |    945.39 |  213.61
 Zenix Wireless Earbuds 002 |   14759.00 |  11358.46 | 3400.54
 Voltix Fitness Band 003    |   16739.00 |  12949.82 | 3789.18
 Zenix Charger 004          |    1909.00 |   1471.74 |  437.26
 Pulsar Smartphone Lite 005 |    1709.00 |   1451.19 |  257.81
(5 rows)
```

**Correct SQL:**
```sql
SELECT product_name, unit_price, unit_cost,
       unit_price - unit_cost AS margin
FROM products
ORDER BY product_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_name, unit_price, unit_cost,` | Chooses the columns/expressions to return. |
| `unit_price - unit_cost AS margin` | Continues the clause above (another expression/column, often with an alias). |
| `FROM products` | Names the source table(s) or subquery. |
| `ORDER BY product_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Arithmetic operators work on columns.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q26. Show the 5 highest margin-percent products: name and margin_pct rounded to 1 decimal.

**Business problem:** Margin percent.

**Expected output:**
```text
    product_name    | margin_pct 
--------------------+------------
 Aura Shampoo 080   |       61.9
 Glowy Compact 089  |       61.0
 Glowy Hair Oil 084 |       60.6
 Glowy Perfume 078  |       60.5
 Aura Perfume 090   |       60.1
(5 rows)
```

**Correct SQL:**
```sql
SELECT product_name,
       ROUND(100.0 * (unit_price - unit_cost) / unit_price, 1) AS margin_pct
FROM products
ORDER BY margin_pct DESC, product_name
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_name,` | Chooses the columns/expressions to return. |
| `ROUND(100.0 * (unit_price - unit_cost) / unit_price, 1) AS margin_pct` | Continues the clause above (another expression/column, often with an alias). |
| `FROM products` | Names the source table(s) or subquery. |
| `ORDER BY margin_pct DESC, product_name` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** 100.0 forces decimal division; integer division would truncate.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q27. List employees with salary between 50000 and 60000, highest first (id, name, salary), 5 rows.

**Business problem:** Salary band check.

**Expected output:**
```text
 employee_id | first_name | last_name |  salary  
-------------+------------+-----------+----------
         205 | Aditya     | Nair      | 60000.00
          45 | Vikram     | Pillai    | 59500.00
          21 | Aarav      | Rao       | 58500.00
           2 | Riya       | Joshi     | 58000.00
          25 | Karan      | Rao       | 58000.00
(5 rows)
```

**Correct SQL:**
```sql
SELECT employee_id, first_name, last_name, salary
FROM employees
WHERE salary BETWEEN 50000 AND 60000
ORDER BY salary DESC, employee_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT employee_id, first_name, last_name, salary` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `WHERE salary BETWEEN 50000 AND 60000` | Filters individual rows before any grouping. |
| `ORDER BY salary DESC, employee_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** BETWEEN inclusive.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q28. List the 5 most recent leavers (status Left) with their termination date.

**Business problem:** Leavers analysis.

**Expected output:**
```text
 employee_id | first_name | last_name | termination_date 
-------------+------------+-----------+------------------
         257 | Siddharth  | Ansari    | 2025-12-22
         234 | Anjali     | Pillai    | 2025-11-18
          50 | Pooja      | Nair      | 2025-09-23
         190 | Manish     | Yadav     | 2025-05-30
         166 | Meera      | Mishra    | 2025-03-30
(5 rows)
```

**Correct SQL:**
```sql
SELECT employee_id, first_name, last_name, termination_date
FROM employees
WHERE status = 'Left'
ORDER BY termination_date DESC, employee_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT employee_id, first_name, last_name, termination_date` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `WHERE status = 'Left'` | Filters individual rows before any grouping. |
| `ORDER BY termination_date DESC, employee_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Filter then sort descending.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q29. Count employees by gender.

**Business problem:** Gender split.

**Expected output:**
```text
 gender | employees 
--------+-----------
 Female |       124
 Male   |       176
(2 rows)
```

**Correct SQL:**
```sql
SELECT gender, COUNT(*) AS employees
FROM employees
GROUP BY gender
ORDER BY gender;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT gender, COUNT(*) AS employees` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `GROUP BY gender` | Collapses rows into one row per group. |
| `ORDER BY gender;` | Sorts the result. |

**Why it works:** Group count.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q30. Find the average salary of all employees, rounded to a whole number.

**Business problem:** Average salary check.

**Expected output:**
```text
 avg_salary 
------------
      58232
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(salary)) AS avg_salary
FROM employees;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(salary)) AS avg_salary` | Chooses the columns/expressions to return. |
| `FROM employees;` | Names the source table(s) or subquery. |

**Why it works:** ROUND(x) rounds to integer.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q31. Show the top 3 salaries with names.

**Business problem:** Top earners.

**Expected output:**
```text
 first_name | last_name |  salary   
------------+-----------+-----------
 Varun      | Reddy     | 186000.00
 Vikram     | Menon     | 181000.00
 Meera      | Desai     | 165500.00
(3 rows)
```

**Correct SQL:**
```sql
SELECT first_name, last_name, salary
FROM employees
ORDER BY salary DESC
LIMIT 3;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT first_name, last_name, salary` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `ORDER BY salary DESC` | Sorts the result. |
| `LIMIT 3;` | Keeps only the first N rows. |

**Why it works:** Top-N pattern.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q32. How many products launched in 2023?

**Business problem:** Product launch review.

**Expected output:**
```text
 launched_2023 
---------------
            33
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS launched_2023
FROM products
WHERE launch_date >= '2023-01-01' AND launch_date < '2024-01-01';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS launched_2023` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE launch_date >= '2023-01-01' AND launch_date < '2024-01-01';` | Filters individual rows before any grouping. |

**Why it works:** Half-open range.

**Alternative solution:** `WHERE EXTRACT(YEAR FROM launch_date) = 2023`

**Performance considerations:** Wrapping a column in a function prevents index use; range conditions are index friendly.

## Q33. List inactive products (is_active = false) - id and name.

**Business problem:** Discontinued products.

**Expected output:**
```text
 product_id |        product_name        
------------+----------------------------
          3 | Voltix Fitness Band 003
          8 | Voltix Phone Case 008
         13 | Zenix Smartphone 5G 013
         27 | Voltix Smart Watch 027
         28 | Zenix Power Bank 028
         41 | HomeNest Non-stick Pan 041
         53 | Stride Kids Shorts 053
(7 rows)
```

**Correct SQL:**
```sql
SELECT product_id, product_name
FROM products
WHERE NOT is_active
ORDER BY product_id;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT product_id, product_name` | Chooses the columns/expressions to return. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE NOT is_active` | Filters individual rows before any grouping. |
| `ORDER BY product_id;` | Sorts the result. |

**Why it works:** Boolean columns can be used directly; NOT reverses.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q34. Count payments by method.

**Business problem:** Payment mix.

**Expected output:**
```text
   method    | payments 
-------------+----------
 UPI         |     4353
 Credit Card |     2275
 Debit Card  |     1797
 COD         |     1490
 Net Banking |      986
 Wallet      |      705
(6 rows)
```

**Correct SQL:**
```sql
SELECT method, COUNT(*) AS payments
FROM payments
GROUP BY method
ORDER BY payments DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT method, COUNT(*) AS payments` | Chooses the columns/expressions to return. |
| `FROM payments` | Names the source table(s) or subquery. |
| `GROUP BY method` | Collapses rows into one row per group. |
| `ORDER BY payments DESC;` | Sorts the result. |

**Why it works:** Group count.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q35. Total amount of successful payments.

**Business problem:** Cash received.

**Expected output:**
```text
 successful_amount 
-------------------
       49596347.90
(1 row)
```

**Correct SQL:**
```sql
SELECT SUM(amount) AS successful_amount
FROM payments
WHERE status = 'Success';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT SUM(amount) AS successful_amount` | Chooses the columns/expressions to return. |
| `FROM payments` | Names the source table(s) or subquery. |
| `WHERE status = 'Success';` | Filters individual rows before any grouping. |

**Why it works:** Filter before SUM.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q36. Count payments by status.

**Business problem:** Payment failures.

**Expected output:**
```text
  status  | payments 
----------+----------
 Failed   |      205
 Refunded |      610
 Success  |    10791
(3 rows)
```

**Correct SQL:**
```sql
SELECT status, COUNT(*) AS payments
FROM payments
GROUP BY status
ORDER BY status;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT status, COUNT(*) AS payments` | Chooses the columns/expressions to return. |
| `FROM payments` | Names the source table(s) or subquery. |
| `GROUP BY status` | Collapses rows into one row per group. |
| `ORDER BY status;` | Sorts the result. |

**Why it works:** Check data proportions.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q37. Total stock quantity per warehouse.

**Business problem:** Warehouse check.

**Expected output:**
```text
  warehouse   | units 
--------------+-------
 Bengaluru WH |  5999
 Delhi WH     |  7037
 Kolkata WH   |  6439
 Mumbai WH    |  6882
(4 rows)
```

**Correct SQL:**
```sql
SELECT warehouse, SUM(stock_qty) AS units
FROM inventory
GROUP BY warehouse
ORDER BY warehouse;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT warehouse, SUM(stock_qty) AS units` | Chooses the columns/expressions to return. |
| `FROM inventory` | Names the source table(s) or subquery. |
| `GROUP BY warehouse` | Collapses rows into one row per group. |
| `ORDER BY warehouse;` | Sorts the result. |

**Why it works:** Group sum.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q38. List inventory rows where stock is below the reorder level (id, product, stock, reorder), by product_id, first 8.

**Business problem:** Reorder alert.

**Expected output:**
```text
 inventory_id | product_id | stock_qty | reorder_level 
--------------+------------+-----------+---------------
            1 |          1 |        22 |            30
           24 |         11 |        28 |            30
           27 |         12 |         8 |            20
           34 |         16 |        37 |            50
           45 |         22 |        23 |            30
           70 |         34 |        16 |            30
           80 |         40 |        43 |            80
           81 |         40 |        30 |            80
(8 rows)
```

**Correct SQL:**
```sql
SELECT inventory_id, product_id, stock_qty, reorder_level
FROM inventory
WHERE stock_qty < reorder_level
ORDER BY product_id, inventory_id
LIMIT 8;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT inventory_id, product_id, stock_qty, reorder_level` | Chooses the columns/expressions to return. |
| `FROM inventory` | Names the source table(s) or subquery. |
| `WHERE stock_qty < reorder_level` | Filters individual rows before any grouping. |
| `ORDER BY product_id, inventory_id` | Sorts the result. |
| `LIMIT 8;` | Keeps only the first N rows. |

**Why it works:** Comparing two columns in WHERE.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q39. How many inventory rows have zero stock?

**Business problem:** Out of stock.

**Expected output:**
```text
 zero_stock_rows 
-----------------
               4
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS zero_stock_rows
FROM inventory
WHERE stock_qty = 0;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS zero_stock_rows` | Chooses the columns/expressions to return. |
| `FROM inventory` | Names the source table(s) or subquery. |
| `WHERE stock_qty = 0;` | Filters individual rows before any grouping. |

**Why it works:** Equality filter.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q40. How many orders are still in Shipped status?

**Business problem:** Orders needing follow up.

**Expected output:**
```text
 shipped_orders 
----------------
            126
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS shipped_orders
FROM orders
WHERE status = 'Shipped';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS shipped_orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE status = 'Shipped';` | Filters individual rows before any grouping. |

**Why it works:** Simple filter.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q41. How many orders have no sales representative (employee_id is NULL)?

**Business problem:** Online vs store.

**Expected output:**
```text
 self_serve_orders 
-------------------
              9408
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS self_serve_orders
FROM orders
WHERE employee_id IS NULL;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS self_serve_orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE employee_id IS NULL;` | Filters individual rows before any grouping. |

**Why it works:** NULL test.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q42. Show order_id, order_date, ship_date and days_to_ship (ship_date - order_date) for the first 5 shipped orders by id.

**Business problem:** Delivery speed.

**Expected output:**
```text
 order_id | order_date | ship_date  | days_to_ship 
----------+------------+------------+--------------
     1001 | 2023-01-01 | 2023-01-05 |            4
     1002 | 2023-01-01 | 2023-01-06 |            5
     1003 | 2023-01-01 | 2023-01-08 |            7
     1004 | 2023-01-01 | 2023-01-03 |            2
     1005 | 2023-01-01 | 2023-01-07 |            6
(5 rows)
```

**Correct SQL:**
```sql
SELECT order_id, order_date, ship_date,
       ship_date - order_date AS days_to_ship
FROM orders
WHERE ship_date IS NOT NULL
ORDER BY order_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT order_id, order_date, ship_date,` | Chooses the columns/expressions to return. |
| `ship_date - order_date AS days_to_ship` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE ship_date IS NOT NULL` | Filters individual rows before any grouping. |
| `ORDER BY order_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Subtracting two DATEs gives an integer number of days in PostgreSQL.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q43. Average days between order and shipping, rounded to 2 decimals.

**Business problem:** Average shipping time.

**Expected output:**
```text
 avg_days_to_ship 
------------------
             4.01
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(ship_date - order_date), 2) AS avg_days_to_ship
FROM orders
WHERE ship_date IS NOT NULL;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(ship_date - order_date), 2) AS avg_days_to_ship` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE ship_date IS NOT NULL;` | Filters individual rows before any grouping. |

**Why it works:** AVG of date differences; cancelled orders (NULL ship_date) must be excluded.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q44. Count orders per year.

**Business problem:** Yearly order count.

**Expected output:**
```text
 year | orders 
------+--------
 2023 |   3255
 2024 |   3969
 2025 |   4776
(3 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM order_date)::int AS year, COUNT(*) AS orders
FROM orders
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM order_date)::int AS year, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** EXTRACT pulls the year; ::int casts; GROUP BY 1 = first selected column.

**Alternative solution:** `SELECT DATE_PART('year', order_date) ...`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q45. Count orders per month for 2025 (month number and count).

**Business problem:** Monthly order count 2025.

**Expected output:**
```text
 month | orders 
-------+--------
     1 |    329
     2 |    302
     3 |    345
     4 |    378
     5 |    386
     6 |    335
     7 |    368
     8 |    379
     9 |    436
    10 |    509
    11 |    511
    12 |    498
(12 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(MONTH FROM order_date)::int AS month, COUNT(*) AS orders
FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(MONTH FROM order_date)::int AS month, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'` | Filters individual rows before any grouping. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Filter to a year, group by month.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q46. Which 5 dates had the most orders? Show date and count.

**Business problem:** Busy days.

**Expected output:**
```text
 order_date | orders 
------------+--------
 2025-10-10 |     27
 2024-09-24 |     26
 2025-12-16 |     26
 2025-10-04 |     25
 2025-11-10 |     25
(5 rows)
```

**Correct SQL:**
```sql
SELECT order_date, COUNT(*) AS orders
FROM orders
GROUP BY order_date
ORDER BY orders DESC, order_date
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT order_date, COUNT(*) AS orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY order_date` | Collapses rows into one row per group. |
| `ORDER BY orders DESC, order_date` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Group by date, sort descending.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q47. What is the total quantity sold across all sales lines?

**Business problem:** Quantity check.

**Expected output:**
```text
 units_sold 
------------
      26530
(1 row)
```

**Correct SQL:**
```sql
SELECT SUM(quantity) AS units_sold
FROM sales;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT SUM(quantity) AS units_sold` | Chooses the columns/expressions to return. |
| `FROM sales;` | Names the source table(s) or subquery. |

**Why it works:** Simple SUM.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q48. Count sale lines by discount percentage.

**Business problem:** Discount analysis.

**Expected output:**
```text
 discount_pct | lines 
--------------+-------
            0 |  8134
            5 |  4138
           10 |  4416
           15 |  3263
           20 |  2130
(5 rows)
```

**Correct SQL:**
```sql
SELECT discount_pct, COUNT(*) AS lines
FROM sales
GROUP BY discount_pct
ORDER BY discount_pct;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT discount_pct, COUNT(*) AS lines` | Chooses the columns/expressions to return. |
| `FROM sales` | Names the source table(s) or subquery. |
| `GROUP BY discount_pct` | Collapses rows into one row per group. |
| `ORDER BY discount_pct;` | Sorts the result. |

**Why it works:** Distribution of a numeric code.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q49. Count lines with discount of at least 15 percent.

**Business problem:** High discount lines.

**Expected output:**
```text
 high_discount_lines 
---------------------
                5393
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS high_discount_lines
FROM sales
WHERE discount_pct >= 15;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS high_discount_lines` | Chooses the columns/expressions to return. |
| `FROM sales` | Names the source table(s) or subquery. |
| `WHERE discount_pct >= 15;` | Filters individual rows before any grouping. |

**Why it works:** Filter then count.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q50. Show the first 5 sale lines with line revenue = quantity x unit_price x (1 - discount/100).

**Business problem:** Revenue arithmetic.

**Expected output:**
```text
 sale_id | quantity | unit_price | discount_pct | line_revenue 
---------+----------+------------+--------------+--------------
       1 |        1 |    8909.00 |            0 |      8909.00
       2 |        1 |     499.00 |            5 |       474.05
       3 |        1 |    2839.00 |            0 |      2839.00
       4 |        1 |    1159.00 |           10 |      1043.10
       5 |        1 |    4769.00 |           10 |      4292.10
(5 rows)
```

**Correct SQL:**
```sql
SELECT sale_id, quantity, unit_price, discount_pct,
       ROUND(quantity * unit_price * (1 - discount_pct / 100.0), 2) AS line_revenue
FROM sales
ORDER BY sale_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT sale_id, quantity, unit_price, discount_pct,` | Chooses the columns/expressions to return. |
| `ROUND(quantity * unit_price * (1 - discount_pct / 100.0), 2) AS line_revenue` | Continues the clause above (another expression/column, often with an alias). |
| `FROM sales` | Names the source table(s) or subquery. |
| `ORDER BY sale_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Dividing by 100.0 (decimal) avoids integer division.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q51. Compute total revenue from all sale lines (before removing cancelled orders).

**Business problem:** Total revenue.

**Expected output:**
```text
 gross_revenue 
---------------
   54049247.45
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(SUM(quantity * unit_price * (1 - discount_pct / 100.0)), 2) AS gross_revenue
FROM sales;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(SUM(quantity * unit_price * (1 - discount_pct / 100.0)), 2) AS gross_revenue` | Chooses the columns/expressions to return. |
| `FROM sales;` | Names the source table(s) or subquery. |

**Why it works:** SUM of an expression.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q52. How many customers signed up in each year?

**Business problem:** Customer sign-ups.

**Expected output:**
```text
 year | customers 
------+-----------
 2022 |       334
 2023 |       769
 2024 |       629
 2025 |       268
(4 rows)
```

**Correct SQL:**
```sql
SELECT EXTRACT(YEAR FROM signup_date)::int AS year, COUNT(*) AS customers
FROM customers
GROUP BY 1
ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT EXTRACT(YEAR FROM signup_date)::int AS year, COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `GROUP BY 1` | Collapses rows into one row per group. |
| `ORDER BY 1;` | Sorts the result. |

**Why it works:** Year extraction.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q53. Count customers by acquisition channel, largest first.

**Business problem:** Acquisition mix.

**Expected output:**
```text
 acquisition_channel | customers 
---------------------+-----------
 Organic Search      |       535
 Paid Search         |       429
 Social Media        |       379
 Referral            |       269
 Email               |       208
 Offline Store       |       180
(6 rows)
```

**Correct SQL:**
```sql
SELECT acquisition_channel, COUNT(*) AS customers
FROM customers
GROUP BY acquisition_channel
ORDER BY customers DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT acquisition_channel, COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `GROUP BY acquisition_channel` | Collapses rows into one row per group. |
| `ORDER BY customers DESC;` | Sorts the result. |

**Why it works:** Group count.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q54. How many customers have an email ending with '@mail.example'?

**Business problem:** Email domain check.

**Expected output:**
```text
 emails 
--------
   1868
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS emails
FROM customers
WHERE email LIKE '%@mail.example';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS emails` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE email LIKE '%@mail.example';` | Filters individual rows before any grouping. |

**Why it works:** Wildcard at the start.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q55. List customers whose last name is 'Sharma' or 'Verma' (id, first, last), first 6 by id.

**Business problem:** Name search.

**Expected output:**
```text
 customer_id | first_name | last_name 
-------------+------------+-----------
          14 | Riya       | Verma
         102 | Farhan     | Sharma
         106 | Arjun      | Verma
         120 | Harpreet   | Sharma
         153 | Isha       | Sharma
         168 | Imran      | Verma
(6 rows)
```

**Correct SQL:**
```sql
SELECT customer_id, first_name, last_name
FROM customers
WHERE last_name IN ('Sharma', 'Verma')
ORDER BY customer_id
LIMIT 6;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT customer_id, first_name, last_name` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE last_name IN ('Sharma', 'Verma')` | Filters individual rows before any grouping. |
| `ORDER BY customer_id` | Sorts the result. |
| `LIMIT 6;` | Keeps only the first N rows. |

**Why it works:** IN with strings.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q56. Count Premium customers from the South region.

**Business problem:** Combining filters.

**Expected output:**
```text
 premium_south 
---------------
           145
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS premium_south
FROM customers
WHERE segment = 'Premium' AND region = 'South';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS premium_south` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE segment = 'Premium' AND region = 'South';` | Filters individual rows before any grouping. |

**Why it works:** AND requires both.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q57. Count customers who are Premium OR come from Referral, but only in the North region.

**Business problem:** OR with brackets.

**Expected output:**
```text
 customers 
-----------
       151
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS customers
FROM customers
WHERE region = 'North'
  AND (segment = 'Premium' OR acquisition_channel = 'Referral');
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS customers` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE region = 'North'` | Filters individual rows before any grouping. |
| `AND (segment = 'Premium' OR acquisition_channel = 'Referral');` | Adds a further condition. |

**Why it works:** Parentheses control the order of AND/OR.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q58. List distinct categories except Electronics.

**Business problem:** Exclude a category.

**Expected output:**
```text
      category      
--------------------
 Beauty
 Books & Stationery
 Fashion
 Home & Kitchen
 Sports
(5 rows)
```

**Correct SQL:**
```sql
SELECT DISTINCT category
FROM products
WHERE category <> 'Electronics'
ORDER BY category;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT category` | Chooses the output columns and removes duplicate rows. |
| `FROM products` | Names the source table(s) or subquery. |
| `WHERE category <> 'Electronics'` | Filters individual rows before any grouping. |
| `ORDER BY category;` | Sorts the result. |

**Why it works:** <> means not equal.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q59. Count orders whose status is neither Delivered nor Shipped.

**Business problem:** NOT IN.

**Expected output:**
```text
 other_orders 
--------------
         1209
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS other_orders
FROM orders
WHERE status NOT IN ('Delivered', 'Shipped');
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS other_orders` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `WHERE status NOT IN ('Delivered', 'Shipped');` | Filters individual rows before any grouping. |

**Why it works:** NOT IN excludes a list; beware NULLs in the list.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q60. Show employee_id and manager_id, replacing a missing manager with 0, for the first 3 employees.

**Business problem:** COALESCE basics.

**Expected output:**
```text
 employee_id | manager_id 
-------------+------------
           1 |          0
           2 |          1
           3 |          1
(3 rows)
```

**Correct SQL:**
```sql
SELECT employee_id, COALESCE(manager_id, 0) AS manager_id
FROM employees
ORDER BY employee_id
LIMIT 3;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT employee_id, COALESCE(manager_id, 0) AS manager_id` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `ORDER BY employee_id` | Sorts the result. |
| `LIMIT 3;` | Keeps only the first N rows. |

**Why it works:** COALESCE returns the first non-NULL value.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q61. Show the first 5 customers' full names in upper case as 'LAST, First'.

**Business problem:** Text functions.

**Expected output:**
```text
    full_name    
-----------------
 MALHOTRA, Riya
 CHAUHAN, Vihaan
 CHAUHAN, Isha
 DESAI, Saanvi
 ANSARI, Saanvi
(5 rows)
```

**Correct SQL:**
```sql
SELECT UPPER(last_name) || ', ' || first_name AS full_name
FROM customers
ORDER BY customer_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT UPPER(last_name) \|\| ', ' \|\| first_name AS full_name` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `ORDER BY customer_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** || concatenates text; UPPER changes case.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q62. Find the longest product name length.

**Business problem:** String length.

**Expected output:**
```text
 longest_name 
--------------
           28
(1 row)
```

**Correct SQL:**
```sql
SELECT MAX(LENGTH(product_name)) AS longest_name
FROM products;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT MAX(LENGTH(product_name)) AS longest_name` | Chooses the columns/expressions to return. |
| `FROM products;` | Names the source table(s) or subquery. |

**Why it works:** Functions can be nested inside aggregates.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q63. What is the average discount percent on sale lines (2 decimals)?

**Business problem:** Rounding.

**Expected output:**
```text
 avg_discount 
--------------
         7.08
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(AVG(discount_pct), 2) AS avg_discount
FROM sales;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(AVG(discount_pct), 2) AS avg_discount` | Chooses the columns/expressions to return. |
| `FROM sales;` | Names the source table(s) or subquery. |

**Why it works:** AVG of an integer column returns a decimal.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q64. What is the date of the most recent order?

**Business problem:** Latest order.

**Expected output:**
```text
 last_order_date 
-----------------
 2025-12-31
(1 row)
```

**Correct SQL:**
```sql
SELECT MAX(order_date) AS last_order_date
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT MAX(order_date) AS last_order_date` | Chooses the columns/expressions to return. |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** MAX works on dates.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q65. When did the first customer sign up?

**Business problem:** Earliest customer.

**Expected output:**
```text
 first_signup 
--------------
 2022-07-03
(1 row)
```

**Correct SQL:**
```sql
SELECT MIN(signup_date) AS first_signup
FROM customers;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT MIN(signup_date) AS first_signup` | Chooses the columns/expressions to return. |
| `FROM customers;` | Names the source table(s) or subquery. |

**Why it works:** MIN on dates.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q66. Show the number of rows in each of: customers, orders, sales (one row, three columns).

**Business problem:** Row counts.

**Expected output:**
```text
 customers | orders | sales_lines 
-----------+--------+-------------
      2000 |  12000 |       22081
(1 row)
```

**Correct SQL:**
```sql
SELECT (SELECT COUNT(*) FROM customers) AS customers,
       (SELECT COUNT(*) FROM orders)    AS orders,
       (SELECT COUNT(*) FROM sales)     AS sales_lines;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT (SELECT COUNT(*) FROM customers) AS customers,` | Chooses the columns/expressions to return. |
| `(SELECT COUNT(*) FROM orders)    AS orders,` | Continues the clause above (another expression/column, often with an alias). |
| `(SELECT COUNT(*) FROM sales)     AS sales_lines;` | Continues the clause above (another expression/column, often with an alias). |

**Why it works:** Scalar subqueries return one value each.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q67. List the first 5 orders with the customer's first name and city.

**Business problem:** Simple join.

**Expected output:**
```text
 order_id | first_name |  city   
----------+------------+---------
     1001 | Karan      | Chennai
     1002 | Varun      | Delhi
     1003 | Isha       | Surat
     1004 | Ishaan     | Delhi
     1005 | Diya       | Jaipur
(5 rows)
```

**Correct SQL:**
```sql
SELECT o.order_id, c.first_name, c.city
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
ORDER BY o.order_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT o.order_id, c.first_name, c.city` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `JOIN customers c ON c.customer_id = o.customer_id` | Adds another table, matching rows on the key. |
| `ORDER BY o.order_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** JOIN links rows by the key; table aliases keep the SQL short.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q68. List the first 5 Returned orders with customer first and last name.

**Business problem:** Join with filter.

**Expected output:**
```text
 order_id | first_name | last_name 
----------+------------+-----------
     1004 | Ishaan     | Pillai
     1007 | Vikram     | Bhatia
     1008 | Isha       | Verma
     1020 | Lakshmi    | Banerjee
     1092 | Imran      | Verma
(5 rows)
```

**Correct SQL:**
```sql
SELECT o.order_id, c.first_name, c.last_name
FROM orders o
JOIN customers c USING (customer_id)
WHERE o.status = 'Returned'
ORDER BY o.order_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT o.order_id, c.first_name, c.last_name` | Chooses the columns/expressions to return. |
| `FROM orders o` | Names the source table(s) or subquery. |
| `JOIN customers c USING (customer_id)` | Adds another table, matching rows on the key. |
| `WHERE o.status = 'Returned'` | Filters individual rows before any grouping. |
| `ORDER BY o.order_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** USING is a shortcut when column names match.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q69. List 5 employees with their department name (by employee_id).

**Business problem:** Employees and departments.

**Expected output:**
```text
 employee_id | first_name | department_name 
-------------+------------+-----------------
           1 | Arjun      | Sales
           2 | Riya       | Sales
           3 | Saanvi     | Sales
           4 | Manish     | Sales
           5 | Gurpreet   | Sales
(5 rows)
```

**Correct SQL:**
```sql
SELECT e.employee_id, e.first_name, d.department_name
FROM employees e
JOIN departments d ON d.department_id = e.department_id
ORDER BY e.employee_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT e.employee_id, e.first_name, d.department_name` | Chooses the columns/expressions to return. |
| `FROM employees e` | Names the source table(s) or subquery. |
| `JOIN departments d ON d.department_id = e.department_id` | Adds another table, matching rows on the key. |
| `ORDER BY e.employee_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** Join to a lookup table.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q70. Headcount per department name.

**Business problem:** Headcount by department.

**Expected output:**
```text
 department_name  | headcount 
------------------+-----------
 Engineering      |        70
 Sales            |        60
 Operations       |        50
 Customer Support |        40
 Marketing        |        30
 Finance          |        22
 Human Resources  |        14
 Data & Analytics |        14
(8 rows)
```

**Correct SQL:**
```sql
SELECT d.department_name, COUNT(*) AS headcount
FROM employees e
JOIN departments d USING (department_id)
GROUP BY d.department_name
ORDER BY headcount DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT d.department_name, COUNT(*) AS headcount` | Chooses the columns/expressions to return. |
| `FROM employees e` | Names the source table(s) or subquery. |
| `JOIN departments d USING (department_id)` | Adds another table, matching rows on the key. |
| `GROUP BY d.department_name` | Collapses rows into one row per group. |
| `ORDER BY headcount DESC;` | Sorts the result. |

**Why it works:** Join then group.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q71. How many sale lines does each category have?

**Business problem:** Products and lines.

**Expected output:**
```text
      category      | sale_lines 
--------------------+------------
 Fashion            |       6483
 Electronics        |       4890
 Home & Kitchen     |       4611
 Beauty             |       2242
 Books & Stationery |       2021
 Sports             |       1834
(6 rows)
```

**Correct SQL:**
```sql
SELECT p.category, COUNT(*) AS sale_lines
FROM sales s
JOIN products p USING (product_id)
GROUP BY p.category
ORDER BY sale_lines DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT p.category, COUNT(*) AS sale_lines` | Chooses the columns/expressions to return. |
| `FROM sales s` | Names the source table(s) or subquery. |
| `JOIN products p USING (product_id)` | Adds another table, matching rows on the key. |
| `GROUP BY p.category` | Collapses rows into one row per group. |
| `ORDER BY sale_lines DESC;` | Sorts the result. |

**Why it works:** Join facts to dimension and group.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q72. Count of successful payments by order channel.

**Business problem:** Payments and orders.

**Expected output:**
```text
   channel   | payments 
-------------+----------
 Mobile App  |     3727
 Website     |     3215
 Marketplace |     2176
 Store       |     1673
(4 rows)
```

**Correct SQL:**
```sql
SELECT o.channel, COUNT(*) AS payments
FROM payments p
JOIN orders o USING (order_id)
WHERE p.status = 'Success'
GROUP BY o.channel
ORDER BY payments DESC;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT o.channel, COUNT(*) AS payments` | Chooses the columns/expressions to return. |
| `FROM payments p` | Names the source table(s) or subquery. |
| `JOIN orders o USING (order_id)` | Adds another table, matching rows on the key. |
| `WHERE p.status = 'Success'` | Filters individual rows before any grouping. |
| `GROUP BY o.channel` | Collapses rows into one row per group. |
| `ORDER BY payments DESC;` | Sorts the result. |

**Why it works:** Filter on one table, group on another.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q73. Create a table `wishlist` (wishlist_id serial primary key, customer_id integer references customers, product_id integer references products, added_on date default current_date), insert 2 rows and show them.

**Business problem:** Create a table.

**Expected output:**
```text
 wishlist_id | customer_id | product_id 
-------------+-------------+------------
           1 |           1 |         10
           2 |           2 |         20
(2 rows)
```

**Correct SQL:**
```sql
CREATE TABLE wishlist (
  wishlist_id SERIAL PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(customer_id),
  product_id  INTEGER REFERENCES products(product_id),
  added_on    DATE DEFAULT CURRENT_DATE
);
INSERT INTO wishlist (customer_id, product_id) VALUES (1, 10), (2, 20);
SELECT wishlist_id, customer_id, product_id FROM wishlist ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TABLE wishlist (` | Creates a database object. |
| `wishlist_id SERIAL PRIMARY KEY,` | Continues the statement above. |
| `customer_id INTEGER REFERENCES customers(customer_id),` | Continues the clause above (another expression/column, often with an alias). |
| `product_id  INTEGER REFERENCES products(product_id),` | Continues the clause above (another expression/column, often with an alias). |
| `added_on    DATE DEFAULT CURRENT_DATE` | Continues the statement above. |
| `);` | Continues the statement above. |
| `INSERT INTO wishlist (customer_id, product_id) VALUES (1, 10), (2, 20);` | Adds rows. |
| `SELECT wishlist_id, customer_id, product_id FROM wishlist ORDER BY 1;` | Chooses the columns/expressions to return. |

**Why it works:** CREATE defines structure with keys; INSERT adds rows; defaults fill omitted columns.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q74. In a transaction, raise the price of product 1 by 10 percent and show old vs new using a temp copy.

**Business problem:** Update rows.

**Expected output:**
```text
 old_price | new_price 
-----------+-----------
   1159.00 |   1274.90
(1 row)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE p_copy AS SELECT product_id, unit_price FROM products WHERE product_id = 1;
UPDATE products SET unit_price = ROUND(unit_price * 1.10, 2) WHERE product_id = 1;
SELECT c.unit_price AS old_price, p.unit_price AS new_price
FROM products p JOIN p_copy c USING (product_id);
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE p_copy AS SELECT product_id, unit_price FROM products WHERE product_id = 1;` | Creates a database object. |
| `UPDATE products SET unit_price = ROUND(unit_price * 1.10, 2) WHERE product_id = 1;` | Changes existing rows. |
| `SELECT c.unit_price AS old_price, p.unit_price AS new_price` | Chooses the columns/expressions to return. |
| `FROM products p JOIN p_copy c USING (product_id);` | Names the source table(s) or subquery. |

**Why it works:** Always include WHERE with UPDATE; wrap in a transaction so you can ROLLBACK.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q75. Create a copy of 5 customers, delete those from Pune, and show the remaining count.

**Business problem:** Delete rows.

**Expected output:**
```text
 remaining 
-----------
        39
(1 row)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE c5 AS SELECT * FROM customers WHERE customer_id <= 40;
DELETE FROM c5 WHERE city = 'Pune';
SELECT COUNT(*) AS remaining FROM c5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE c5 AS SELECT * FROM customers WHERE customer_id <= 40;` | Creates a database object. |
| `DELETE FROM c5 WHERE city = 'Pune';` | Removes rows. |
| `SELECT COUNT(*) AS remaining FROM c5;` | Chooses the columns/expressions to return. |

**Why it works:** DELETE removes rows that match WHERE; without WHERE it removes all rows.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q76. Add a column `loyalty_tier` to a temp copy of customers, set it to 'Gold' for Premium segment and 'Standard' otherwise, show counts.

**Business problem:** Alter table.

**Expected output:**
```text
 loyalty_tier | count 
--------------+-------
 Gold         |   435
 Standard     |  1565
(2 rows)
```

**Correct SQL:**
```sql
CREATE TEMP TABLE cc AS SELECT * FROM customers;
ALTER TABLE cc ADD COLUMN loyalty_tier VARCHAR(10);
UPDATE cc SET loyalty_tier = CASE WHEN segment = 'Premium' THEN 'Gold' ELSE 'Standard' END;
SELECT loyalty_tier, COUNT(*) FROM cc GROUP BY loyalty_tier ORDER BY 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TEMP TABLE cc AS SELECT * FROM customers;` | Creates a database object. |
| `ALTER TABLE cc ADD COLUMN loyalty_tier VARCHAR(10);` | Changes a table's structure. |
| `UPDATE cc SET loyalty_tier = CASE WHEN segment = 'Premium' THEN 'Gold' ELSE 'Standard' END;` | Changes existing rows. |
| `SELECT loyalty_tier, COUNT(*) FROM cc GROUP BY loyalty_tier ORDER BY 1;` | Chooses the columns/expressions to return. |

**Why it works:** ALTER changes structure; CASE inside UPDATE sets values by rule.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q77. Show that the CHECK constraint on products rejects a negative price. (Use a DO block that catches the error.)

**Business problem:** Constraint demo.

**Expected output:**
```text
 rows_with_id_9999 
-------------------
                 0
(1 row)
```

**Correct SQL:**
```sql
DO $$
BEGIN
  INSERT INTO products (product_id, product_name, category, subcategory, brand, unit_cost, unit_price)
  VALUES (9999, 'Bad', 'Test', 'Test', 'Test', 10, -5);
EXCEPTION WHEN check_violation THEN
  RAISE NOTICE 'Rejected by CHECK constraint';
END $$;
SELECT COUNT(*) AS rows_with_id_9999 FROM products WHERE product_id = 9999;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `DO $$` | Runs an anonymous procedural block. |
| `BEGIN` | Continues the statement above. |
| `INSERT INTO products (product_id, product_name, category, subcategory, brand, unit_cost, unit_price)` | Adds rows. |
| `VALUES (9999, 'Bad', 'Test', 'Test', 'Test', 10, -5);` | Continues the clause above (another expression/column, often with an alias). |
| `EXCEPTION WHEN check_violation THEN` | Keeps rows of the first result not in the second. |
| `RAISE NOTICE 'Rejected by CHECK constraint';` | Continues the statement above. |
| `END $$;` | Continues the statement above. |
| `SELECT COUNT(*) AS rows_with_id_9999 FROM products WHERE product_id = 9999;` | Chooses the columns/expressions to return. |

**Why it works:** Constraints protect data quality at the database level.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q78. Create then drop a scratch table and verify it is gone.

**Business problem:** Drop table.

**Expected output:**
```text
 is_gone 
---------
 t
(1 row)
```

**Correct SQL:**
```sql
CREATE TABLE scratch_demo (id INT);
DROP TABLE scratch_demo;
SELECT to_regclass('shop.scratch_demo') IS NULL AS is_gone;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `CREATE TABLE scratch_demo (id INT);` | Creates a database object. |
| `DROP TABLE scratch_demo;` | Deletes an object permanently. |
| `SELECT to_regclass('shop.scratch_demo') IS NULL AS is_gone;` | Chooses the columns/expressions to return. |

**Why it works:** DROP removes the table permanently; always double-check the name.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q79. Show the data type of every column in the orders table.

**Business problem:** Data types.

**Expected output:**
```text
  column_name  |     data_type     
---------------+-------------------
 order_id      | integer
 customer_id   | integer
 order_date    | date
 channel       | character varying
 employee_id   | integer
 ship_date     | date
 status        | character varying
 shipping_cost | numeric
(8 rows)
```

**Correct SQL:**
```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'shop' AND table_name = 'orders'
ORDER BY ordinal_position;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT column_name, data_type` | Chooses the columns/expressions to return. |
| `FROM information_schema.columns` | Names the source table(s) or subquery. |
| `WHERE table_schema = 'shop' AND table_name = 'orders'` | Filters individual rows before any grouping. |
| `ORDER BY ordinal_position;` | Sorts the result. |

**Why it works:** information_schema describes the database itself.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q80. List the primary key column of each table in schema shop.

**Business problem:** Keys.

**Expected output:**
```text
 table_name  |  column_name  
-------------+---------------
 customers   | customer_id
 departments | department_id
 employees   | employee_id
 inventory   | inventory_id
 orders      | order_id
 payments    | payment_id
 products    | product_id
 sales       | sale_id
(8 rows)
```

**Correct SQL:**
```sql
SELECT tc.table_name, kcu.column_name
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu USING (constraint_name, table_schema, table_name)
WHERE tc.constraint_type = 'PRIMARY KEY' AND tc.table_schema = 'shop'
ORDER BY tc.table_name;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT tc.table_name, kcu.column_name` | Chooses the columns/expressions to return. |
| `FROM information_schema.table_constraints tc` | Names the source table(s) or subquery. |
| `JOIN information_schema.key_column_usage kcu USING (constraint_name, table_schema, table_name)` | Adds another table, matching rows on the key. |
| `WHERE tc.constraint_type = 'PRIMARY KEY' AND tc.table_schema = 'shop'` | Filters individual rows before any grouping. |
| `ORDER BY tc.table_name;` | Sorts the result. |

**Why it works:** Metadata queries help you learn an unfamiliar database.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q81. Which tables reference customers via a foreign key?

**Business problem:** Foreign keys.

**Expected output:**
```text
 referencing_table 
-------------------
 orders
(1 row)
```

**Correct SQL:**
```sql
SELECT DISTINCT tc.table_name AS referencing_table
FROM information_schema.table_constraints tc
JOIN information_schema.constraint_column_usage ccu USING (constraint_name, table_schema)
WHERE tc.constraint_type = 'FOREIGN KEY' AND ccu.table_name = 'customers' AND tc.table_schema = 'shop';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DISTINCT tc.table_name AS referencing_table` | Chooses the output columns and removes duplicate rows. |
| `FROM information_schema.table_constraints tc` | Names the source table(s) or subquery. |
| `JOIN information_schema.constraint_column_usage ccu USING (constraint_name, table_schema)` | Adds another table, matching rows on the key. |
| `WHERE tc.constraint_type = 'FOREIGN KEY' AND ccu.table_name = 'customers' AND tc.table_schema = 'shop';` | Filters individual rows before any grouping. |

**Why it works:** Foreign keys define relationships (orders -> customers).

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q82. List the first 5 orders by ship_date ascending, NULLs last, then by order_id.

**Business problem:** Sorting NULLs.

**Expected output:**
```text
 order_id | ship_date  
----------+------------
     1004 | 2023-01-03
     1010 | 2023-01-04
     1001 | 2023-01-05
     1011 | 2023-01-05
     1013 | 2023-01-05
(5 rows)
```

**Correct SQL:**
```sql
SELECT order_id, ship_date
FROM orders
ORDER BY ship_date ASC NULLS LAST, order_id
LIMIT 5;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT order_id, ship_date` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `ORDER BY ship_date ASC NULLS LAST, order_id` | Sorts the result. |
| `LIMIT 5;` | Keeps only the first N rows. |

**Why it works:** PostgreSQL lets you control NULL position.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q83. How many distinct (region, segment) combinations exist among customers?

**Business problem:** Distinct combos.

**Expected output:**
```text
 combos 
--------
     15
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS combos
FROM (SELECT DISTINCT region, segment FROM customers) t;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS combos` | Chooses the columns/expressions to return. |
| `FROM (SELECT DISTINCT region, segment FROM customers) t;` | Names the source table(s) or subquery. |

**Why it works:** DISTINCT works on all selected columns together.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q84. How many distinct customers have ever placed an order?

**Business problem:** Distinct count.

**Expected output:**
```text
 ordering_customers 
--------------------
               1476
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(DISTINCT customer_id) AS ordering_customers
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(DISTINCT customer_id) AS ordering_customers` | Chooses the columns/expressions to return. |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** COUNT(DISTINCT) counts unique values.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q85. In one query count Delivered, Cancelled and Returned orders as three columns.

**Business problem:** Conditional count.

**Expected output:**
```text
 delivered | cancelled | returned 
-----------+-----------+----------
     10665 |       599 |      610
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) FILTER (WHERE status = 'Delivered') AS delivered,
       COUNT(*) FILTER (WHERE status = 'Cancelled') AS cancelled,
       COUNT(*) FILTER (WHERE status = 'Returned')  AS returned
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) FILTER (WHERE status = 'Delivered') AS delivered,` | Chooses the columns/expressions to return. |
| `COUNT(*) FILTER (WHERE status = 'Cancelled') AS cancelled,` | Continues the clause above (another expression/column, often with an alias). |
| `COUNT(*) FILTER (WHERE status = 'Returned')  AS returned` | Continues the clause above (another expression/column, often with an alias). |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** FILTER is PostgreSQL's tidy conditional aggregate.

**Alternative solution:** `SUM(CASE WHEN status='Delivered' THEN 1 ELSE 0 END)`

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q86. What percent of orders were cancelled (1 decimal)?

**Business problem:** Percent of total.

**Expected output:**
```text
 cancelled_pct 
---------------
           5.0
(1 row)
```

**Correct SQL:**
```sql
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Cancelled') / COUNT(*), 1) AS cancelled_pct
FROM orders;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Cancelled') / COUNT(*), 1) AS cancelled_pct` | Chooses the columns/expressions to return. |
| `FROM orders;` | Names the source table(s) or subquery. |

**Why it works:** Use 100.0 to avoid integer division.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q87. Show the first and last order date per channel.

**Business problem:** Min and max dates.

**Expected output:**
```text
   channel   | first_order | last_order 
-------------+-------------+------------
 Marketplace | 2023-01-01  | 2025-12-31
 Mobile App  | 2023-01-01  | 2025-12-31
 Store       | 2023-01-01  | 2025-12-31
 Website     | 2023-01-01  | 2025-12-31
(4 rows)
```

**Correct SQL:**
```sql
SELECT channel, MIN(order_date) AS first_order, MAX(order_date) AS last_order
FROM orders
GROUP BY channel
ORDER BY channel;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT channel, MIN(order_date) AS first_order, MAX(order_date) AS last_order` | Chooses the columns/expressions to return. |
| `FROM orders` | Names the source table(s) or subquery. |
| `GROUP BY channel` | Collapses rows into one row per group. |
| `ORDER BY channel;` | Sorts the result. |

**Why it works:** Multiple aggregates per group.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q88. How many days has employee 1 worked until 2025-12-31?

**Business problem:** Tenure.

**Expected output:**
```text
 days_employed 
---------------
          1371
(1 row)
```

**Correct SQL:**
```sql
SELECT DATE '2025-12-31' - hire_date AS days_employed
FROM employees
WHERE employee_id = 1;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT DATE '2025-12-31' - hire_date AS days_employed` | Chooses the columns/expressions to return. |
| `FROM employees` | Names the source table(s) or subquery. |
| `WHERE employee_id = 1;` | Filters individual rows before any grouping. |

**Why it works:** Date literal minus date column.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q89. How many customers were born before 1980?

**Business problem:** Age.

**Expected output:**
```text
 born_before_1980 
------------------
              731
(1 row)
```

**Correct SQL:**
```sql
SELECT COUNT(*) AS born_before_1980
FROM customers
WHERE birth_date < '1980-01-01';
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT COUNT(*) AS born_before_1980` | Chooses the columns/expressions to return. |
| `FROM customers` | Names the source table(s) or subquery. |
| `WHERE birth_date < '1980-01-01';` | Filters individual rows before any grouping. |

**Why it works:** NULL birth_dates are excluded automatically.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.

## Q90. Business summary: customers, orders, sale lines, products, employees in one row.

**Business problem:** Case study warm-up.

**Expected output:**
```text
 customers | orders | lines | products | employees 
-----------+--------+-------+----------+-----------
      2000 |  12000 | 22081 |      120 |       300
(1 row)
```

**Correct SQL:**
```sql
SELECT (SELECT COUNT(*) FROM customers) AS customers,
       (SELECT COUNT(*) FROM orders) AS orders,
       (SELECT COUNT(*) FROM sales) AS lines,
       (SELECT COUNT(*) FROM products) AS products,
       (SELECT COUNT(*) FROM employees) AS employees;
```

**Line-by-line explanation:**

| Line | Explanation |
|---|---|
| `SELECT (SELECT COUNT(*) FROM customers) AS customers,` | Chooses the columns/expressions to return. |
| `(SELECT COUNT(*) FROM orders) AS orders,` | Continues the clause above (another expression/column, often with an alias). |
| `(SELECT COUNT(*) FROM sales) AS lines,` | Continues the clause above (another expression/column, often with an alias). |
| `(SELECT COUNT(*) FROM products) AS products,` | Continues the clause above (another expression/column, often with an alias). |
| `(SELECT COUNT(*) FROM employees) AS employees;` | Continues the clause above (another expression/column, often with an alias). |

**Why it works:** A snapshot query for dashboards.

**Performance considerations:** Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.
