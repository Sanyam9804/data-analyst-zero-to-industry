-- Step 3: store RAW data in PostgreSQL exactly as received (all text). Run from this folder: psql -d shopsphere -f 01_staging.sql
DROP SCHEMA IF EXISTS p8 CASCADE; CREATE SCHEMA p8;
CREATE TABLE p8.stg_sales (order_id text, order_date text, customer_id text, region text, category text, product_name text,
                           quantity text, unit_price text, discount_pct text, revenue text);
\copy p8.stg_sales FROM '../../../15-PRACTICE-LAB/datasets/messy_sales.csv' CSV HEADER
SELECT COUNT(*) AS raw_rows FROM p8.stg_sales;
