# SQL Practice Questions (questions only)

Database: ShopSphere (`03-SQL-FOR-DATA-ANALYSIS/database`). Run `SET search_path TO shop;` first. Answers are in `../answers/`.


## Beginner (90 questions)

**Q1.** *Business problem:* A new analyst wants to see what the customers table looks like.  
**Task:** Show the first 5 rows of customers (all columns).

**Q2.** *Business problem:* Marketing needs a list of cities.  
**Task:** List customer first name, last name and city for the first 10 customers by customer_id.

**Q3.** *Business problem:* Operations wants to know all sales channels.  
**Task:** List the distinct order channels.

**Q4.** *Business problem:* Finance asks how many orders exist.  
**Task:** Count all rows in orders.

**Q5.** *Business problem:* The team wants the price list sorted.  
**Task:** List product name and price for the 10 most expensive products.

**Q6.** *Business problem:* A buyer needs cheap items.  
**Task:** List products with a unit price below 300, cheapest first.

**Q7.** *Business problem:* Customer support needs customers from one city.  
**Task:** List first name, last name of customers living in Pune, ordered by last name then first name.

**Q8.** *Business problem:* HR wants current staff.  
**Task:** Count the Active employees.

**Q9.** *Business problem:* Sales wants an unusual date range.  
**Task:** How many orders were placed in January 2025? (use BETWEEN)

**Q10.** *Business problem:* Marketing targets some cities.  
**Task:** Count customers in Delhi, Mumbai or Bengaluru (use IN).

**Q11.** *Business problem:* A promotion targets certain brands.  
**Task:** List distinct brands whose name starts with 'Z' or 'P'.

**Q12.** *Business problem:* Search box needs case-insensitive matching.  
**Task:** Find products whose name contains 'watch' regardless of case.

**Q13.** *Business problem:* Data quality check.  
**Task:** How many customers have no email recorded?

**Q14.** *Business problem:* Data quality check.  
**Task:** How many customers do have a birth date?

**Q15.** *Business problem:* Finance wants the total shipping charged.  
**Task:** Sum shipping_cost for all orders.

**Q16.** *Business problem:* Pricing review.  
**Task:** Find the average, minimum and maximum unit price of products.

**Q17.** *Business problem:* Catalogue overview.  
**Task:** Count products per category, largest category first.

**Q18.** *Business problem:* Order status monitoring.  
**Task:** Count orders by status.

**Q19.** *Business problem:* Channel mix.  
**Task:** Count orders by channel, most to least.

**Q20.** *Business problem:* Segment mix.  
**Task:** Count customers per segment.

**Q21.** *Business problem:* Large categories only.  
**Task:** Show categories having more than 20 products.

**Q22.** *Business problem:* Customer geography.  
**Task:** Count customers by region, then by state within region; show the first 8 rows.

**Q23.** *Business problem:* Pagination for a report.  
**Task:** Show products 11 to 20 when sorted by product_id (page 2 of 10 rows).

**Q24.** *Business problem:* Readable report headings.  
**Task:** Show product_name as 'Product' and unit_price as 'Price (Rs)' for 3 products by id.

**Q25.** *Business problem:* Margin estimate.  
**Task:** For the first 5 products show name, price, cost and margin (price - cost).

**Q26.** *Business problem:* Margin percent.  
**Task:** Show the 5 highest margin-percent products: name and margin_pct rounded to 1 decimal.

**Q27.** *Business problem:* Salary band check.  
**Task:** List employees with salary between 50000 and 60000, highest first (id, name, salary), 5 rows.

**Q28.** *Business problem:* Leavers analysis.  
**Task:** List the 5 most recent leavers (status Left) with their termination date.

**Q29.** *Business problem:* Gender split.  
**Task:** Count employees by gender.

**Q30.** *Business problem:* Average salary check.  
**Task:** Find the average salary of all employees, rounded to a whole number.

**Q31.** *Business problem:* Top earners.  
**Task:** Show the top 3 salaries with names.

**Q32.** *Business problem:* Product launch review.  
**Task:** How many products launched in 2023?

**Q33.** *Business problem:* Discontinued products.  
**Task:** List inactive products (is_active = false) - id and name.

**Q34.** *Business problem:* Payment mix.  
**Task:** Count payments by method.

**Q35.** *Business problem:* Cash received.  
**Task:** Total amount of successful payments.

**Q36.** *Business problem:* Payment failures.  
**Task:** Count payments by status.

**Q37.** *Business problem:* Warehouse check.  
**Task:** Total stock quantity per warehouse.

**Q38.** *Business problem:* Reorder alert.  
**Task:** List inventory rows where stock is below the reorder level (id, product, stock, reorder), by product_id, first 8.

**Q39.** *Business problem:* Out of stock.  
**Task:** How many inventory rows have zero stock?

**Q40.** *Business problem:* Orders needing follow up.  
**Task:** How many orders are still in Shipped status?

**Q41.** *Business problem:* Online vs store.  
**Task:** How many orders have no sales representative (employee_id is NULL)?

**Q42.** *Business problem:* Delivery speed.  
**Task:** Show order_id, order_date, ship_date and days_to_ship (ship_date - order_date) for the first 5 shipped orders by id.

**Q43.** *Business problem:* Average shipping time.  
**Task:** Average days between order and shipping, rounded to 2 decimals.

**Q44.** *Business problem:* Yearly order count.  
**Task:** Count orders per year.

**Q45.** *Business problem:* Monthly order count 2025.  
**Task:** Count orders per month for 2025 (month number and count).

**Q46.** *Business problem:* Busy days.  
**Task:** Which 5 dates had the most orders? Show date and count.

**Q47.** *Business problem:* Quantity check.  
**Task:** What is the total quantity sold across all sales lines?

**Q48.** *Business problem:* Discount analysis.  
**Task:** Count sale lines by discount percentage.

**Q49.** *Business problem:* High discount lines.  
**Task:** Count lines with discount of at least 15 percent.

**Q50.** *Business problem:* Revenue arithmetic.  
**Task:** Show the first 5 sale lines with line revenue = quantity x unit_price x (1 - discount/100).

**Q51.** *Business problem:* Total revenue.  
**Task:** Compute total revenue from all sale lines (before removing cancelled orders).

**Q52.** *Business problem:* Customer sign-ups.  
**Task:** How many customers signed up in each year?

**Q53.** *Business problem:* Acquisition mix.  
**Task:** Count customers by acquisition channel, largest first.

**Q54.** *Business problem:* Email domain check.  
**Task:** How many customers have an email ending with '@mail.example'?

**Q55.** *Business problem:* Name search.  
**Task:** List customers whose last name is 'Sharma' or 'Verma' (id, first, last), first 6 by id.

**Q56.** *Business problem:* Combining filters.  
**Task:** Count Premium customers from the South region.

**Q57.** *Business problem:* OR with brackets.  
**Task:** Count customers who are Premium OR come from Referral, but only in the North region.

**Q58.** *Business problem:* Exclude a category.  
**Task:** List distinct categories except Electronics.

**Q59.** *Business problem:* NOT IN.  
**Task:** Count orders whose status is neither Delivered nor Shipped.

**Q60.** *Business problem:* COALESCE basics.  
**Task:** Show employee_id and manager_id, replacing a missing manager with 0, for the first 3 employees.

**Q61.** *Business problem:* Text functions.  
**Task:** Show the first 5 customers' full names in upper case as 'LAST, First'.

**Q62.** *Business problem:* String length.  
**Task:** Find the longest product name length.

**Q63.** *Business problem:* Rounding.  
**Task:** What is the average discount percent on sale lines (2 decimals)?

**Q64.** *Business problem:* Latest order.  
**Task:** What is the date of the most recent order?

**Q65.** *Business problem:* Earliest customer.  
**Task:** When did the first customer sign up?

**Q66.** *Business problem:* Row counts.  
**Task:** Show the number of rows in each of: customers, orders, sales (one row, three columns).

**Q67.** *Business problem:* Simple join.  
**Task:** List the first 5 orders with the customer's first name and city.

**Q68.** *Business problem:* Join with filter.  
**Task:** List the first 5 Returned orders with customer first and last name.

**Q69.** *Business problem:* Employees and departments.  
**Task:** List 5 employees with their department name (by employee_id).

**Q70.** *Business problem:* Headcount by department.  
**Task:** Headcount per department name.

**Q71.** *Business problem:* Products and lines.  
**Task:** How many sale lines does each category have?

**Q72.** *Business problem:* Payments and orders.  
**Task:** Count of successful payments by order channel.

**Q73.** *Business problem:* Create a table.  
**Task:** Create a table `wishlist` (wishlist_id serial primary key, customer_id integer references customers, product_id integer references products, added_on date default current_date), insert 2 rows and show them.

**Q74.** *Business problem:* Update rows.  
**Task:** In a transaction, raise the price of product 1 by 10 percent and show old vs new using a temp copy.

**Q75.** *Business problem:* Delete rows.  
**Task:** Create a copy of 5 customers, delete those from Pune, and show the remaining count.

**Q76.** *Business problem:* Alter table.  
**Task:** Add a column `loyalty_tier` to a temp copy of customers, set it to 'Gold' for Premium segment and 'Standard' otherwise, show counts.

**Q77.** *Business problem:* Constraint demo.  
**Task:** Show that the CHECK constraint on products rejects a negative price. (Use a DO block that catches the error.)

**Q78.** *Business problem:* Drop table.  
**Task:** Create then drop a scratch table and verify it is gone.

**Q79.** *Business problem:* Data types.  
**Task:** Show the data type of every column in the orders table.

**Q80.** *Business problem:* Keys.  
**Task:** List the primary key column of each table in schema shop.

**Q81.** *Business problem:* Foreign keys.  
**Task:** Which tables reference customers via a foreign key?

**Q82.** *Business problem:* Sorting NULLs.  
**Task:** List the first 5 orders by ship_date ascending, NULLs last, then by order_id.

**Q83.** *Business problem:* Distinct combos.  
**Task:** How many distinct (region, segment) combinations exist among customers?

**Q84.** *Business problem:* Distinct count.  
**Task:** How many distinct customers have ever placed an order?

**Q85.** *Business problem:* Conditional count.  
**Task:** In one query count Delivered, Cancelled and Returned orders as three columns.

**Q86.** *Business problem:* Percent of total.  
**Task:** What percent of orders were cancelled (1 decimal)?

**Q87.** *Business problem:* Min and max dates.  
**Task:** Show the first and last order date per channel.

**Q88.** *Business problem:* Tenure.  
**Task:** How many days has employee 1 worked until 2025-12-31?

**Q89.** *Business problem:* Age.  
**Task:** How many customers were born before 1980?

**Q90.** *Business problem:* Case study warm-up.  
**Task:** Business summary: customers, orders, sale lines, products, employees in one row.


## Intermediate (86 questions)

**Q91.** *Business problem:* Revenue reporting.  
**Task:** Total revenue by year from non-cancelled orders.

**Q92.** *Business problem:* Category performance.  
**Task:** Revenue and units by category (non-cancelled), best first.

**Q93.** *Business problem:* Top products.  
**Task:** Top 10 products by revenue (non-cancelled): name and revenue.

**Q94.** *Business problem:* Regional performance.  
**Task:** Revenue by customer region, non-cancelled.

**Q95.** *Business problem:* Average order value.  
**Task:** Average order value (AOV) per year.

**Q96.** *Business problem:* Customer value.  
**Task:** Top 10 customers by revenue: customer id, name, orders, revenue.

**Q97.** *Business problem:* Repeat customers.  
**Task:** How many customers placed more than one non-cancelled order?

**Q98.** *Business problem:* Customers with no orders.  
**Task:** How many customers never ordered? (LEFT JOIN anti-join)

**Q99.** *Business problem:* Products never sold.  
**Task:** List products that never appeared in any sale (id, name).

**Q100.** *Business problem:* Inventory vs sales.  
**Task:** Units in stock per category.

**Q101.** *Business problem:* Low stock products.  
**Task:** Products whose total stock across warehouses is below 100 units (id, name, stock).

**Q102.** *Business problem:* Segmenting orders.  
**Task:** Classify each non-cancelled order total as Small (<1000), Medium (1000-4999) or Large (5000+) and count orders per class.

**Q103.** *Business problem:* Customer tiers.  
**Task:** Label customers by number of non-cancelled orders: 0-1 'One-time', 2-3 'Occasional', 4+ 'Loyal' and count each tier (customers with at least 1 order).

**Q104.** *Business problem:* Discount effect.  
**Task:** Average discount and revenue by month in 2025.

**Q105.** *Business problem:* Profit analysis.  
**Task:** Profit by category = revenue - cost (cost = quantity x unit_cost), non-cancelled.

**Q106.** *Business problem:* Margin percent.  
**Task:** Profit margin % by category (1 decimal), highest first.

**Q107.** *Business problem:* Channel performance.  
**Task:** Orders, revenue and AOV by channel (non-cancelled).

**Q108.** *Business problem:* Return rate.  
**Task:** Return rate by category (returned lines / all lines, 2 decimals as percent).

**Q109.** *Business problem:* Payment method success.  
**Task:** Success rate by payment method (success payments / all payments).

**Q110.** *Business problem:* Refund exposure.  
**Task:** Total refunded amount by payment method.

**Q111.** *Business problem:* Payment reconciliation.  
**Task:** Find orders where the payment amount differs from items + shipping by more than 0.05 (should be zero rows).

**Q112.** *Business problem:* Orders without payment.  
**Task:** How many non-cancelled orders have no payment row?

**Q113.** *Business problem:* Sales rep performance.  
**Task:** Revenue by sales rep (orders that have a rep): top 5 reps with name.

**Q114.** *Business problem:* Online vs assisted.  
**Task:** Compare revenue of assisted (rep present) vs self-serve orders.

**Q115.** *Business problem:* Self join.  
**Task:** List each employee (first 8 by id) with their manager's name; show NULL manager for the top person.

**Q116.** *Business problem:* Span of control.  
**Task:** Number of direct reports for each manager with at least 5 reports.

**Q117.** *Business problem:* Department salary.  
**Task:** Average salary and headcount by department (Active only).

**Q118.** *Business problem:* Attrition by department.  
**Task:** Attrition rate (Left / total) by department.

**Q119.** *Business problem:* Gender pay gap raw.  
**Task:** Average salary by gender and department for departments with at least 10 employees.

**Q120.** *Business problem:* Hiring trend.  
**Task:** Employees hired per year.

**Q121.** *Business problem:* Tenure.  
**Task:** Average tenure in years of Active employees at 2025-12-31 by department.

**Q122.** *Business problem:* Subquery filter.  
**Task:** List products priced above the average product price (count and lowest such price).

**Q123.** *Business problem:* IN subquery.  
**Task:** Count customers who bought at least one Electronics product (non-cancelled).

**Q124.** *Business problem:* EXISTS.  
**Task:** Customers who have at least one returned order (count).

**Q125.** *Business problem:* Correlated subquery.  
**Task:** For the first 5 products by id, show the product and the number of sale lines (correlated subquery).

**Q126.** *Business problem:* Above-average within group.  
**Task:** Employees earning more than their department's average (count per department).

**Q127.** *Business problem:* UNION.  
**Task:** Combine distinct city names of customers and warehouses' cities from departments locations: list distinct values (union of customer cities and department locations).

**Q128.** *Business problem:* UNION ALL.  
**Task:** Stack monthly counts of orders and of new customers for 2025 into one report with a 'metric' label.

**Q129.** *Business problem:* CTE.  
**Task:** Using a CTE, list the monthly revenue of 2025 and the share of the year's revenue for each month.

**Q130.** *Business problem:* Multiple CTEs.  
**Task:** Compare 2024 vs 2025 revenue by category with growth %.

**Q131.** *Business problem:* View.  
**Task:** Create a view `v_order_totals` (order_id, customer_id, order_date, status, total) and query its first 5 rows.

**Q132.** *Business problem:* Temporary table.  
**Task:** Create a temp table of customers with total spend, then count customers with spend above 20,000.

**Q133.** *Business problem:* NULL handling.  
**Task:** Average birth year of customers who have a birth date, and the count without.

**Q134.** *Business problem:* COALESCE in reports.  
**Task:** Orders per channel with a readable 'No rep' label counts: count orders by rep name where missing reps are shown as 'Self-serve' (top 5).

**Q135.** *Business problem:* NULLIF.  
**Task:** Return-to-order ratio per customer protected against division by zero: count customers with ratio > 0.2 among those with orders.

**Q136.** *Business problem:* String functions.  
**Task:** Count customers whose email domain is mail.example by using SPLIT_PART.

**Q137.** *Business problem:* Substring.  
**Task:** First 3 letters of product brand and count of products for each (top 5).

**Q138.** *Business problem:* Date functions.  
**Task:** Orders per weekday (Monday first).

**Q139.** *Business problem:* Date truncation.  
**Task:** Monthly orders for 2025 using DATE_TRUNC.

**Q140.** *Business problem:* Intervals.  
**Task:** Orders placed in the 30 days before 2025-12-31 (inclusive of the 31st).

**Q141.** *Business problem:* Age bands.  
**Task:** Customer count by age band (<30, 30-39, 40-49, 50+) as of 2025-12-31 (those with a birth date).

**Q142.** *Business problem:* Cohort basics.  
**Task:** Customers by signup year and how many of them ever ordered.

**Q143.** *Business problem:* Order sizes.  
**Task:** Average number of lines per order and units per order (non-cancelled).

**Q144.** *Business problem:* Basket pairs.  
**Task:** Most common product category pairs bought in the same order (top 5 pairs, a < b).

**Q145.** *Business problem:* Cross join.  
**Task:** Generate a grid of all 5 regions x 3 segments and the customer count in each (include zero counts).

**Q146.** *Business problem:* RIGHT JOIN.  
**Task:** Using RIGHT JOIN, list departments and their Active employee counts (including departments with none).

**Q147.** *Business problem:* FULL OUTER JOIN.  
**Task:** Compare the set of regions that have customers with those that have orders-by-region (should match): list regions where either side is missing.

**Q148.** *Business problem:* Rank by group (no windows).  
**Task:** For each category the single best-selling product by revenue (use a correlated subquery or DISTINCT ON).

**Q149.** *Business problem:* Anti-join on categories.  
**Task:** Categories with no sales in 2025.

**Q150.** *Business problem:* Percent rank by simple math.  
**Task:** Share of revenue by channel (percentage) for 2025.

**Q151.** *Business problem:* Shipping cost impact.  
**Task:** Average shipping cost for orders with free shipping (0) vs paid shipping.

**Q152.** *Business problem:* Late shippers.  
**Task:** Orders that took more than 5 days to ship: count by channel.

**Q153.** *Business problem:* Weekend orders.  
**Task:** Share of orders placed on weekends (Saturday/Sunday).

**Q154.** *Business problem:* Seasonality.  
**Task:** Total revenue by calendar month across all years (all years combined).

**Q155.** *Business problem:* Salary buckets.  
**Task:** Employee counts by salary band (<30k, 30-60k, 60-100k, 100k+).

**Q156.** *Business problem:* Performance vs pay.  
**Task:** Average salary by performance rating.

**Q157.** *Business problem:* Customers by tenure.  
**Task:** Average number of days between signup and first order (customers who ordered).

**Q158.** *Business problem:* Products per brand.  
**Task:** Brands with at least 10 products and their average price.

**Q159.** *Business problem:* Price vs cost sanity.  
**Task:** Products where unit_cost is more than 85% of unit_price (thin margin).

**Q160.** *Business problem:* Duplicate detection.  
**Task:** Find customers sharing the same first and last name (show name and how many).

**Q161.** *Business problem:* Customer lifetime value.  
**Task:** Average revenue per ordering customer.

**Q162.** *Business problem:* Retention proxy.  
**Task:** Number of customers who ordered in both 2024 and 2025.

**Q163.** *Business problem:* New vs returning.  
**Task:** For 2025, count customers who ordered in 2025 but not before (new buyers).

**Q164.** *Business problem:* Churned buyers.  
**Task:** Customers who ordered in 2024 but not in 2025.

**Q165.** *Business problem:* Top category per region.  
**Task:** Top 1 category by revenue within each region (DISTINCT ON).

**Q166.** *Business problem:* Weighted average.  
**Task:** Revenue-weighted average discount percent.

**Q167.** *Business problem:* Generate series.  
**Task:** Produce a calendar of all 12 months of 2025 with order counts, including months with zero orders.

**Q168.** *Business problem:* Pivot with CASE.  
**Task:** Orders per channel as columns for each year (pivot).

**Q169.** *Business problem:* Largest order.  
**Task:** The order with the highest value: id, customer, total.

**Q170.** *Business problem:* Median via percentile.  
**Task:** Median and 90th percentile of order totals (non-cancelled).

**Q171.** *Business problem:* Stock coverage.  
**Task:** Days of stock cover for each product = total stock / average daily units sold in 2025 (top 5 lowest cover, products with sales).

**Q172.** *Business problem:* Order status by year.  
**Task:** Cancelled and returned rate by year.

**Q173.** *Business problem:* Heavy discounters.  
**Task:** Customers whose average discount exceeds 12 percent and have at least 5 lines (count).

**Q174.** *Business problem:* Rep conversion proxy.  
**Task:** Orders handled per sales rep department member: average orders per active Sales employee for Store channel.

**Q175.** *Business problem:* Transactions.  
**Task:** Show that a ROLLBACK undoes changes: inside a transaction delete all rows from a temp copy of payments, then rollback and count original rows still present (original table untouched).

**Q176.** *Business problem:* Indexes and plans.  
**Task:** Show whether PostgreSQL uses an index to find order_id 1500 (EXPLAIN).


## Advanced (60 questions)

**Q177.** *Business problem:* Ranking products.  
**Task:** Rank products by revenue within each category and show the top 2 per category.

**Q178.** *Business problem:* Ties in ranking.  
**Task:** Show RANK and DENSE_RANK of employees by salary within the Sales department (top 5).

**Q179.** *Business problem:* Month over month.  
**Task:** Monthly revenue with previous month and MoM growth % for 2025.

**Q180.** *Business problem:* Safe MoM with filter after.  
**Task:** Same as before but Jan 2025 should show growth vs Dec 2024 (compute windows first, filter after).

**Q181.** *Business problem:* Year over year.  
**Task:** Monthly revenue 2025 vs same month 2024 with YoY %.

**Q182.** *Business problem:* Next purchase.  
**Task:** For customer 7 show each order date and the date of their next order (LEAD) and days between.

**Q183.** *Business problem:* Average repurchase gap.  
**Task:** Average days between consecutive orders per customer overall (customers with 2+ orders).

**Q184.** *Business problem:* Running total.  
**Task:** Cumulative revenue by month for 2025.

**Q185.** *Business problem:* Running total per year.  
**Task:** Cumulative revenue that restarts each year (year-to-date) - show 2025 months.

**Q186.** *Business problem:* Moving average.  
**Task:** 3-month moving average of revenue for 2025.

**Q187.** *Business problem:* Rolling 7-day orders.  
**Task:** Daily order counts with a 7-day rolling sum for the last 5 days of 2025.

**Q188.** *Business problem:* First and last value.  
**Task:** For each channel show the first and last order date and the order count (using window functions, one row per channel).

**Q189.** *Business problem:* Top N per group.  
**Task:** The 3 highest paid employees in each department (Active only), show department, name, salary, rank.

**Q190.** *Business problem:* Percentile buckets.  
**Task:** Split customers (with orders) into 4 spend quartiles with NTILE and show the average spend in each.

**Q191.** *Business problem:* Pareto analysis.  
**Task:** What percentage of revenue comes from the top 20% of customers?

**Q192.** *Business problem:* Cumulative share.  
**Task:** Cumulative revenue share of products ranked by revenue: how many products make up 80% of revenue?

**Q193.** *Business problem:* RFM scoring.  
**Task:** Compute Recency (days since last order at 2025-12-31), Frequency and Monetary per customer and score each 1-5 with NTILE; show 5 customers with the best combined score.

**Q194.** *Business problem:* RFM segments.  
**Task:** Segment customers: Champions (R>=4 and F>=4), Loyal (F>=4), At risk (R<=2 and F>=3), Others; count each.

**Q195.** *Business problem:* Cohort retention.  
**Task:** For customers by first-order month in 2024, show cohort size and how many ordered again in the following month (month 1 retention %), first 6 cohorts.

**Q196.** *Business problem:* Cohort matrix.  
**Task:** Month-offset retention for the 2024-01 cohort: customers active in offsets 0 to 5.

**Q197.** *Business problem:* Funnel.  
**Task:** Order funnel: all orders -> shipped or delivered -> delivered (not returned/cancelled), with step conversion %.

**Q198.** *Business problem:* Gaps and islands.  
**Task:** Find the longest streak of consecutive days with at least one order in 2025.

**Q199.** *Business problem:* Recursive CTE hierarchy.  
**Task:** Show the reporting chain depth: count of employees at each level below employee 1.

**Q200.** *Business problem:* Recursive calendar.  
**Task:** Use a recursive CTE to generate dates 2025-12-25 to 2025-12-31 and attach order counts.

**Q201.** *Business problem:* Median per group.  
**Task:** Median salary by department.

**Q202.** *Business problem:* Outlier detection.  
**Task:** Orders whose total is more than 3 standard deviations above the mean (count).

**Q203.** *Business problem:* Share within group.  
**Task:** Each category's share of revenue within its region (top 6 rows by share).

**Q204.** *Business problem:* Difference from group average.  
**Task:** Employees' salary difference from their department average (top 5 above average).

**Q205.** *Business problem:* Product first and last sale.  
**Task:** First and last sale date per product for 5 products with ids 1-5.

**Q206.** *Business problem:* Customer first order details.  
**Task:** For each of the first 5 customers by id, show the details of their first order (order_id, date, channel).

**Q207.** *Business problem:* Second purchase.  
**Task:** Count customers whose second order happened within 30 days of their first.

**Q208.** *Business problem:* Cumulative customers.  
**Task:** Cumulative number of customers who signed up by month for 2025.

**Q209.** *Business problem:* Percent change vs average.  
**Task:** Months where revenue was more than 15% above the trail_avg 3-month average (before the month).

**Q210.** *Business problem:* Best month per year.  
**Task:** The best revenue month in each year.

**Q211.** *Business problem:* Rank customers within region.  
**Task:** Top 2 customers by revenue in each region.

**Q212.** *Business problem:* Basket value distribution.  
**Task:** Count orders by value deciles (NTILE 10) and the min/max total in each.

**Q213.** *Business problem:* Customer ageing.  
**Task:** Customers by months since last order bucket: 0-3, 4-6, 7-12, 12+ (as of 2025-12-31).

**Q214.** *Business problem:* Contribution to growth.  
**Task:** Contribution of each category to total 2025 vs 2024 revenue growth (percentage points).

**Q215.** *Business problem:* Price band analysis.  
**Task:** Revenue by price band of product (<500, 500-2000, 2000-10000, 10000+).

**Q216.** *Business problem:* Self-join employee comparison.  
**Task:** Employees earning more than their manager (count).

**Q217.** *Business problem:* Second highest.  
**Task:** Second highest salary in the company (no ties handling needed) using DENSE_RANK.

**Q218.** *Business problem:* Nth highest.  
**Task:** Third highest distinct salary in the Engineering department.

**Q219.** *Business problem:* Duplicate removal pattern.  
**Task:** Using ROW_NUMBER find rows that would be deleted if you kept only the earliest payment per order (count of extras).

**Q220.** *Business problem:* Lateral join.  
**Task:** For 3 customers (ids 1-3) show their 2 most recent orders using LATERAL.

**Q221.** *Business problem:* Pivot payments.  
**Task:** Payment amount by method (rows) and status (columns Success/Failed/Refunded).

**Q222.** *Business problem:* Statistical correlation.  
**Task:** Correlation between product price and total units sold across products.

**Q223.** *Business problem:* Regression slope.  
**Task:** Linear trend of monthly orders over 2023-2025: slope (orders per month) using REGR_SLOPE.

**Q224.** *Business problem:* Forecast naive.  
**Task:** Naive forecast: average of the last 3 months' revenue as the next month's estimate.

**Q225.** *Business problem:* Index effect (plan).  
**Task:** Show the plan for finding all orders of customer 100; confirm it uses idx_orders_customer.

**Q226.** *Business problem:* Plan for a join.  
**Task:** Show the plan (no costs) for revenue by category and identify the join types.

**Q227.** *Business problem:* Sargable filters.  
**Task:** Rewrite WHERE EXTRACT(YEAR FROM order_date)=2025 to a range and check both return the same count.

**Q228.** *Business problem:* Materialized view.  
**Task:** Create a materialized view of monthly revenue, query it, then refresh it.

**Q229.** *Business problem:* Transaction with savepoint.  
**Task:** In a transaction update a temp copy, create a savepoint, update again, roll back to the savepoint, and show the final value.

**Q230.** *Business problem:* Upsert.  
**Task:** Demonstrate INSERT ... ON CONFLICT DO UPDATE on a temp table keyed by product_id.

**Q231.** *Business problem:* Data quality audit.  
**Task:** One query that returns counts of: customers without email, orders without ship_date but not cancelled, products with cost > price, employees without manager (excluding the CEO).

**Q232.** *Business problem:* Executive summary.  
**Task:** One row per year with revenue, orders, customers, AOV and YoY revenue growth.

**Q233.** *Business problem:* Churn definition.  
**Task:** Define churned customers as no order in the last 180 days of data (as of 2025-12-31) among customers with 2+ orders; count and share.

**Q234.** *Business problem:* Market basket lift.  
**Task:** Support of the pair (Electronics, Beauty) - share of orders containing both categories.

**Q235.** *Business problem:* Week-over-week.  
**Task:** Weekly orders for the last 4 weeks of 2025 with WoW change.

**Q236.** *Business problem:* Cross-check totals.  
**Task:** Verify that revenue from sales_detail view equals the sum computed directly (difference should be 0).

