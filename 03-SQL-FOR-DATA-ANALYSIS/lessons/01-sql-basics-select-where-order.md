# Lesson 1: SQL Fundamentals - Databases, SELECT, WHERE, ORDER BY, LIMIT

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `01-sql-basics-select-where-order.md`

## 1. Topic introduction
SQL is the language for asking questions of databases. You will learn database vocabulary and the first five clauses you use every day.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Explain tables, rows, columns, data types, primary and foreign keys
- Write SELECT with DISTINCT, WHERE, ORDER BY, LIMIT, OFFSET and aliases
- Use arithmetic, comparison and logical operators
- Use IN, BETWEEN, LIKE, ILIKE, IS NULL

## 3. Prerequisites
Lesson 'SQL setup' in 00-START-HERE and the practice database built with `database/build_db.sh`.

## 4. Concept explanation
**Database concepts.** A *table* stores one kind of thing (customers). A *row* is one record; a *column* is one attribute with a *data type* (INTEGER, NUMERIC, VARCHAR/TEXT, DATE, BOOLEAN, TIMESTAMP). A **primary key** uniquely identifies a row. A **foreign key** points to a primary key in another table (orders.customer_id -> customers.customer_id). **Constraints** (NOT NULL, UNIQUE, CHECK, DEFAULT) protect data quality.

**Order of writing:** `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... LIMIT ...`
**Order the database runs:** FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT. (This is why a WHERE cannot use a column alias.)

**Operators:** arithmetic `+ - * / %`; comparison `= <> != < > <= >=`; logical `AND OR NOT`; `IN (list)`; `BETWEEN a AND b` (inclusive); `LIKE 'A%'` (% any characters, _ one character); `ILIKE` (case-insensitive, PostgreSQL); `IS NULL / IS NOT NULL`. **NULL means unknown**: `NULL = NULL` is not true.
Pagination: `LIMIT 10 OFFSET 20`. Aliases: `price AS "Unit Price"`.

## 5. Why it is important
Every analysis starts with finding and filtering the right rows. Misunderstanding NULL or operator precedence is the top cause of wrong numbers.

## 6. Real-world business example
A manager asks for 'Premium customers in Pune who joined after 2024': one WHERE with three conditions.

## 7. Syntax or formula
SELECT [DISTINCT] columns
FROM table
[WHERE condition]
[ORDER BY column [ASC|DESC]]
[LIMIT n OFFSET m];

## 8. Step-by-step demonstration
**The code**

```sql
SELECT first_name, last_name, city, segment
FROM customers
WHERE city = 'Pune'
  AND segment = 'Premium'
  AND signup_date >= '2024-01-01'
ORDER BY last_name, first_name
LIMIT 5;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT first_name, last_name, city, segment` | Pick four columns. |
| `FROM customers` | From the customers table. |
| `WHERE city = 'Pune'` | Text uses single quotes. |
| `  AND segment = 'Premium'` | Both conditions must be true. |
| `  AND signup_date >= '2024-01-01'` | Dates compare as 'YYYY-MM-DD' text literals. |
| `ORDER BY last_name, first_name` | Sort alphabetically. |
| `LIMIT 5;` | Only the first five rows. |

## 9. Practical exercise
List the 5 most expensive Electronics products (name, price) priced above 20,000.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
 first_name | last_name | city | segment 
------------+-----------+------+---------
 Aditya     | Ansari    | Pune | Premium
 Sneha      | Bhatia    | Pune | Premium
 Farhan     | Gupta     | Pune | Premium
 Suresh     | Gupta     | Pune | Premium
 Sneha      | Singh     | Pune | Premium
(5 rows)
```

**Practical exercise - what your answer should produce:**

```text
        product_name        | unit_price 
----------------------------+------------
 Zenix Headphones 022       |   43059.00
 Pulsar Smart Watch 007     |   40209.00
 Voltix Headphones 006      |   28659.00
 Zenix Wireless Earbuds 026 |   26879.00
 Voltix Smart Watch 027     |   24359.00
(5 rows)
```

## 11. Common mistakes
- Using = NULL instead of IS NULL.
- Mixing AND/OR without brackets.
- Forgetting quotes around text.
- Using OFFSET without ORDER BY.

## 12. Best practices
- Select only needed columns.
- Always ORDER BY when using LIMIT.
- Use half-open date ranges (>= start AND < next day).
- Format SQL with one clause per line.

## 13. Beginner questions
1. What does a primary key guarantee?
2. What does LIMIT do?

## 14. Intermediate questions
1. Difference between WHERE and HAVING?
2. Why is `WHERE col = NULL` wrong?

## 15. Advanced questions
1. Why can't you use a SELECT alias in WHERE in PostgreSQL?

## 16. Interview questions
1. What is a foreign key?
2. LIKE vs ILIKE?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT product_name, unit_price
FROM products
WHERE category = 'Electronics' AND unit_price > 20000
ORDER BY unit_price DESC
LIMIT 5;
```
Filter by category and price, sort high to low, keep five.

**Beginner questions**

1. Each row is unique and not NULL.
2. Restricts the number of rows returned.

**Intermediate questions**

1. WHERE filters rows before grouping; HAVING filters groups after aggregation.
2. Comparing with NULL yields unknown; use IS NULL.

**Advanced questions**

1. WHERE runs before SELECT, so the alias does not exist yet; repeat the expression or use a subquery/CTE.

**Interview questions**

1. A column that references the primary key of another table to enforce relationships.
2. ILIKE ignores case (PostgreSQL).

## 18. Completion checklist
- [ ] I can explain tables, rows, columns, data types, primary and foreign keys
- [ ] I can write SELECT with DISTINCT, WHERE, ORDER BY, LIMIT, OFFSET and aliases
- [ ] I can use arithmetic, comparison and logical operators
- [ ] I can use IN, BETWEEN, LIKE, ILIKE, IS NULL
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
