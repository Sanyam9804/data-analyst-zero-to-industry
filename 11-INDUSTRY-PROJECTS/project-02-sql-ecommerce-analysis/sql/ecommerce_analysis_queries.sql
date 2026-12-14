-- Project 2: ShopSphere e-commerce analysis (PostgreSQL). Run after: SET search_path TO shop;
-- Every query was executed when this file was generated; outputs are in ../report/query_results.md

-- Q01 Total revenue, orders, customers
SELECT ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, COUNT(DISTINCT o.order_id) orders, COUNT(DISTINCT o.customer_id) customers FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled';

-- Q02 Average order value
SELECT ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))/COUNT(DISTINCT o.order_id)) aov FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled';

-- Q03 Monthly revenue
SELECT DATE_TRUNC('month',o.order_date)::date AS month, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 1 LIMIT 12;

-- Q04 Yearly revenue and YoY
WITH y AS (SELECT EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) r FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT yr, ROUND(r) revenue, ROUND(100*(r-LAG(r) OVER (ORDER BY yr))/LAG(r) OVER (ORDER BY yr),1) yoy_pct FROM y ORDER BY yr;

-- Q05 Top 10 customers
SELECT c.customer_id, c.first_name||' '||c.last_name customer, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM orders o JOIN sales s USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1,2 ORDER BY revenue DESC, 1 LIMIT 10;

-- Q06 Top 10 products
SELECT p.product_name, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, SUM(s.quantity) units FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY p.product_id,1 ORDER BY revenue DESC, 1 LIMIT 10;

-- Q07 Revenue by category
SELECT p.category, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))/SUM(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) OVER (),1) share_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;

-- Q08 Revenue by customer region
SELECT c.region, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;

-- Q09 Revenue by state (top 8)
SELECT c.state, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC LIMIT 8;

-- Q10 Revenue by channel
SELECT o.channel, COUNT(DISTINCT o.order_id) orders, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 3 DESC;

-- Q11 Repeat customers
SELECT COUNT(*) FILTER (WHERE n>=2) repeat_customers, COUNT(*) buyers, ROUND(100.0*COUNT(*) FILTER (WHERE n>=2)/COUNT(*),1) repeat_pct FROM (SELECT customer_id, COUNT(*) n FROM orders WHERE status<>'Cancelled' GROUP BY 1) t;

-- Q12 Orders per customer distribution
SELECT LEAST(n,6) orders_bucket, COUNT(*) customers FROM (SELECT customer_id, COUNT(*) n FROM orders WHERE status<>'Cancelled' GROUP BY 1) t GROUP BY 1 ORDER BY 1;

-- Q13 Product profit and margin (top 8 by profit)
SELECT p.product_name, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)) profit, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)/SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)),1) margin_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY p.product_id,1 ORDER BY profit DESC LIMIT 8;

-- Q14 Category margin
SELECT p.category, ROUND(100*SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)-s.quantity*p.unit_cost)/SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)),1) margin_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;

-- Q15 Return rate by category
SELECT p.category, ROUND(100.0*COUNT(*) FILTER (WHERE o.status='Returned')/COUNT(*),2) return_pct FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;

-- Q16 Cancellation rate by channel
SELECT channel, ROUND(100.0*COUNT(*) FILTER (WHERE status='Cancelled')/COUNT(*),2) cancel_pct FROM orders GROUP BY 1 ORDER BY 2 DESC;

-- Q17 Average discount by month (2025)
SELECT TO_CHAR(o.order_date,'YYYY-MM') AS month, ROUND(AVG(s.discount_pct),2) avg_discount FROM sales s JOIN orders o USING(order_id) WHERE o.order_date>='2025-01-01' GROUP BY 1 ORDER BY 1;

-- Q18 Payment method mix (success only)
SELECT method, COUNT(*) payments, ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (),1) share_pct FROM payments WHERE status='Success' GROUP BY 1 ORDER BY 2 DESC;

-- Q19 Average days to ship by channel
SELECT channel, ROUND(AVG(ship_date-order_date),2) avg_days FROM orders WHERE ship_date IS NOT NULL GROUP BY 1 ORDER BY 2;

-- Q20 New customers per year
SELECT EXTRACT(YEAR FROM signup_date)::int yr, COUNT(*) new_customers FROM customers GROUP BY 1 ORDER BY 1;

-- Q21 Customers who never ordered
SELECT COUNT(*) never_ordered FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.customer_id);

-- Q22 Products never sold
SELECT COUNT(*) never_sold FROM products p WHERE NOT EXISTS (SELECT 1 FROM sales s WHERE s.product_id=p.product_id);

-- Q23 Best category per region
SELECT DISTINCT ON (region) region, category, revenue FROM (SELECT c.region, p.category, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY 1,2) t ORDER BY region, revenue DESC;

-- Q24 Top product per category (rank 1)
SELECT category, product_name, revenue FROM (SELECT p.category, p.product_name, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, ROW_NUMBER() OVER (PARTITION BY p.category ORDER BY SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) DESC) rn FROM sales s JOIN orders o USING(order_id) JOIN products p USING(product_id) WHERE o.status<>'Cancelled' GROUP BY p.category,p.product_id,p.product_name) t WHERE rn=1 ORDER BY category;

-- Q25 Running revenue 2025 by month
WITH m AS (SELECT DATE_TRUNC('month',o.order_date)::date AS month, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) r FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT month, ROUND(r) revenue, ROUND(SUM(r) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) ytd FROM m WHERE month>='2025-01-01' ORDER BY 1;

-- Q26 Customer value quartiles
WITH c AS (SELECT o.customer_id, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) spend FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT q, COUNT(*) customers, ROUND(AVG(spend)) avg_spend, ROUND(SUM(spend)) total FROM (SELECT spend, NTILE(4) OVER (ORDER BY spend DESC) q FROM c) t GROUP BY q ORDER BY q;

-- Q27 Days between first and second order (avg)
WITH n AS (SELECT customer_id, order_date, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) rn FROM orders WHERE status<>'Cancelled') SELECT ROUND(AVG(b.order_date-a.order_date),1) avg_days FROM n a JOIN n b ON a.customer_id=b.customer_id AND a.rn=1 AND b.rn=2;

-- Q28 Revenue by acquisition channel
SELECT c.acquisition_channel, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, COUNT(DISTINCT c.customer_id) customers FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;

-- Q29 Revenue by customer segment
SELECT c.segment, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))/COUNT(DISTINCT c.customer_id)) per_customer FROM sales s JOIN orders o USING(order_id) JOIN customers c USING(customer_id) WHERE o.status<>'Cancelled' GROUP BY 1 ORDER BY 2 DESC;

-- Q30 Weekday pattern
SELECT TO_CHAR(order_date,'Dy') AS weekday, COUNT(*) orders FROM orders GROUP BY 1, EXTRACT(ISODOW FROM order_date) ORDER BY EXTRACT(ISODOW FROM order_date);

-- Q31 Low stock products (< 100 units)
SELECT COUNT(*) low_stock_products FROM (SELECT product_id FROM inventory GROUP BY 1 HAVING SUM(stock_qty)<100) t;

-- Q32 Sales rep ranking (top 5)
SELECT e.first_name||' '||e.last_name rep, ROUND(SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0))) revenue FROM orders o JOIN employees e USING(employee_id) JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY e.employee_id,1 ORDER BY 2 DESC, e.employee_id LIMIT 5;

-- Q33 Cohort month-1 retention (2024 cohorts, average)
WITH f AS (SELECT customer_id, DATE_TRUNC('month',MIN(order_date))::date cohort FROM orders WHERE status<>'Cancelled' GROUP BY 1), a AS (SELECT DISTINCT customer_id, DATE_TRUNC('month',order_date)::date m FROM orders WHERE status<>'Cancelled') SELECT ROUND(100.0*COUNT(DISTINCT a.customer_id) FILTER (WHERE a.m=(f.cohort+INTERVAL '1 month')::date)/COUNT(DISTINCT f.customer_id),1) m1_retention_pct FROM f LEFT JOIN a USING(customer_id) WHERE f.cohort>='2024-01-01' AND f.cohort<'2025-01-01';

-- Q34 Executive summary by year
WITH y AS (SELECT EXTRACT(YEAR FROM o.order_date)::int yr, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) r, COUNT(DISTINCT o.order_id) n, COUNT(DISTINCT o.customer_id) c FROM orders o JOIN sales s USING(order_id) WHERE o.status<>'Cancelled' GROUP BY 1) SELECT yr, ROUND(r) revenue, n orders, c customers, ROUND(r/n) aov FROM y ORDER BY yr;
