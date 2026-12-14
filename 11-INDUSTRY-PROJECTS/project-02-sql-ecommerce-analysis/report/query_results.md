# Query results (real output)

## Q01 Total revenue, orders, customers
```sql
SELECT ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, COUNT(DISTINCT o.order_id) orders, COUNT(DISTINCT o.customer_id) customers FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled';
```
```text
 revenue  | orders | customers 
----------+--------+-----------
 51584299 |  11401 |      1455
(1 row)
```

## Q02 Average order value
```sql
SELECT ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))/COUNT(DISTINCT o.order_id)) aov FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled';
```
```text
 aov  
------
 4525
(1 row)
```

## Q03 Monthly revenue
```sql
SELECT DATE_TRUNC('month',o.order_date)::date AS month, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 1 LIMIT 12;
```
```text
   month    | revenue 
------------+---------
 2023-01-01 |  982079
 2023-02-01 |  770267
 2023-03-01 |  975535
 2023-04-01 | 1063219
 2023-05-01 | 1139595
 2023-06-01 | 1062176
 2023-07-01 | 1115531
 2023-08-01 | 1315149
 2023-09-01 | 1130172
 2023-10-01 | 1212392
 2023-11-01 | 1788287
 2023-12-01 | 1318756
(12 rows)
```

## Q04 Yearly revenue and YoY
```sql
WITH y AS (SELECT EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) r FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT yr, ROUND(r) revenue, ROUND(100*(r-LAG(r) OVER (ORDER BY yr))/LAG(r) OVER (ORDER BY yr),1) yoy_pct FROM y ORDER BY yr;
```
```text
  yr  | revenue  | yoy_pct 
------+----------+---------
 2023 | 13873157 |        
 2024 | 16955676 |    22.2
 2025 | 20755466 |    22.4
(3 rows)
```

## Q05 Top 10 customers
```sql
SELECT c.customer_id, c.first_name||' '||c.last_name customer, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM orders o JOIN sales s USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1,2 ORDER BY revenue DESC, 1 LIMIT 10;
```
```text
 customer_id |    customer    | revenue 
-------------+----------------+---------
        1586 | Manish Sandhu  |  653199
        1480 | Vikram Reddy   |  535490
        1376 | Varun Sandhu   |  405252
          70 | Aditya Rao     |  379496
        1869 | Gurpreet Patel |  369533
        1169 | Sneha Joshi    |  366230
        1218 | Ananya Sharma  |  349257
          39 | Riya Iyer      |  340655
        1208 | Varun Bhatia   |  310284
         946 | Neha Verma     |  299963
(10 rows)
```

## Q06 Top 10 products
```sql
SELECT p.product_name, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, SUM(s.quantity) units FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY p.product_id,1 ORDER BY revenue DESC, 1 LIMIT 10;
```
```text
        product_name        | revenue | units 
----------------------------+---------+-------
 Zenix Headphones 022       | 2221844 |    55
 Pulsar Smart Watch 007     | 2040607 |    54
 Zenix Wireless Earbuds 026 | 1935288 |    77
 Voltix Smart Watch 027     | 1871989 |    83
 Voltix Headphones 006      | 1559050 |    59
 Zenix Smartphone 5G 013    | 1378078 |    85
 Voltix Fitness Band 003    | 1353348 |    87
 Zenix Feature Phone 009    | 1350263 |    96
 Zenix Power Bank 028       | 1254729 |    77
 Pulsar Fitness Band 019    | 1206705 |    88
(10 rows)
```

## Q07 Revenue by category
```sql
SELECT p.category, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))/SUM(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) OVER (),1) share_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;
```
```text
      category      | revenue  | share_pct 
--------------------+----------+-----------
 Electronics        | 28855114 |      55.9
 Home & Kitchen     |  8570373 |      16.6
 Fashion            |  7914250 |      15.3
 Sports             |  2524064 |       4.9
 Beauty             |  2458127 |       4.8
 Books & Stationery |  1262371 |       2.4
(6 rows)
```

## Q08 Revenue by customer region
```sql
SELECT c.region, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;
```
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

## Q09 Revenue by state (top 8)
```sql
SELECT c.state, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC LIMIT 8;
```
```text
    state    | revenue  
-------------+----------
 Maharashtra | 10105217
 Karnataka   |  6307858
 Gujarat     |  5367165
 Delhi       |  5318732
 Telangana   |  4606246
 Tamil Nadu  |  4174157
 West Bengal |  3198435
 Rajasthan   |  3087419
(8 rows)
```

## Q10 Revenue by channel
```sql
SELECT o.channel, COUNT(DISTINCT o.order_id) orders, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 3 DESC;
```
```text
   channel   | orders | revenue  
-------------+--------+----------
 Mobile App  |   3945 | 17881372
 Website     |   3393 | 15524404
 Marketplace |   2289 | 10509939
 Store       |   1774 |  7668583
(4 rows)
```

## Q11 Repeat customers
```sql
SELECT COUNT(*) FILTER (WHERE n>=2) repeat_customers, COUNT(*) buyers, ROUND(100.0*COUNT(*) FILTER (WHERE n>=2)/COUNT(*),1) repeat_pct FROM (SELECT customer_id, COUNT(*) n FROM orders WHERE status<>'Cancelled' GROUP BY 1) t;
```
```text
 repeat_customers | buyers | repeat_pct 
------------------+--------+------------
             1142 |   1455 |       78.5
(1 row)
```

## Q12 Orders per customer distribution
```sql
SELECT LEAST(n,6) orders_bucket, COUNT(*) customers FROM (SELECT customer_id, COUNT(*) n FROM orders WHERE status<>'Cancelled' GROUP BY 1) t GROUP BY 1 ORDER BY 1;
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

## Q13 Product profit and margin (top 8 by profit)
```sql
SELECT p.product_name, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)) profit, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)/SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)),1) margin_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY p.product_id,1 ORDER BY profit DESC LIMIT 8;
```
```text
        product_name        | profit | margin_pct 
----------------------------+--------+------------
 Threadly Palazzo Set 052   | 343226 |       54.2
 Threadly Polo T-Shirt 055  | 327750 |       55.3
 Pulsar Smart Watch 007     | 317100 |       15.5
 Stride Sandals 054         | 271677 |       51.7
 Zenix Wireless Earbuds 026 | 259503 |       13.4
 Zenix Power Bank 028       | 255468 |       20.4
 Zenix Feature Phone 009    | 249837 |       18.5
 CookPro Table Lamp 040     | 246218 |       40.6
(8 rows)
```

## Q14 Category margin
```sql
SELECT p.category, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)/SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)),1) margin_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;
```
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

## Q15 Return rate by category
```sql
SELECT p.category, ROUND(100.0*COUNT(*) FILTER (WHERE o.status='Returned')/COUNT(*),2) return_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;
```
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

## Q16 Cancellation rate by channel
```sql
SELECT channel, ROUND(100.0*COUNT(*) FILTER (WHERE status='Cancelled')/COUNT(*),2) cancel_pct FROM orders GROUP BY 1 ORDER BY 2 DESC;
```
```text
   channel   | cancel_pct 
-------------+------------
 Store       |       5.64
 Marketplace |       4.98
 Mobile App  |       4.89
 Website     |       4.77
(4 rows)
```

## Q17 Average discount by month (2025)
```sql
SELECT TO_CHAR(o.order_date,'YYYY-MM') AS month, ROUND(AVG(s.discount_pct),2) avg_discount FROM sales s JOIN orders o USING(order_id) WHERE o.order_date>='2025-01-01' GROUP BY 1 ORDER BY 1;
```
```text
  month  | avg_discount 
---------+--------------
 2025-01 |         5.92
 2025-02 |         5.61
 2025-03 |         5.23
 2025-04 |         5.49
 2025-05 |         5.68
 2025-06 |         5.35
 2025-07 |         5.38
 2025-08 |         6.12
 2025-09 |         5.43
 2025-10 |         9.90
 2025-11 |        10.05
 2025-12 |        10.54
(12 rows)
```

## Q18 Payment method mix (success only)
```sql
SELECT method, COUNT(*) payments, ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (),1) share_pct FROM payments WHERE status='Success' GROUP BY 1 ORDER BY 2 DESC;
```
```text
   method    | payments | share_pct 
-------------+----------+-----------
 UPI         |     4052 |      37.5
 Credit Card |     2127 |      19.7
 Debit Card  |     1676 |      15.5
 COD         |     1380 |      12.8
 Net Banking |      903 |       8.4
 Wallet      |      653 |       6.1
(6 rows)
```

## Q19 Average days to ship by channel
```sql
SELECT channel, ROUND(AVG(ship_date-order_date),2) avg_days FROM orders WHERE ship_date IS NOT NULL GROUP BY 1 ORDER BY 2;
```
```text
   channel   | avg_days 
-------------+----------
 Marketplace |     3.94
 Website     |     4.01
 Store       |     4.04
 Mobile App  |     4.05
(4 rows)
```

## Q20 New customers per year
```sql
SELECT EXTRACT(YEAR FROM signup_date)::int yr, COUNT(*) new_customers FROM customers GROUP BY 1 ORDER BY 1;
```
```text
  yr  | new_customers 
------+---------------
 2022 |           334
 2023 |           769
 2024 |           629
 2025 |           268
(4 rows)
```

## Q21 Customers who never ordered
```sql
SELECT COUNT(*) never_ordered FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.customer_id);
```
```text
 never_ordered 
---------------
           524
(1 row)
```

## Q22 Products never sold
```sql
SELECT COUNT(*) never_sold FROM products p WHERE NOT EXISTS (SELECT 1 FROM sales s WHERE s.product_id=p.product_id);
```
```text
 never_sold 
------------
          0
(1 row)
```

## Q23 Best category per region
```sql
SELECT DISTINCT ON (region) region, category, revenue FROM (SELECT c.region, p.category, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1,2) t ORDER BY region, revenue DESC;
```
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

## Q24 Top product per category (rank 1)
```sql
SELECT category, product_name, revenue FROM (SELECT p.category, p.product_name, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, ROW_NUMBER() OVER (PARTITION BY p.category ORDER BY SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) DESC) rn FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY p.category,p.product_id,p.product_name) t WHERE rn=1 ORDER BY category;
```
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

## Q25 Running revenue 2025 by month
```sql
WITH m AS (SELECT DATE_TRUNC('month',o.order_date)::date AS month, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) r FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT month, ROUND(r) revenue, ROUND(SUM(r) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) ytd FROM m WHERE month>='2025-01-01' ORDER BY 1;
```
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

## Q26 Customer value quartiles
```sql
WITH c AS (SELECT o.customer_id, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) spend FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT q, COUNT(*) customers, ROUND(AVG(spend)) avg_spend, ROUND(SUM(spend)) total FROM (SELECT spend, NTILE(4) OVER (ORDER BY spend DESC) q FROM c) t GROUP BY q ORDER BY q;
```
```text
 q | customers | avg_spend |  total   
---+-----------+-----------+----------
 1 |       364 |    101313 | 36877857
 2 |       364 |     28113 | 10233076
 3 |       364 |     10192 |  3709852
 4 |       363 |      2103 |   763513
(4 rows)
```

## Q27 Days between first and second order (avg)
```sql
WITH n AS (SELECT customer_id, order_date, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) rn FROM orders WHERE status<>'Cancelled') SELECT ROUND(AVG(b.order_date-a.order_date),1) avg_days FROM n a JOIN n b ON a.customer_id=b.customer_id AND a.rn=1 AND b.rn=2;
```
```text
 avg_days 
----------
    122.5
(1 row)
```

## Q28 Revenue by acquisition channel
```sql
SELECT c.acquisition_channel, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, COUNT(DISTINCT c.customer_id) customers FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;
```
```text
 acquisition_channel | revenue  | customers 
---------------------+----------+-----------
 Organic Search      | 13340068 |       388
 Paid Search         | 11801925 |       316
 Social Media        |  9749123 |       283
 Referral            |  7097402 |       187
 Email               |  5152310 |       148
 Offline Store       |  4443471 |       133
(6 rows)
```

## Q29 Revenue by customer segment
```sql
SELECT c.segment, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))/COUNT(DISTINCT c.customer_id)) per_customer FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;
```
```text
 segment | revenue  | per_customer 
---------+----------+--------------
 Regular | 23112915 |        30134
 Premium | 20897219 |        57096
 Budget  |  7574164 |        23522
(3 rows)
```

## Q30 Weekday pattern
```sql
SELECT TO_CHAR(order_date,'Dy') AS weekday, COUNT(*) orders FROM orders GROUP BY 1, EXTRACT(ISODOW FROM order_date) ORDER BY EXTRACT(ISODOW FROM order_date);
```
```text
 weekday | orders 
---------+--------
 Mon     |   1737
 Tue     |   1752
 Wed     |   1699
 Thu     |   1710
 Fri     |   1728
 Sat     |   1696
 Sun     |   1678
(7 rows)
```

## Q31 Low stock products (< 100 units)
```sql
SELECT COUNT(*) low_stock_products FROM (SELECT product_id FROM inventory GROUP BY 1 HAVING SUM(stock_qty)<100) t;
```
```text
 low_stock_products 
--------------------
                 27
(1 row)
```

## Q32 Sales rep ranking (top 5)
```sql
SELECT e.first_name||' '||e.last_name rep, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM orders o JOIN employees e USING(employee_id) JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY e.employee_id,1 ORDER BY 2 DESC, e.employee_id LIMIT 5;
```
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

## Q33 Cohort month-1 retention (2024 cohorts, average)
```sql
WITH f AS (SELECT customer_id, DATE_TRUNC('month',MIN(order_date))::date cohort FROM orders WHERE status<>'Cancelled' GROUP BY 1), a AS (SELECT DISTINCT customer_id, DATE_TRUNC('month',order_date)::date m FROM orders WHERE status<>'Cancelled') SELECT ROUND(100.0*COUNT(DISTINCT a.customer_id) FILTER (WHERE a.m=(f.cohort+INTERVAL '1 month')::date)/COUNT(DISTINCT f.customer_id),1) m1_retention_pct FROM f LEFT JOIN a USING(customer_id) WHERE f.cohort>='2024-01-01' AND f.cohort<'2025-01-01';
```
```text
 m1_retention_pct 
------------------
             22.0
(1 row)
```

## Q34 Executive summary by year
```sql
WITH y AS (SELECT EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) r, COUNT(DISTINCT o.order_id) n, COUNT(DISTINCT o.customer_id) c FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT yr, ROUND(r) revenue, n orders, c customers, ROUND(r/n) aov FROM y ORDER BY yr;
```
```text
  yr  | revenue  | orders | customers | aov  
------+----------+--------+-----------+------
 2023 | 13873157 |   3080 |       618 | 4504
 2024 | 16955676 |   3787 |       981 | 4477
 2025 | 20755466 |   4534 |      1195 | 4578
(3 rows)
```
