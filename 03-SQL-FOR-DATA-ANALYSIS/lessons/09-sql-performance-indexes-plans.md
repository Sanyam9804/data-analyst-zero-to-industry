# Lesson 9: Query Optimization, Indexes, Execution Plans and Transactions

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `09-sql-performance-indexes-plans.md`

## 1. Topic introduction
Writing correct SQL comes first, but analysts must also keep queries fast and understand what the database does.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Read EXPLAIN output
- Explain how indexes work and when they help
- Write sargable conditions
- Apply optimisation rules
- Explain ACID transactions

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- `EXPLAIN` shows the plan; `EXPLAIN ANALYZE` runs it and shows real time. Nodes: **Seq Scan** (reads all rows), **Index Scan**, **Bitmap Heap Scan**, **Hash Join / Nested Loop / Merge Join**, **HashAggregate / GroupAggregate**, **Sort**.
- **Index** = sorted lookup structure (B-tree). It speeds WHERE/JOIN/ORDER BY on its columns, costs storage and slows writes. PostgreSQL does not auto-index foreign keys.
- **Sargable:** write conditions so an index can be used: `order_date >= '2025-01-01' AND order_date < '2026-01-01'` not `EXTRACT(YEAR FROM order_date) = 2025`.
- **Rules:** filter early, select only needed columns, avoid SELECT *, avoid functions on indexed columns, prefer EXISTS to IN for big sets, aggregate before joining, use LIMIT while exploring, ANALYZE after bulk loads.
- **Transactions (ACID):** Atomic, Consistent, Isolated, Durable.

## 5. Why it is important
Slow dashboards and timeouts are common; interviewers ask how you would speed up a slow query.

## 6. Real-world business example
A dashboard query took 40 s; adding an index on orders(customer_id) and using a date range cut it to 0.4 s.

## 7. Syntax or formula
EXPLAIN (ANALYZE, BUFFERS) SELECT ...;
CREATE INDEX idx_name ON table (column);

## 8. Step-by-step demonstration
**The code**

```sql
EXPLAIN (COSTS OFF)
SELECT * FROM orders WHERE customer_id = 100;
-- Expect: Bitmap Heap Scan / Index Scan using idx_orders_customer
```

**Line by line**

| Line | What it does |
|---|---|
| `EXPLAIN (COSTS OFF)` | Show the plan without cost numbers (stable output). |
| `SELECT * FROM orders WHERE customer_id = 100;` | A lookup by customer. |
| `-- Expect: Bitmap Heap Scan / Index Scan using idx_orders_customer` | The index on customer_id is used rather than scanning all 12,000 rows. |

## 9. Practical exercise
Show the plan for orders in January 2025 using a date range and say which index (if any) is used.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
                   QUERY PLAN                   
------------------------------------------------
 Bitmap Heap Scan on orders
   Recheck Cond: (customer_id = 100)
   ->  Bitmap Index Scan on idx_orders_customer
         Index Cond: (customer_id = 100)
(4 rows)
```

**Practical exercise - what your answer should produce:**

```text
                                           QUERY PLAN                                           
------------------------------------------------------------------------------------------------
 Aggregate
   ->  Index Only Scan using idx_orders_date on orders
         Index Cond: ((order_date >= '2025-01-01'::date) AND (order_date < '2025-02-01'::date))
(3 rows)
```

## 11. Common mistakes
- Indexing every column.
- Trusting plans on tiny tables.
- Wrapping columns in functions.
- SELECT * on wide tables.

## 12. Best practices
- Look at the plan before guessing.
- Test on realistic volumes.
- Document why each index exists.

## 13. Beginner questions
1. What is an index?

## 14. Intermediate questions
1. What does EXPLAIN ANALYZE do?

## 15. Advanced questions
1. Why might PostgreSQL ignore an index?

## 16. Interview questions
1. How would you speed up a slow query?
2. What is ACID?

## 17. Detailed solutions
**Practical exercise**

```sql
EXPLAIN (COSTS OFF)
SELECT COUNT(*) FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';
```
idx_orders_date supports the range; for a tiny table the planner may still choose a sequential scan - cost decides.

**Beginner questions**

1. A sorted structure that lets the database find rows without scanning the whole table.

**Intermediate questions**

1. Executes the query and reports actual timing and row counts.

**Advanced questions**

1. Because most rows match, the table is small, statistics are stale, or the condition is not sargable.

**Interview questions**

1. Read the plan, add/adjust indexes, filter early, remove unnecessary columns/joins, pre-aggregate, rewrite non-sargable filters.
2. Atomicity, Consistency, Isolation, Durability.

## 18. Completion checklist
- [ ] I can read EXPLAIN output
- [ ] I can explain how indexes work and when they help
- [ ] I can write sargable conditions
- [ ] I can apply optimisation rules
- [ ] I can explain ACID transactions
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
