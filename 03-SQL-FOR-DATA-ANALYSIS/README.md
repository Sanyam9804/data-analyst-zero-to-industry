# Level 3 - SQL for Data Analysis (PostgreSQL)

SQL from zero to advanced on a realistic retail database. 9 lessons plus 236 executed practice questions (90 beginner, 86 intermediate, 60 advanced), interview questions and case studies.

## Lessons (follow in order)
1. [Lesson 1: SQL Fundamentals - Databases, SELECT, WHERE, ORDER BY, LIMIT](lessons/01-sql-basics-select-where-order.md)
2. [Lesson 2: CREATE, ALTER, DROP, INSERT, UPDATE, DELETE (and Transactions)](lessons/02-sql-ddl-dml.md)
3. [Lesson 3: Aggregate Functions, GROUP BY and HAVING](lessons/03-sql-aggregation.md)
4. [Lesson 4: Joins (INNER, LEFT, RIGHT, FULL, CROSS, SELF, multi-table)](lessons/04-sql-joins.md)
5. [Lesson 5: CASE WHEN, Subqueries, UNION, CTEs, Views and Temp Tables](lessons/05-sql-case-subqueries-cte.md)
6. [Lesson 6: Window Functions (ROW_NUMBER, RANK, LAG, LEAD, running totals, moving averages)](lessons/06-sql-window-functions.md)
7. [Lesson 7: Date, String and NULL Functions in PostgreSQL](lessons/07-sql-dates-strings-nulls.md)
8. [Lesson 8: Advanced SQL - Recursive CTEs, Percentiles, Pivots, Cohorts](lessons/08-sql-advanced-recursive-percentiles.md)
9. [Lesson 9: Query Optimization, Indexes, Execution Plans and Transactions](lessons/09-sql-performance-indexes-plans.md)

## Practice database
```bash
cd 03-SQL-FOR-DATA-ANALYSIS/database
./build_db.sh shopsphere      # needs a running PostgreSQL and permission to create a database
psql -d shopsphere -c "SET search_path TO shop; SELECT COUNT(*) FROM orders;"
```
Tables: `departments, employees, customers, products, orders, sales, payments, inventory` plus view `sales_detail`. See `15-PRACTICE-LAB/datasets/DATA_DICTIONARY.md`.

## Question bank (separate files)
- Questions only: [questions/sql_questions.md](questions/sql_questions.md)
- Answer keys: [beginner](answers/sql_answers_beginner.md) | [intermediate](answers/sql_answers_intermediate.md) | [advanced](answers/sql_answers_advanced.md)
- Interview questions: [interview/sql_interview_questions.md](interview/sql_interview_questions.md)
- Business case studies: [case-studies/](case-studies/)

Every answer-key query was executed on PostgreSQL 18 when the repo was built and the displayed output is the real result.

