# Case Study 2: Customer retention and repeat purchase

**Brief:** The CRM head asks: 'How loyal are our customers and who should we win back?' Deliverable: repeat rate, retention by cohort, a win-back list definition.

Database: ShopSphere (`SET search_path TO shop;`). Outputs below were produced by running the queries.

## Step 1 - Repeat purchase rate
```sql
WITH n AS (SELECT customer_id, COUNT(*) orders FROM orders WHERE status<>'Cancelled' GROUP BY 1)
SELECT COUNT(*) buyers, COUNT(*) FILTER (WHERE orders>=2) repeaters, ROUND(100.0*COUNT(*) FILTER (WHERE orders>=2)/COUNT(*),1) repeat_pct FROM n;
```
```text
 buyers | repeaters | repeat_pct 
--------+-----------+------------
   1455 |      1142 |       78.5
(1 row)
```

## Step 2 - Distribution of orders per customer
```sql
WITH n AS (SELECT customer_id, COUNT(*) orders FROM orders WHERE status<>'Cancelled' GROUP BY 1)
SELECT LEAST(orders,6) orders_bucket, COUNT(*) customers FROM n GROUP BY 1 ORDER BY 1;
```
```text
 orders_bucket | customers 
---------------+-----------
             1 |       313
             2 |       199
             3 |       153
             4 |       110
             5 |       104
             6 |       576
(6 rows)
```

## Step 3 - Annual retention 2024 -> 2025
```sql
WITH a AS (SELECT DISTINCT customer_id FROM orders WHERE status<>'Cancelled' AND order_date>='2024-01-01' AND order_date<'2025-01-01'), b AS (SELECT DISTINCT customer_id FROM orders WHERE status<>'Cancelled' AND order_date>='2025-01-01' AND order_date<'2026-01-01')
SELECT (SELECT COUNT(*) FROM a) customers_2024, (SELECT COUNT(*) FROM a JOIN b USING(customer_id)) retained, ROUND(100.0*(SELECT COUNT(*) FROM a JOIN b USING(customer_id))/(SELECT COUNT(*) FROM a),1) retention_pct;
```
```text
 customers_2024 | retained | retention_pct 
----------------+----------+---------------
            981 |      788 |          80.3
(1 row)
```

## Step 4 - Retention by segment
```sql
WITH a AS (SELECT DISTINCT customer_id FROM orders WHERE status<>'Cancelled' AND order_date>='2024-01-01' AND order_date<'2025-01-01'), b AS (SELECT DISTINCT customer_id FROM orders WHERE status<>'Cancelled' AND order_date>='2025-01-01' AND order_date<'2026-01-01')
SELECT c.segment, COUNT(*) base, COUNT(b.customer_id) retained, ROUND(100.0*COUNT(b.customer_id)/COUNT(*),1) retention_pct FROM a JOIN customers c USING(customer_id) LEFT JOIN b USING(customer_id) GROUP BY 1 ORDER BY 1;
```
```text
 segment | base | retained | retention_pct 
---------+------+----------+---------------
 Budget  |  195 |      146 |          74.9
 Premium |  257 |      222 |          86.4
 Regular |  529 |      420 |          79.4
(3 rows)
```

## Step 5 - Win-back list size: bought 2+ times, nothing in the last 180 days
```sql
WITH c AS (SELECT customer_id, COUNT(*) n, MAX(order_date) last_order FROM orders WHERE status<>'Cancelled' GROUP BY 1 HAVING COUNT(*)>=2)
SELECT COUNT(*) winback_candidates FROM c WHERE DATE '2025-12-31' - last_order > 180;
```
```text
 winback_candidates 
--------------------
                287
(1 row)
```

## Write-up guide
Template answer: report repeat rate, annual retention overall and by segment, and size the win-back list. Recommend a segment-specific campaign and define success (reactivation rate within 60 days).
