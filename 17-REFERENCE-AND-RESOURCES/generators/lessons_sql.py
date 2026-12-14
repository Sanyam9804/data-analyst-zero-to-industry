from lessonlib import mk
M = "03-SQL-FOR-DATA-ANALYSIS"
P = "Lesson 'SQL setup' in 00-START-HERE and the practice database built with `database/build_db.sh`."
LESSONS = [
mk(M, "sql-basics-select-where-order", "Lesson 1: SQL Fundamentals - Databases, SELECT, WHERE, ORDER BY, LIMIT",
 "SQL is the language for asking questions of databases. You will learn database vocabulary and the first five clauses you use every day.",
 ["Explain tables, rows, columns, data types, primary and foreign keys", "Write SELECT with DISTINCT, WHERE, ORDER BY, LIMIT, OFFSET and aliases", "Use arithmetic, comparison and logical operators", "Use IN, BETWEEN, LIKE, ILIKE, IS NULL"],
 """
**Database concepts.** A *table* stores one kind of thing (customers). A *row* is one record; a *column* is one attribute with a *data type* (INTEGER, NUMERIC, VARCHAR/TEXT, DATE, BOOLEAN, TIMESTAMP). A **primary key** uniquely identifies a row. A **foreign key** points to a primary key in another table (orders.customer_id -> customers.customer_id). **Constraints** (NOT NULL, UNIQUE, CHECK, DEFAULT) protect data quality.

**Order of writing:** `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... LIMIT ...`
**Order the database runs:** FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT. (This is why a WHERE cannot use a column alias.)

**Operators:** arithmetic `+ - * / %`; comparison `= <> != < > <= >=`; logical `AND OR NOT`; `IN (list)`; `BETWEEN a AND b` (inclusive); `LIKE 'A%'` (% any characters, _ one character); `ILIKE` (case-insensitive, PostgreSQL); `IS NULL / IS NOT NULL`. **NULL means unknown**: `NULL = NULL` is not true.
Pagination: `LIMIT 10 OFFSET 20`. Aliases: `price AS "Unit Price"`.""",
 "Every analysis starts with finding and filtering the right rows. Misunderstanding NULL or operator precedence is the top cause of wrong numbers.",
 "A manager asks for 'Premium customers in Pune who joined after 2024': one WHERE with three conditions.",
 "SELECT [DISTINCT] columns\nFROM table\n[WHERE condition]\n[ORDER BY column [ASC|DESC]]\n[LIMIT n OFFSET m];",
 [("SELECT first_name, last_name, city, segment", "Pick four columns."), ("FROM customers", "From the customers table."), ("WHERE city = 'Pune'", "Text uses single quotes."), ("  AND segment = 'Premium'", "Both conditions must be true."), ("  AND signup_date >= '2024-01-01'", "Dates compare as 'YYYY-MM-DD' text literals."), ("ORDER BY last_name, first_name", "Sort alphabetically."), ("LIMIT 5;", "Only the first five rows.")],
 "List the 5 most expensive Electronics products (name, price) priced above 20,000.", "SELECT product_name, unit_price\nFROM products\nWHERE category = 'Electronics' AND unit_price > 20000\nORDER BY unit_price DESC\nLIMIT 5;", "Filter by category and price, sort high to low, keep five.",
 ["Using = NULL instead of IS NULL.", "Mixing AND/OR without brackets.", "Forgetting quotes around text.", "Using OFFSET without ORDER BY."],
 ["Select only needed columns.", "Always ORDER BY when using LIMIT.", "Use half-open date ranges (>= start AND < next day).", "Format SQL with one clause per line."],
 [("What does a primary key guarantee?", "Each row is unique and not NULL."), ("What does LIMIT do?", "Restricts the number of rows returned.")],
 [("Difference between WHERE and HAVING?", "WHERE filters rows before grouping; HAVING filters groups after aggregation."), ("Why is `WHERE col = NULL` wrong?", "Comparing with NULL yields unknown; use IS NULL.")],
 [("Why can't you use a SELECT alias in WHERE in PostgreSQL?", "WHERE runs before SELECT, so the alias does not exist yet; repeat the expression or use a subquery/CTE.")],
 [("What is a foreign key?", "A column that references the primary key of another table to enforce relationships."), ("LIKE vs ILIKE?", "ILIKE ignores case (PostgreSQL).")], prereq=P),

mk(M, "sql-ddl-dml", "Lesson 2: CREATE, ALTER, DROP, INSERT, UPDATE, DELETE (and Transactions)",
 "Analysts mostly read data, but you must know how tables are built and changed, and how to experiment safely with transactions.",
 ["Create tables with data types, keys and constraints", "Insert, update and delete rows safely", "ALTER and DROP tables", "Use BEGIN / COMMIT / ROLLBACK"],
 """
- `CREATE TABLE name (col type constraints, ...)`; `ALTER TABLE name ADD COLUMN ...`; `DROP TABLE name`.
- `INSERT INTO t (cols) VALUES (...), (...)`; `UPDATE t SET col = value WHERE ...`; `DELETE FROM t WHERE ...`.
- **Always run the matching SELECT with the same WHERE before UPDATE/DELETE.**
- **Transactions** group statements: `BEGIN; ... COMMIT;` keeps them, `ROLLBACK;` undoes them. PostgreSQL DDL is transactional too, which makes practice safe.
- Useful: `SERIAL`/`GENERATED AS IDENTITY` auto-numbers; `DEFAULT CURRENT_DATE`; `ON CONFLICT DO UPDATE` (upsert); `TRUNCATE` empties a table quickly.""",
 "A single UPDATE without WHERE can corrupt a whole table; knowing transactions and previews prevents disasters.",
 "A pricing analyst tests a 10% price rise on a temp copy of products before the real change is approved.",
 "CREATE TABLE t (id SERIAL PRIMARY KEY, name TEXT NOT NULL, price NUMERIC(10,2) CHECK (price >= 0));\nINSERT INTO t (name, price) VALUES ('A', 10);\nUPDATE t SET price = price * 1.1 WHERE id = 1;\nDELETE FROM t WHERE id = 1;",
 [("CREATE TEMP TABLE promo (product_id INT PRIMARY KEY, discount INT CHECK (discount BETWEEN 0 AND 50));", "A scratch table that disappears at session end, with a key and a rule."), ("INSERT INTO promo VALUES (1, 10), (2, 20), (3, 30);", "Add three rows."), ("UPDATE promo SET discount = discount + 5 WHERE product_id = 2;", "Change one row only (note the WHERE)."), ("DELETE FROM promo WHERE discount > 25;", "Remove rows above 25."), ("SELECT * FROM promo ORDER BY product_id;", "See what is left.")],
 "Create a temp table `targets(region text, target numeric)`, insert targets for North 100, South 200, then raise every target by 10% and select the rows.", "CREATE TEMP TABLE targets (region TEXT, target NUMERIC);\nINSERT INTO targets VALUES ('North', 100), ('South', 200);\nUPDATE targets SET target = target * 1.10;\nSELECT * FROM targets ORDER BY region;", "UPDATE without WHERE is intentional here (all rows).",
 ["UPDATE/DELETE without WHERE.", "Inserting without listing columns (breaks when columns change).", "Using wrong data types (text for numbers)."],
 ["Test on temp tables.", "Use transactions for multi-step changes.", "Keep a backup before bulk changes.", "Name constraints meaningfully."],
 [("What does ROLLBACK do?", "Discards all changes made in the current transaction."), ("What is the difference between DELETE and DROP?", "DELETE removes rows; DROP removes the table itself.")],
 [("What is an upsert?", "INSERT ... ON CONFLICT DO UPDATE: insert new rows and update existing ones by key.")], [("Why use TRUNCATE instead of DELETE for all rows?", "It is much faster and resets storage, but cannot be filtered and has different locking/trigger behaviour.")],
 [("What is a transaction?", "A group of statements that succeed or fail together (ACID)."), ("Name SQL command categories.", "DDL (CREATE/ALTER/DROP), DML (INSERT/UPDATE/DELETE), DQL (SELECT), TCL (COMMIT/ROLLBACK).")]),

mk(M, "sql-aggregation", "Lesson 3: Aggregate Functions, GROUP BY and HAVING",
 "Aggregation turns thousands of rows into the summaries that stakeholders read: totals, averages, counts per group.",
 ["Use COUNT, SUM, AVG, MIN, MAX", "Group results with GROUP BY and filter groups with HAVING", "Count distinct values", "Use FILTER for conditional aggregates"],
 """
- `COUNT(*)` counts rows; `COUNT(col)` counts non-NULL; `COUNT(DISTINCT col)` counts unique values. `SUM`, `AVG`, `MIN`, `MAX` ignore NULLs.
- `GROUP BY a, b` makes one output row per combination; every selected column is either grouped or aggregated.
- `HAVING` filters on aggregated values (`HAVING COUNT(*) > 10`).
- **FILTER**: `COUNT(*) FILTER (WHERE status='Returned')` is a clean conditional aggregate (portable alternative: `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`).
- Avoid integer division: `100.0 * a / b`.
- A pitfall: joining before aggregating can duplicate rows and inflate sums ("fan-out"). Aggregate at the right grain.""",
 "Almost every business metric (revenue by region, orders per month) is an aggregation.", "Weekly MIS: orders and revenue by channel for the last quarter.",
 "SELECT group_col, COUNT(*), SUM(x), AVG(x)\nFROM t\nWHERE row_filter\nGROUP BY group_col\nHAVING aggregate_filter\nORDER BY 2 DESC;",
 [("SELECT channel,", "One row per channel."), ("       COUNT(*) AS orders,", "Number of orders."), ("       COUNT(DISTINCT customer_id) AS customers,", "Unique customers who ordered."), ("       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 1) AS return_pct", "Return rate within each channel."), ("FROM orders", "Source table."), ("GROUP BY channel", "Define the groups."), ("HAVING COUNT(*) > 100", "Keep only channels with more than 100 orders."), ("ORDER BY orders DESC;", "Biggest first.")],
 "For each acquisition channel, count customers and show the share of all customers (1 decimal).", "SELECT acquisition_channel, COUNT(*) AS customers,\n       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct\nFROM customers\nGROUP BY acquisition_channel\nORDER BY customers DESC;", "SUM(COUNT(*)) OVER () uses a window over the grouped rows to get the grand total (see window lesson).",
 ["Selecting a column that is neither grouped nor aggregated (error).", "Using WHERE when you need HAVING.", "Averaging averages instead of weighting.", "Fan-out from joining one-to-many before SUM."],
 ["Aggregate to the grain you need, then join.", "Name every aggregate with an alias.", "Sanity check totals against the table total."],
 [("COUNT(*) vs COUNT(col)?", "COUNT(*) counts rows; COUNT(col) skips NULLs."), ("What does HAVING do?", "Filters groups after aggregation.")],
 [("How do you count orders per month?", "GROUP BY DATE_TRUNC('month', order_date) with COUNT(*).")], [("Why can SUM double-count after a join?", "A one-to-many join repeats parent rows; aggregate the child table first or use DISTINCT carefully.")],
 [("Write a query for customers with more than 5 orders.", "SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id HAVING COUNT(*) > 5;"), ("WHERE vs HAVING?", "Row filter before grouping vs group filter after.")]),

mk(M, "sql-joins", "Lesson 4: Joins (INNER, LEFT, RIGHT, FULL, CROSS, SELF, multi-table)",
 "Joins combine tables using keys. Most real questions need at least two tables.",
 ["Explain how each join type behaves", "Write multi-table joins", "Use LEFT JOIN anti-joins to find missing rows", "Write self joins"],
 """
| Join | Keeps |
|---|---|
| `INNER JOIN` | only matching rows |
| `LEFT JOIN` | all left rows + matches (NULL if none) |
| `RIGHT JOIN` | all right rows + matches |
| `FULL OUTER JOIN` | all rows from both |
| `CROSS JOIN` | every pair (no condition) |
| self join | a table joined to itself with different aliases (employee -> manager) |

Syntax: `FROM a JOIN b ON a.id = b.a_id` or `USING (id)` when names match. Chain more joins for star schemas: `orders -> customers`, `sales -> products`.
**Anti-join** (rows with no match): `LEFT JOIN ... WHERE right.key IS NULL` or `NOT EXISTS`.
**Fan-out check:** after joining, compare row counts.""",
 "Facts (orders, sales) live apart from dimensions (customers, products); joins are how you analyse them together.", "Revenue by customer region = sales JOIN orders JOIN customers.",
 "SELECT ...\nFROM a\nJOIN b ON b.a_id = a.id\nLEFT JOIN c ON c.id = b.c_id\nWHERE ...;",
 [("SELECT c.region, COUNT(DISTINCT o.customer_id) AS buyers, COUNT(*) AS orders", "Regions with distinct buyers and order counts."), ("FROM customers c", "Start from customers (left side)."), ("LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status <> 'Cancelled'", "Keep all customers; attach only non-cancelled orders (the condition goes in ON to preserve the LEFT JOIN)."), ("GROUP BY c.region ORDER BY c.region;", "Per region. COUNT(*) counts customers with no orders as 1 row - see exercise.")],
 "Count customers per region who have NEVER ordered (anti-join).", "SELECT c.region, COUNT(*) AS never_ordered\nFROM customers c\nLEFT JOIN orders o ON o.customer_id = c.customer_id\nWHERE o.order_id IS NULL\nGROUP BY c.region\nORDER BY c.region;", "Customers with no match have NULL order_id on the right side.",
 ["Putting right-table filters in WHERE of a LEFT JOIN (turns it into an INNER JOIN).", "Forgetting the ON condition (accidental CROSS JOIN).", "Not checking duplicate keys.", "Ambiguous column names (qualify with alias)."],
 ["Alias tables short and consistent.", "Join on keys, not names.", "Check row counts before/after."],
 [("INNER vs LEFT join?", "INNER keeps matches only; LEFT keeps all left rows."), ("What is a self join?", "Joining a table to itself, e.g., employees to their managers.")],
 [("How to find customers without orders?", "LEFT JOIN orders and WHERE orders.id IS NULL, or NOT EXISTS.")], [("Why does a WHERE on the right table break a LEFT JOIN?", "NULL rows fail the condition and are removed; put the condition in ON.")],
 [("Explain joins to a non-technical person.", "Matching rows from two lists by an ID, optionally keeping unmatched rows from one side."), ("What is a CROSS JOIN used for?", "Generating combinations, e.g., all regions x all months for a complete grid.")]),

mk(M, "sql-case-subqueries-cte", "Lesson 5: CASE WHEN, Subqueries, UNION, CTEs, Views and Temp Tables",
 "Intermediate SQL tools that let you build multi-step logic readably.",
 ["Create labels and buckets with CASE WHEN", "Write scalar, IN, EXISTS and correlated subqueries", "Combine results with UNION / UNION ALL", "Use CTEs (also multiple), views and temporary tables", "Handle NULLs with COALESCE/NULLIF"],
 """
- **CASE WHEN** `CASE WHEN cond THEN a WHEN cond2 THEN b ELSE c END` for rules and bands.
- **Subquery**: a query inside another: scalar `(SELECT AVG(x) ...)`, `IN (SELECT ...)`, `EXISTS (SELECT 1 ...)`, or in FROM as a derived table. **Correlated**: references the outer row.
- **UNION** (distinct) / **UNION ALL** (keep all). Columns must match in number and type. INTERSECT / EXCEPT are set operations.
- **CTE**: `WITH name AS (...)` - name a step; chain several with commas; makes SQL read top to bottom.
- **View**: saved query (`CREATE VIEW`). **Temp table**: stores intermediate results for your session.
- **NULL handling:** `COALESCE(a, b, 0)` first non-null; `NULLIF(a, 0)` returns NULL when a=0 (avoid divide-by-zero).""",
 "Business rules (segments, bands) and multi-step metrics need these tools; CTEs are expected in interviews.", "Customer tiers: Gold if lifetime revenue >= 50,000; computed per customer in one CTE, labelled with CASE.",
 "WITH step1 AS (SELECT ...), step2 AS (SELECT ... FROM step1) SELECT ... FROM step2;\nCASE WHEN x < 10 THEN 'Low' WHEN x < 50 THEN 'Mid' ELSE 'High' END",
 [("WITH spend AS (", "Step 1: per-customer revenue."), ("  SELECT o.customer_id, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS total", "Revenue formula."), ("  FROM orders o JOIN sales s USING (order_id)", "Join order headers to lines."), ("  WHERE o.status <> 'Cancelled' GROUP BY o.customer_id", "Valid orders only."), (")", "End of CTE."), ("SELECT CASE WHEN total >= 50000 THEN 'Gold' WHEN total >= 20000 THEN 'Silver' ELSE 'Bronze' END AS tier,", "Label tiers."), ("       COUNT(*) AS customers, ROUND(AVG(total)) AS avg_spend", "Summarise each tier."), ("FROM spend GROUP BY 1 ORDER BY MIN(total) DESC;", "Order from highest tier.")],
 "Using a CTE, list how many products are above vs below the average price of their own category.", "WITH avgp AS (SELECT category, AVG(unit_price) AS a FROM products GROUP BY category)\nSELECT CASE WHEN p.unit_price > avgp.a THEN 'Above' ELSE 'At or below' END AS position, COUNT(*) AS products\nFROM products p JOIN avgp USING (category)\nGROUP BY 1 ORDER BY 1;", "The CTE gives each category's average; CASE compares each product to it.",
 ["Overlapping CASE branches order.", "Using UNION when UNION ALL is intended (slower and removes rows).", "NOT IN with NULLs in the subquery (returns nothing).", "Referencing a CTE before defining it."],
 ["Name CTEs by what they hold.", "Prefer EXISTS over IN for large subqueries.", "Use views for shared logic."],
 [("What does COALESCE do?", "Returns the first non-NULL argument."), ("UNION vs UNION ALL?", "UNION removes duplicates; UNION ALL keeps them.")],
 [("What is a correlated subquery?", "A subquery that uses columns of the outer query and is evaluated per outer row.")], [("Why can NOT IN fail with NULLs?", "If the list contains a NULL, the comparison is unknown for every row, so no rows match; use NOT EXISTS.")],
 [("CTE vs subquery vs temp table?", "CTE: readable named step; subquery: inline; temp table: stored and reusable, can be indexed."), ("What is a view?", "A stored query that behaves like a table but holds no data (unless materialized).")]),

mk(M, "sql-window-functions", "Lesson 6: Window Functions (ROW_NUMBER, RANK, LAG, LEAD, running totals, moving averages)",
 "Window functions calculate across related rows without collapsing them - the key to rankings, growth rates and running totals.",
 ["Write OVER (PARTITION BY ... ORDER BY ...)", "Use ROW_NUMBER, RANK, DENSE_RANK, NTILE", "Use LAG/LEAD, FIRST_VALUE/LAST_VALUE", "Build running totals and moving averages with frames", "Know that windows run after WHERE/GROUP BY"],
 """
`function() OVER (PARTITION BY group ORDER BY sort ROWS BETWEEN ... )`
- **PARTITION BY** splits rows into groups (like GROUP BY, but rows stay). **ORDER BY** orders within the partition.
- Ranking: `ROW_NUMBER` (1,2,3), `RANK` (1,1,3), `DENSE_RANK` (1,1,2), `NTILE(n)` (buckets).
- Offsets: `LAG(x, n)` previous, `LEAD(x, n)` next.
- `FIRST_VALUE`, `LAST_VALUE` (needs frame `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`).
- Aggregates as windows: `SUM(x) OVER (ORDER BY d)` running total; `AVG(x) OVER (ORDER BY d ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` 3-row moving average; `SUM(x) OVER ()` grand total.
- You cannot filter on a window result in the same query level: wrap in a CTE/subquery, then WHERE.""",
 "Top-N per group, growth vs last month, YTD, retention and rankings are all window functions - the most-tested advanced SQL topic.", "Month-over-month revenue growth: LAG(revenue) OVER (ORDER BY month).",
 "SUM(x) OVER (PARTITION BY g ORDER BY d)\nROW_NUMBER() OVER (PARTITION BY g ORDER BY x DESC)\nLAG(x, 1) OVER (ORDER BY d)",
 [("WITH m AS (", "Monthly revenue step."), ("  SELECT DATE_TRUNC('month', o.order_date)::date AS month, SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS revenue", "Revenue per month."), ("  FROM orders o JOIN sales s USING (order_id) WHERE o.status <> 'Cancelled' GROUP BY 1", "Valid orders, grouped by month."), (")", "End of CTE."), ("SELECT month, ROUND(revenue) AS revenue,", "Show the month and revenue."), ("       ROUND(100*(revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS mom_pct,", "Growth vs the previous row (month)."), ("       ROUND(SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month) ORDER BY month)) AS ytd", "Running total that restarts each year.") , ("FROM m ORDER BY month DESC LIMIT 6;", "Latest six months.")],
 "Rank all employees by salary within their department and show the top 2 per department with department name.", "SELECT department_name, first_name, last_name, salary, rn\nFROM (\n  SELECT d.department_name, e.first_name, e.last_name, e.salary,\n         ROW_NUMBER() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC, e.employee_id) AS rn\n  FROM employees e JOIN departments d USING (department_id)\n) t\nWHERE rn <= 2\nORDER BY department_name, rn;", "ROW_NUMBER inside a subquery, filter outside.",
 ["Filtering on a window function in WHERE.", "Forgetting ORDER BY inside OVER for running totals.", "LAST_VALUE with the default frame.", "Using ROW_NUMBER when ties should share rank."],
 ["Make windows deterministic (add a tie-breaker).", "Compute windows in a CTE then filter.", "Name the window with WINDOW w AS (...) when reused."],
 [("What does PARTITION BY do?", "Splits rows into independent groups for the window calculation."), ("RANK vs DENSE_RANK?", "RANK leaves gaps after ties; DENSE_RANK does not.")],
 [("How do you compute a running total?", "SUM(x) OVER (ORDER BY date).")], [("How do you get the top 3 per group?", "ROW_NUMBER/RANK in a subquery then filter rn <= 3.")],
 [("Explain window vs aggregate functions.", "Aggregates collapse rows into one per group; windows keep every row and add a computed column."), ("Find the second highest salary.", "DENSE_RANK() OVER (ORDER BY salary DESC) = 2 in a subquery.")]),

mk(M, "sql-dates-strings-nulls", "Lesson 7: Date, String and NULL Functions in PostgreSQL",
 "Real data needs date arithmetic, text cleaning and careful NULL handling.",
 ["Use EXTRACT, DATE_TRUNC, TO_CHAR, AGE, INTERVAL", "Use string functions: LENGTH, LEFT, SPLIT_PART, REPLACE, TRIM, UPPER, ||", "Handle NULLs with COALESCE, NULLIF, IS DISTINCT FROM", "Cast types with ::"],
 """
**Dates:** `CURRENT_DATE`, `EXTRACT(YEAR FROM d)`, `DATE_TRUNC('month', d)`, `d + 7`, `d2 - d1` (days), `d + INTERVAL '1 month'`, `AGE(d2, d1)`, `TO_CHAR(d, 'YYYY-MM')`, `generate_series(start, end, step)` for calendars.
**Strings:** `LENGTH`, `LOWER/UPPER`, `TRIM`, `LEFT/RIGHT`, `SUBSTRING(t FROM 1 FOR 3)`, `SPLIT_PART(t, '@', 2)`, `REPLACE`, `POSITION`, `a || b`, `CONCAT_WS(', ', a, b)`; regex `~`, `REGEXP_REPLACE`.
**NULL:** `COALESCE`, `NULLIF`, `IS DISTINCT FROM` (null-safe comparison). `COUNT(*)` vs `COUNT(col)`.
**Casting:** `value::INTEGER`, `CAST(value AS NUMERIC)`.""",
 "Time-series and cleaning tasks fill analysts' days.", "Monthly trend report: DATE_TRUNC('month', order_date).",
 "DATE_TRUNC('month', d)::date   EXTRACT(DOW FROM d)   SPLIT_PART(email, '@', 2)   COALESCE(x, 0)",
 [("SELECT DATE_TRUNC('month', order_date)::date AS month,", "Round each date down to its month start."), ("       TO_CHAR(order_date, 'Mon YYYY') AS label,", "A readable label (not for sorting)."), ("       COUNT(*) AS orders", "Orders in the month."), ("FROM orders", "Source."), ("WHERE order_date >= DATE '2025-01-01' AND order_date < DATE '2025-04-01'", "First quarter of 2025."), ("GROUP BY 1, 2 ORDER BY 1;", "Group by month and label; sort by month.")],
 "Show the number of customers per email domain (text after @), ignoring customers with no email, top 3.", "SELECT SPLIT_PART(email, '@', 2) AS domain, COUNT(*) AS customers\nFROM customers\nWHERE email IS NOT NULL\nGROUP BY 1\nORDER BY customers DESC\nLIMIT 3;", "SPLIT_PART extracts the domain.",
 ["Sorting months by their text label (Apr comes first alphabetically).", "Using BETWEEN with timestamps and missing the last day.", "Integer division of day counts.", "Comparing text dates in different formats."],
 ["Store dates as DATE/TIMESTAMP.", "Use DATE_TRUNC for periods.", "Use ISO format for literals."],
 [("What does DATE_TRUNC('month', d) return?", "The first day of d's month."), ("How do you add a month?", "d + INTERVAL '1 month'.")],
 [("How do you get the weekday name?", "TO_CHAR(d, 'Day') or EXTRACT(ISODOW ...).")], [("IS DISTINCT FROM vs <>?", "IS DISTINCT FROM treats NULL as a comparable value; <> returns NULL if either side is NULL.")],
 [("How do you calculate age?", "AGE(CURRENT_DATE, birth_date) or EXTRACT(YEAR FROM AGE(...)).")]),

mk(M, "sql-advanced-recursive-percentiles", "Lesson 8: Advanced SQL - Recursive CTEs, Percentiles, Pivots, Cohorts",
 "Patterns that separate strong analysts: hierarchies, medians, conditional pivots, cohort retention and funnels.",
 ["Write a recursive CTE", "Compute medians and percentiles", "Pivot with conditional aggregation", "Build a cohort retention table", "Compute funnels and gaps"],
 """
- **Recursive CTE:** `WITH RECURSIVE t AS (anchor UNION ALL recursive_part JOIN t ...)`: walks hierarchies (org charts) and builds sequences.
- **Percentiles:** `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY x)` (median, interpolated), `PERCENTILE_DISC`.
- **Pivot:** `COUNT(*) FILTER (WHERE col = 'x')` per column.
- **Cohorts:** cohort = period of first activity; offset = months since cohort; retention = active customers in offset / cohort size.
- **Funnel:** counts surviving each step, with step and overall conversion.
- **Gaps and islands:** `date - ROW_NUMBER()` identifies consecutive runs.""",
 "These patterns appear in senior interviews and real product analytics.", "Retention analysis of customers by first-order month.",
 "WITH RECURSIVE t AS (SELECT ... UNION ALL SELECT ... FROM t JOIN ...) SELECT * FROM t;",
 [("WITH RECURSIVE tree AS (", "Begin recursive CTE."), ("  SELECT employee_id, manager_id, 0 AS depth FROM employees WHERE manager_id IS NULL", "Anchor: the top of the hierarchy."), ("  UNION ALL", "Append the recursive step."), ("  SELECT e.employee_id, e.manager_id, t.depth + 1", "Each employee is one level deeper than the manager."), ("  FROM employees e JOIN tree t ON e.manager_id = t.employee_id", "Find reports of rows found so far."), (")", "End."), ("SELECT depth, COUNT(*) AS employees FROM tree GROUP BY depth ORDER BY depth;", "People per level of the hierarchy.")],
 "Compute the median and 90th percentile of order shipping cost for orders with paid shipping (cost > 0).", "SELECT PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY shipping_cost) AS median_cost,\n       PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY shipping_cost) AS p90_cost\nFROM orders\nWHERE shipping_cost > 0;", "Ordered-set aggregates.",
 ["Infinite recursion (no termination condition).", "Cohort offsets computed with day division.", "Using AVG when median is better for skewed data."],
 ["Test recursive queries with LIMIT.", "Define cohort and retention in writing first."],
 [("What is a recursive CTE for?", "Hierarchies and repeated steps.")], [("Median vs average?", "Median resists outliers.")], [("Define cohort retention.", "Share of a cohort still active n periods after start.")], [("How would you find consecutive login days?", "Gaps-and-islands: date minus ROW_NUMBER.")]),

mk(M, "sql-performance-indexes-plans", "Lesson 9: Query Optimization, Indexes, Execution Plans and Transactions",
 "Writing correct SQL comes first, but analysts must also keep queries fast and understand what the database does.",
 ["Read EXPLAIN output", "Explain how indexes work and when they help", "Write sargable conditions", "Apply optimisation rules", "Explain ACID transactions"],
 """
- `EXPLAIN` shows the plan; `EXPLAIN ANALYZE` runs it and shows real time. Nodes: **Seq Scan** (reads all rows), **Index Scan**, **Bitmap Heap Scan**, **Hash Join / Nested Loop / Merge Join**, **HashAggregate / GroupAggregate**, **Sort**.
- **Index** = sorted lookup structure (B-tree). It speeds WHERE/JOIN/ORDER BY on its columns, costs storage and slows writes. PostgreSQL does not auto-index foreign keys.
- **Sargable:** write conditions so an index can be used: `order_date >= '2025-01-01' AND order_date < '2026-01-01'` not `EXTRACT(YEAR FROM order_date) = 2025`.
- **Rules:** filter early, select only needed columns, avoid SELECT *, avoid functions on indexed columns, prefer EXISTS to IN for big sets, aggregate before joining, use LIMIT while exploring, ANALYZE after bulk loads.
- **Transactions (ACID):** Atomic, Consistent, Isolated, Durable.""",
 "Slow dashboards and timeouts are common; interviewers ask how you would speed up a slow query.", "A dashboard query took 40 s; adding an index on orders(customer_id) and using a date range cut it to 0.4 s.",
 "EXPLAIN (ANALYZE, BUFFERS) SELECT ...;\nCREATE INDEX idx_name ON table (column);",
 [("EXPLAIN (COSTS OFF)", "Show the plan without cost numbers (stable output)."), ("SELECT * FROM orders WHERE customer_id = 100;", "A lookup by customer."), ("-- Expect: Bitmap Heap Scan / Index Scan using idx_orders_customer", "The index on customer_id is used rather than scanning all 12,000 rows.")],
 "Show the plan for orders in January 2025 using a date range and say which index (if any) is used.", "EXPLAIN (COSTS OFF)\nSELECT COUNT(*) FROM orders\nWHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';", "idx_orders_date supports the range; for a tiny table the planner may still choose a sequential scan - cost decides.",
 ["Indexing every column.", "Trusting plans on tiny tables.", "Wrapping columns in functions.", "SELECT * on wide tables."],
 ["Look at the plan before guessing.", "Test on realistic volumes.", "Document why each index exists."],
 [("What is an index?", "A sorted structure that lets the database find rows without scanning the whole table.")], [("What does EXPLAIN ANALYZE do?", "Executes the query and reports actual timing and row counts.")],
 [("Why might PostgreSQL ignore an index?", "Because most rows match, the table is small, statistics are stale, or the condition is not sargable.")],
 [("How would you speed up a slow query?", "Read the plan, add/adjust indexes, filter early, remove unnecessary columns/joins, pre-aggregate, rewrite non-sargable filters."), ("What is ACID?", "Atomicity, Consistency, Isolation, Durability.")]),
]
