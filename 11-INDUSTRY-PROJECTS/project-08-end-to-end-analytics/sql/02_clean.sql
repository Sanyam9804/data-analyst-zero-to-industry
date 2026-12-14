-- Step 4a: clean with SQL. Every rule is a separate, commented step. Raw table is never modified.
CREATE TABLE p8.clean_sales AS
WITH dedup AS (SELECT DISTINCT * FROM p8.stg_sales),                      -- exact duplicates removed
typed AS (
  SELECT order_id::int AS order_id,
         CASE WHEN order_date ~ '^\d{4}-\d{2}-\d{2}$'   THEN to_date(order_date, 'YYYY-MM-DD')
              WHEN order_date ~ '^\d{2}/\d{2}/\d{4}$'   THEN to_date(order_date, 'DD/MM/YYYY')
              ELSE to_date(order_date, 'Mon DD, YYYY') END AS order_date,   -- three date formats
         customer_id::int AS customer_id,
         INITCAP(TRIM(region)) AS region,                                  -- case + spaces
         CASE TRIM(category) WHEN 'Home and Kitchen' THEN 'Home & Kitchen' WHEN 'Books&Stationery' THEN 'Books & Stationery'
                             WHEN 'Electronic' THEN 'Electronics' ELSE TRIM(category) END AS category, -- spelling variants
         product_name,
         NULLIF(quantity, '')::numeric AS quantity,                        -- missing quantity -> NULL
         REGEXP_REPLACE(unit_price, '[^0-9.]', '', 'g')::numeric AS unit_price,  -- 'Rs. 1,299' -> 1299
         COALESCE(NULLIF(NULLIF(discount_pct, 'N/A'), '')::numeric, 0) AS discount_pct  -- N/A -> 0 (documented assumption)
  FROM dedup)
SELECT order_id, order_date, customer_id, region, category, product_name, quantity::int AS quantity, unit_price, discount_pct::int AS discount_pct,
       ROUND(quantity * unit_price * (1 - discount_pct / 100.0), 2) AS revenue
FROM typed
WHERE quantity IS NOT NULL AND quantity > 0 AND quantity <= 50;           -- invalid quantities excluded (documented)
CREATE TABLE p8.cleaning_log AS
SELECT (SELECT COUNT(*) FROM p8.stg_sales) AS raw_rows, (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM p8.stg_sales) d) AS after_dedup, (SELECT COUNT(*) FROM p8.clean_sales) AS clean_rows,
       (SELECT ROUND(SUM(revenue),2) FROM p8.clean_sales) AS clean_revenue;
SELECT * FROM p8.cleaning_log;
