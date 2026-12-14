# Case Study 3: Stock-outs and overstock

**Brief:** Operations asks: 'Which products risk stock-outs and where are we overstocked?' Deliverable: a prioritised list with days of cover.

Database: ShopSphere (`SET search_path TO shop;`). Outputs below were produced by running the queries.

## Step 1 - Products below reorder level in any warehouse
```sql
SELECT COUNT(*) rows_below_reorder, COUNT(DISTINCT product_id) products FROM inventory WHERE stock_qty < reorder_level;
```
```text
 rows_below_reorder | products 
--------------------+----------
                 39 |       35
(1 row)
```

## Step 2 - Days of cover per product (2025 demand)
```sql
WITH d AS (SELECT s.product_id, SUM(s.quantity)/365.0 daily FROM sales s JOIN orders o USING(order_id) WHERE o.order_date>='2025-01-01' AND o.status<>'Cancelled' GROUP BY 1), st AS (SELECT product_id, SUM(stock_qty) stock FROM inventory GROUP BY 1)
SELECT p.product_name, st.stock, ROUND(d.daily,2) daily_units, ROUND(st.stock/d.daily,0) days_cover FROM d JOIN st USING(product_id) JOIN products p USING(product_id) ORDER BY days_cover LIMIT 8;
```
```text
        product_name        | stock | daily_units | days_cover 
----------------------------+-------+-------------+------------
 CookPro Photo Frame 048    |    15 |        0.52 |         29
 Urbano Electric Kettle 034 |    16 |        0.38 |         42
 Loomwear Polo T-Shirt 071  |    44 |        0.50 |         88
 Inkwell Ruled Notebook 116 |    33 |        0.33 |         99
 Pulsar Smartphone 5G 025   |    46 |        0.32 |        145
 Stride Sneakers 066        |    91 |        0.53 |        171
 Glowy Compact 077          |    48 |        0.27 |        175
 Urbane Kurta 072           |    79 |        0.45 |        177
(8 rows)
```

## Step 3 - Overstock: more than 365 days of cover
```sql
WITH d AS (SELECT s.product_id, SUM(s.quantity)/365.0 daily FROM sales s JOIN orders o USING(order_id) WHERE o.order_date>='2025-01-01' AND o.status<>'Cancelled' GROUP BY 1), st AS (SELECT product_id, SUM(stock_qty) stock FROM inventory GROUP BY 1)
SELECT COUNT(*) overstocked_products FROM d JOIN st USING(product_id) WHERE st.stock/d.daily > 365;
```
```text
 overstocked_products 
----------------------
                   97
(1 row)
```

## Step 4 - Capital tied up in stock by category (cost value)
```sql
SELECT p.category, SUM(i.stock_qty) units, ROUND(SUM(i.stock_qty*p.unit_cost)) stock_value FROM inventory i JOIN products p USING(product_id) GROUP BY 1 ORDER BY stock_value DESC;
```
```text
      category      | units | stock_value 
--------------------+-------+-------------
 Electronics        |  6446 |    60552632
 Home & Kitchen     |  4872 |     9405994
 Fashion            |  4784 |     4924797
 Sports             |  3520 |     4393606
 Beauty             |  3128 |     2366839
 Books & Stationery |  3607 |     1969321
(6 rows)
```

## Write-up guide
Template answer: list the 5 most at-risk products, the number of overstocked products, and the category tying up the most capital. Recommend reorder quantities and clearance discounts, noting the assumption that 2025 demand continues.
