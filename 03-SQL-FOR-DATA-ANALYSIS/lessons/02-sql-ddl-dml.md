# Lesson 2: CREATE, ALTER, DROP, INSERT, UPDATE, DELETE (and Transactions)

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `02-sql-ddl-dml.md`

## 1. Topic introduction
Analysts mostly read data, but you must know how tables are built and changed, and how to experiment safely with transactions.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create tables with data types, keys and constraints
- Insert, update and delete rows safely
- ALTER and DROP tables
- Use BEGIN / COMMIT / ROLLBACK

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- `CREATE TABLE name (col type constraints, ...)`; `ALTER TABLE name ADD COLUMN ...`; `DROP TABLE name`.
- `INSERT INTO t (cols) VALUES (...), (...)`; `UPDATE t SET col = value WHERE ...`; `DELETE FROM t WHERE ...`.
- **Always run the matching SELECT with the same WHERE before UPDATE/DELETE.**
- **Transactions** group statements: `BEGIN; ... COMMIT;` keeps them, `ROLLBACK;` undoes them. PostgreSQL DDL is transactional too, which makes practice safe.
- Useful: `SERIAL`/`GENERATED AS IDENTITY` auto-numbers; `DEFAULT CURRENT_DATE`; `ON CONFLICT DO UPDATE` (upsert); `TRUNCATE` empties a table quickly.

## 5. Why it is important
A single UPDATE without WHERE can corrupt a whole table; knowing transactions and previews prevents disasters.

## 6. Real-world business example
A pricing analyst tests a 10% price rise on a temp copy of products before the real change is approved.

## 7. Syntax or formula
CREATE TABLE t (id SERIAL PRIMARY KEY, name TEXT NOT NULL, price NUMERIC(10,2) CHECK (price >= 0));
INSERT INTO t (name, price) VALUES ('A', 10);
UPDATE t SET price = price * 1.1 WHERE id = 1;
DELETE FROM t WHERE id = 1;

## 8. Step-by-step demonstration
**The code**

```sql
CREATE TEMP TABLE promo (product_id INT PRIMARY KEY, discount INT CHECK (discount BETWEEN 0 AND 50));
INSERT INTO promo VALUES (1, 10), (2, 20), (3, 30);
UPDATE promo SET discount = discount + 5 WHERE product_id = 2;
DELETE FROM promo WHERE discount > 25;
SELECT * FROM promo ORDER BY product_id;
```

**Line by line**

| Line | What it does |
|---|---|
| `CREATE TEMP TABLE promo (product_id INT PRIMARY KEY, discount INT CHECK (discount BETWEEN 0 AND 50));` | A scratch table that disappears at session end, with a key and a rule. |
| `INSERT INTO promo VALUES (1, 10), (2, 20), (3, 30);` | Add three rows. |
| `UPDATE promo SET discount = discount + 5 WHERE product_id = 2;` | Change one row only (note the WHERE). |
| `DELETE FROM promo WHERE discount > 25;` | Remove rows above 25. |
| `SELECT * FROM promo ORDER BY product_id;` | See what is left. |

## 9. Practical exercise
Create a temp table `targets(region text, target numeric)`, insert targets for North 100, South 200, then raise every target by 10% and select the rows.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
CREATE TABLE
INSERT 0 3
UPDATE 1
DELETE 1
 product_id | discount 
------------+----------
          1 |       10
          2 |       25
(2 rows)
```

**Practical exercise - what your answer should produce:**

```text
CREATE TABLE
INSERT 0 2
UPDATE 2
 region | target 
--------+--------
 North  | 110.00
 South  | 220.00
(2 rows)
```

## 11. Common mistakes
- UPDATE/DELETE without WHERE.
- Inserting without listing columns (breaks when columns change).
- Using wrong data types (text for numbers).

## 12. Best practices
- Test on temp tables.
- Use transactions for multi-step changes.
- Keep a backup before bulk changes.
- Name constraints meaningfully.

## 13. Beginner questions
1. What does ROLLBACK do?
2. What is the difference between DELETE and DROP?

## 14. Intermediate questions
1. What is an upsert?

## 15. Advanced questions
1. Why use TRUNCATE instead of DELETE for all rows?

## 16. Interview questions
1. What is a transaction?
2. Name SQL command categories.

## 17. Detailed solutions
**Practical exercise**

```sql
CREATE TEMP TABLE targets (region TEXT, target NUMERIC);
INSERT INTO targets VALUES ('North', 100), ('South', 200);
UPDATE targets SET target = target * 1.10;
SELECT * FROM targets ORDER BY region;
```
UPDATE without WHERE is intentional here (all rows).

**Beginner questions**

1. Discards all changes made in the current transaction.
2. DELETE removes rows; DROP removes the table itself.

**Intermediate questions**

1. INSERT ... ON CONFLICT DO UPDATE: insert new rows and update existing ones by key.

**Advanced questions**

1. It is much faster and resets storage, but cannot be filtered and has different locking/trigger behaviour.

**Interview questions**

1. A group of statements that succeed or fail together (ACID).
2. DDL (CREATE/ALTER/DROP), DML (INSERT/UPDATE/DELETE), DQL (SELECT), TCL (COMMIT/ROLLBACK).

## 18. Completion checklist
- [ ] I can create tables with data types, keys and constraints
- [ ] I can insert, update and delete rows safely
- [ ] I can aLTER and DROP tables
- [ ] I can use BEGIN / COMMIT / ROLLBACK
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
