-- Step 6: KPI queries on the clean table, then export for Python and Power BI.
SELECT COUNT(*) lines, COUNT(DISTINCT order_id) orders, COUNT(DISTINCT customer_id) customers, ROUND(SUM(revenue)) revenue, ROUND(SUM(revenue)/COUNT(DISTINCT order_id)) aov FROM p8.clean_sales;
SELECT region, ROUND(SUM(revenue)) revenue, ROUND(100*SUM(revenue)/SUM(SUM(revenue)) OVER (),1) share_pct FROM p8.clean_sales GROUP BY 1 ORDER BY 2 DESC;
SELECT category, ROUND(SUM(revenue)) revenue FROM p8.clean_sales GROUP BY 1 ORDER BY 2 DESC;
SELECT DATE_TRUNC('month', order_date)::date AS month, ROUND(SUM(revenue)) revenue FROM p8.clean_sales GROUP BY 1 ORDER BY 1 LIMIT 6;
\copy (SELECT * FROM p8.clean_sales ORDER BY order_id, product_name) TO '../data/p8_clean_sales.csv' CSV HEADER
