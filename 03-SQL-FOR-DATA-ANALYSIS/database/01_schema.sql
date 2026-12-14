-- ShopSphere practice database (PostgreSQL 13+; tested on 18)
-- Run via build_db.sh, or:  psql -d shopsphere -f 01_schema.sql
DROP SCHEMA IF EXISTS shop CASCADE;
CREATE SCHEMA shop;
SET search_path TO shop;

CREATE TABLE departments (
    department_id   INTEGER PRIMARY KEY,
    department_name VARCHAR(50) NOT NULL UNIQUE,
    location        VARCHAR(50) NOT NULL
);

CREATE TABLE employees (
    employee_id        INTEGER PRIMARY KEY,
    first_name         VARCHAR(50) NOT NULL,
    last_name          VARCHAR(50) NOT NULL,
    gender             VARCHAR(10) CHECK (gender IN ('Male','Female')),
    department_id      INTEGER NOT NULL REFERENCES departments(department_id),
    manager_id         INTEGER REFERENCES employees(employee_id),
    job_title          VARCHAR(60) NOT NULL,
    hire_date          DATE NOT NULL,
    salary             NUMERIC(10,2) NOT NULL CHECK (salary > 0),
    status             VARCHAR(10) NOT NULL CHECK (status IN ('Active','Left')),
    termination_date   DATE,
    performance_rating SMALLINT CHECK (performance_rating BETWEEN 1 AND 5),
    email              VARCHAR(120) UNIQUE
);

CREATE TABLE customers (
    customer_id         INTEGER PRIMARY KEY,
    first_name          VARCHAR(50) NOT NULL,
    last_name           VARCHAR(50) NOT NULL,
    gender              VARCHAR(10),
    birth_date          DATE,
    city                VARCHAR(50) NOT NULL,
    state               VARCHAR(50) NOT NULL,
    region              VARCHAR(20) NOT NULL,
    signup_date         DATE NOT NULL,
    segment             VARCHAR(20) NOT NULL,
    acquisition_channel VARCHAR(30) NOT NULL,
    email               VARCHAR(120)
);

CREATE TABLE products (
    product_id   INTEGER PRIMARY KEY,
    product_name VARCHAR(120) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    subcategory  VARCHAR(40) NOT NULL,
    brand        VARCHAR(40) NOT NULL,
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    unit_price   NUMERIC(10,2) NOT NULL CHECK (unit_price >= 0),
    launch_date  DATE,
    is_active    BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE orders (
    order_id      INTEGER PRIMARY KEY,
    customer_id   INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date    DATE NOT NULL,
    channel       VARCHAR(20) NOT NULL,
    employee_id   INTEGER REFERENCES employees(employee_id),   -- NULL = self-serve order
    ship_date     DATE,                                        -- NULL when cancelled
    status        VARCHAR(15) NOT NULL CHECK (status IN ('Delivered','Shipped','Cancelled','Returned')),
    shipping_cost NUMERIC(8,2) NOT NULL DEFAULT 0
);

CREATE TABLE sales (            -- one row per product line on an order
    sale_id      INTEGER PRIMARY KEY,
    order_id     INTEGER NOT NULL REFERENCES orders(order_id),
    product_id   INTEGER NOT NULL REFERENCES products(product_id),
    quantity     INTEGER NOT NULL CHECK (quantity > 0),
    unit_price   NUMERIC(10,2) NOT NULL,
    discount_pct INTEGER NOT NULL DEFAULT 0 CHECK (discount_pct BETWEEN 0 AND 100)
);

CREATE TABLE payments (
    payment_id   INTEGER PRIMARY KEY,
    order_id     INTEGER NOT NULL REFERENCES orders(order_id),
    payment_date DATE NOT NULL,
    method       VARCHAR(20) NOT NULL,
    amount       NUMERIC(12,2) NOT NULL,
    status       VARCHAR(10) NOT NULL CHECK (status IN ('Success','Failed','Refunded'))
);

CREATE TABLE inventory (
    inventory_id      INTEGER PRIMARY KEY,
    product_id        INTEGER NOT NULL REFERENCES products(product_id),
    warehouse         VARCHAR(30) NOT NULL,
    stock_qty         INTEGER NOT NULL CHECK (stock_qty >= 0),
    reorder_level     INTEGER NOT NULL,
    last_restock_date DATE,
    UNIQUE (product_id, warehouse)
);

-- Helpful indexes (foreign keys are not indexed automatically in PostgreSQL)
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_date     ON orders(order_date);
CREATE INDEX idx_sales_order     ON sales(order_id);
CREATE INDEX idx_sales_product   ON sales(product_id);
CREATE INDEX idx_payments_order  ON payments(order_id);
CREATE INDEX idx_emp_dept        ON employees(department_id);
CREATE INDEX idx_inv_product     ON inventory(product_id);

-- Convenience view used in many lessons: revenue per sales line
CREATE VIEW sales_detail AS
SELECT s.sale_id, s.order_id, o.customer_id, o.order_date, o.channel, o.status,
       s.product_id, s.quantity, s.unit_price, s.discount_pct,
       ROUND(s.quantity * s.unit_price * (1 - s.discount_pct / 100.0), 2) AS line_revenue
FROM sales s JOIN orders o ON o.order_id = s.order_id;
