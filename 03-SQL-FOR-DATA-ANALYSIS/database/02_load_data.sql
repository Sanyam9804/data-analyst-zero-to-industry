-- Loads the CSV files. Run from THIS folder (psql \copy paths are relative to your shell's folder).
SET search_path TO shop;
\copy departments FROM '../../15-PRACTICE-LAB/datasets/departments.csv' CSV HEADER
\copy employees   FROM '../../15-PRACTICE-LAB/datasets/employees.csv'   CSV HEADER
\copy customers (customer_id,first_name,last_name,gender,birth_date,city,state,region,signup_date,segment,acquisition_channel,email) FROM '../../15-PRACTICE-LAB/datasets/customers.csv' CSV HEADER
\copy products    FROM '../../15-PRACTICE-LAB/datasets/products.csv'    CSV HEADER
\copy orders (order_id,customer_id,order_date,channel,employee_id,ship_date,status,shipping_cost) FROM '../../15-PRACTICE-LAB/datasets/orders.csv' CSV HEADER
\copy sales       FROM '../../15-PRACTICE-LAB/datasets/sales.csv'       CSV HEADER
\copy payments    FROM '../../15-PRACTICE-LAB/datasets/payments.csv'    CSV HEADER
\copy inventory   FROM '../../15-PRACTICE-LAB/datasets/inventory.csv'   CSV HEADER
ANALYZE;
