# Data Dictionary

Generated from `17-REFERENCE-AND-RESOURCES/generators/datadict.py`. Currency is INR. All data is synthetic (CC0).

## departments.csv
Company departments (SQL).

| Column | Meaning |
|---|---|
| `department_id` | Primary key |
| `department_name` | Department name |
| `location` | Office city |

## employees.csv
Employees of ShopSphere (SQL, Excel).

| Column | Meaning |
|---|---|
| `employee_id` | Primary key |
| `first_name` | First name (fictional) |
| `last_name` | Last name (fictional) |
| `gender` | Male / Female |
| `department_id` | FK to departments |
| `manager_id` | employee_id of the manager (NULL for the top person) |
| `job_title` | Job title |
| `hire_date` | Date joined |
| `salary` | Monthly salary in INR |
| `status` | Active or Left |
| `termination_date` | Exit date (blank if Active) |
| `performance_rating` | 1 (low) to 5 (high) |
| `email` | Fictional work email |

## customers.csv
Customers (SQL).

| Column | Meaning |
|---|---|
| `customer_id` | Primary key |
| `first_name` | First name |
| `last_name` | Last name |
| `gender` | Male / Female |
| `birth_date` | Date of birth (some missing) |
| `city` | City |
| `state` | State |
| `region` | North/South/East/West/Central |
| `signup_date` | Account creation date |
| `segment` | Regular / Premium / Budget |
| `acquisition_channel` | How the customer was acquired |
| `email` | Fictional email (some missing) |

## products.csv
Product catalogue (SQL).

| Column | Meaning |
|---|---|
| `product_id` | Primary key |
| `product_name` | Name |
| `category` | 6 categories |
| `subcategory` | Sub-category |
| `brand` | Brand |
| `unit_cost` | Cost to the company (INR) |
| `unit_price` | List price (INR) |
| `launch_date` | Launch date |
| `is_active` | Still sold? |

## orders.csv
Order headers (SQL).

| Column | Meaning |
|---|---|
| `order_id` | Primary key |
| `customer_id` | FK to customers |
| `order_date` | Date ordered |
| `channel` | Website / Mobile App / Marketplace / Store |
| `employee_id` | Sales rep (NULL for self-serve orders) |
| `ship_date` | Date shipped (NULL if cancelled) |
| `status` | Delivered / Shipped / Cancelled / Returned |
| `shipping_cost` | Shipping charged (INR) |

## sales.csv
Order lines: one row per product on an order (SQL).

| Column | Meaning |
|---|---|
| `sale_id` | Primary key |
| `order_id` | FK to orders |
| `product_id` | FK to products |
| `quantity` | Units |
| `unit_price` | Price per unit at time of sale |
| `discount_pct` | Discount percent 0-20 |

## payments.csv
Payments per order (SQL).

| Column | Meaning |
|---|---|
| `payment_id` | Primary key |
| `order_id` | FK to orders |
| `payment_date` | Date paid |
| `method` | UPI / Credit Card / Debit Card / Net Banking / COD / Wallet |
| `amount` | Order value + shipping (INR) |
| `status` | Success / Failed / Refunded |

## inventory.csv
Stock per product per warehouse (SQL).

| Column | Meaning |
|---|---|
| `inventory_id` | Primary key |
| `product_id` | FK to products |
| `warehouse` | Warehouse |
| `stock_qty` | Units in stock |
| `reorder_level` | Reorder threshold |
| `last_restock_date` | Last restock |

## sales_flat.csv
Denormalised sales lines for Excel/Power BI/Python (cancelled orders removed).

| Column | Meaning |
|---|---|
| `order_id` | Order number |
| `order_date` | Order date |
| `customer_id` | Customer |
| `region` | Customer region |
| `state` | State |
| `city` | City |
| `channel` | Sales channel |
| `sales_rep` | Rep name or 'Online (no rep)' |
| `category` | Product category |
| `subcategory` | Sub-category |
| `product_name` | Product |
| `quantity` | Units |
| `unit_price` | List price |
| `discount_pct` | Discount % |
| `revenue` | quantity x unit_price x (1 - discount) |
| `cost` | quantity x unit_cost |
| `profit` | revenue - cost |
| `status` | Delivered / Shipped / Returned |

## customers_profile.csv
Customer table plus purchase summary (Excel).

| Column | Meaning |
|---|---|
| `customer_id` | ID |
| `first_name` | First name |
| `last_name` | Last name |
| `gender` | Gender |
| `birth_date` | DOB |
| `city` | City |
| `state` | State |
| `region` | Region |
| `signup_date` | Signup |
| `segment` | Segment |
| `acquisition_channel` | Channel |
| `total_orders` | Non-cancelled orders |
| `total_spend` | Revenue before shipping (INR) |
| `first_order` | First order date |
| `last_order` | Last order date |
| `loyalty_points` | 1 point per Rs.100 spent |
| `age` | Age at 31-Dec-2025 |

## hr_attrition.csv
HR attrition dataset (1,500 employees).

| Column | Meaning |
|---|---|
| `employee_id` | ID |
| `age` | Age |
| `gender` | Gender |
| `marital_status` | Marital status |
| `education` | Education level |
| `department` | Department |
| `job_role` | Role |
| `hire_date` | Derived from tenure |
| `years_at_company` | Tenure in years |
| `monthly_income` | Monthly income INR |
| `overtime` | Yes/No |
| `job_satisfaction` | 1 low - 4 high |
| `performance_rating` | 1-4 |
| `distance_from_home_km` | Commute distance |
| `attrition` | Yes if left |

## churn.csv
Subscription customers (5,000) with churn flag.

| Column | Meaning |
|---|---|
| `customer_id` | ID |
| `gender` | Gender |
| `senior_citizen` | True/False |
| `city` | City |
| `start_date` | Subscription start |
| `tenure_months` | Months subscribed |
| `contract` | Month-to-month / One year / Two year |
| `plan` | Basic/Standard/Premium |
| `payment_method` | Auto-pay / Manual UPI / Card / Net Banking |
| `monthly_charges` | INR per month |
| `total_charges` | monthly x tenure |
| `support_tickets_6m` | Tickets in last 6 months |
| `days_since_last_login` | Recency |
| `churned` | Yes/No |
| `churn_reason` | Reason (churned only) |

## retail_store_daily.csv
Store x category x day (2025, 8 stores).

| Column | Meaning |
|---|---|
| `date` | Date |
| `store` | Store code + name |
| `category` | Grocery/Apparel/Electronics/Home/Beauty |
| `footfall` | Visitors that day in the store (repeated on each category row) |
| `units_sold` | Units |
| `revenue` | INR |
| `cogs` | Cost of goods sold INR |
| `day_of_week` | Weekday name |

## financial_monthly.csv
Monthly P&L by business unit (2023-2025).

| Column | Meaning |
|---|---|
| `month` | First day of month |
| `business_unit` | Retail Stores / E-commerce / Marketplace / B2B Sales |
| `revenue` | INR |
| `cogs` | INR |
| `marketing` | INR |
| `salaries` | INR |
| `rent` | INR |
| `other_opex` | INR |
| `budget_revenue` | Planned revenue |
| `gross_profit` | revenue - cogs |
| `operating_profit` | gross_profit - opex |

## ecommerce_sessions.csv
Website sessions with funnel flags (2025).

| Column | Meaning |
|---|---|
| `session_id` | ID |
| `session_date` | Date |
| `channel` | Traffic source |
| `device` | Mobile/Desktop/Tablet |
| `pages_viewed` | Pages in session |
| `viewed_product` | 1 if a product page was viewed |
| `added_to_cart` | 1/0 |
| `started_checkout` | 1/0 |
| `purchased` | 1/0 |
| `order_value` | INR (0 if no purchase) |
| `new_visitor` | 1 new / 0 returning |

## marketing_campaigns.csv
72 campaigns across 6 channels (2025).

| Column | Meaning |
|---|---|
| `campaign_id` | ID |
| `campaign_name` | Name |
| `channel` | Channel |
| `start_date` | Start |
| `end_date` | End |
| `spend` | INR |
| `impressions` | Ad views |
| `clicks` | Clicks |
| `leads` | Leads |
| `conversions` | Orders |
| `revenue` | Revenue attributed (INR) |
| `new_customers` | First-time buyers |

## messy_sales.csv
Deliberately dirty sales file (clean it!). See the answer key in 07-DATA-CLEANING-AND-EDA/answers.

## messy_customers.csv
Deliberately dirty customer file.

## messy_hr.csv
Deliberately dirty HR file.
