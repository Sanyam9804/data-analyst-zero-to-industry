# Case Study 1: Where did 2025 revenue growth come from?

**Brief:** The CEO says: 'Revenue grew in 2025. Is the growth healthy, and which levers drove it?' Use SQL to answer. Deliverable: a 5-bullet summary with numbers and one recommendation.

Database: ShopSphere (`SET search_path TO shop;`). Outputs below were produced by running the queries.

## Step 1 - Describe: revenue, orders, customers and AOV by year
```sql
WITH y AS (SELECT EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) revenue, COUNT(DISTINCT o.order_id) orders, COUNT(DISTINCT o.customer_id) customers
  FROM sales s JOIN orders o USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1)
SELECT yr, ROUND(revenue) revenue, orders, customers, ROUND(revenue/orders) aov, ROUND(100*(revenue-LAG(revenue) OVER (ORDER BY yr))/LAG(revenue) OVER (ORDER BY yr),1) yoy_pct FROM y ORDER BY yr;
```
```text
  yr  | revenue  | orders | customers | aov  | yoy_pct 
------+----------+--------+-----------+------+---------
 2023 | 13873157 |   3080 |       618 | 4504 |        
 2024 | 16955676 |   3787 |       981 | 4477 |    22.2
 2025 | 20755466 |   4534 |      1195 | 4578 |    22.4
(3 rows)
```

## Step 2 - Decompose: growth by channel
```sql
WITH r AS (SELECT o.channel, EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) rev FROM sales s JOIN orders o USING(order_id) WHERE o.status<>'Cancelled' AND o.order_date>='2024-01-01' GROUP BY 1,2)
SELECT channel, ROUND(MAX(rev) FILTER (WHERE yr=2024)) rev_2024, ROUND(MAX(rev) FILTER (WHERE yr=2025)) rev_2025, ROUND(100*(MAX(rev) FILTER (WHERE yr=2025)/MAX(rev) FILTER (WHERE yr=2024)-1),1) growth_pct FROM r GROUP BY channel ORDER BY growth_pct DESC;
```
```text
   channel   | rev_2024 | rev_2025 | growth_pct 
-------------+----------+----------+------------
 Mobile App  |  5642107 |  7141990 |       26.6
 Marketplace |  3386394 |  4211146 |       24.4
 Website     |  5219799 |  6260994 |       19.9
 Store       |  2707376 |  3141336 |       16.0
(4 rows)
```

## Step 3 - Decompose: growth by category
```sql
WITH r AS (SELECT p.category, EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) rev FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' AND o.order_date>='2024-01-01' GROUP BY 1,2)
SELECT category, ROUND(MAX(rev) FILTER (WHERE yr=2025)-MAX(rev) FILTER (WHERE yr=2024)) change, ROUND(100*(MAX(rev) FILTER (WHERE yr=2025)/MAX(rev) FILTER (WHERE yr=2024)-1),1) growth_pct FROM r GROUP BY category ORDER BY change DESC;
```
```text
      category      | change  | growth_pct 
--------------------+---------+------------
 Electronics        | 2473093 |       26.5
 Home & Kitchen     |  586570 |       20.7
 Fashion            |  483798 |       18.1
 Beauty             |  111830 |       13.4
 Sports             |   80096 |        9.4
 Books & Stationery |   64402 |       14.6
(6 rows)
```

## Step 4 - Quality of growth: discount depth and margin by year
```sql
SELECT EXTRACT(YEAR FROM o.order_date)::int yr, ROUND(AVG(s.discount_pct),2) avg_discount, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)/SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)),1) margin_pct
FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 1;
```
```text
  yr  | avg_discount | margin_pct 
------+--------------+------------
 2023 |         7.05 |       23.3
 2024 |         7.18 |       23.6
 2025 |         7.00 |       23.0
(3 rows)
```

## Step 5 - New vs existing customers in 2025
```sql
WITH f AS (SELECT customer_id, MIN(order_date) first_order FROM orders WHERE status<>'Cancelled' GROUP BY 1)
SELECT CASE WHEN f.first_order >= '2025-01-01' THEN 'New in 2025' ELSE 'Existing' END cust_type, COUNT(DISTINCT o.customer_id) customers, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue
FROM orders o JOIN f USING(customer_id) JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' AND o.order_date>='2025-01-01' GROUP BY 1 ORDER BY 1;
```
```text
  cust_type  | customers | revenue  
-------------+-----------+----------
 Existing    |       854 | 17039913
 New in 2025 |       341 |  3715553
(2 rows)
```

## Write-up guide
Template answer: (1) Revenue grew X% on Y% more orders while AOV changed Z%. (2) Electronics contributed the most rupees. (3) Margin moved by N points: check discounts. (4) A share of revenue came from customers acquired in 2025, the rest from existing customers. Recommendation: protect Electronics margin and invest in retention. Write your own with the actual numbers.
