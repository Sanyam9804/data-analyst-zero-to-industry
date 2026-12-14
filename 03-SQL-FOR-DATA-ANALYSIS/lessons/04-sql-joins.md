# Lesson 4: Joins (INNER, LEFT, RIGHT, FULL, CROSS, SELF, multi-table)

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `04-sql-joins.md`

## 1. Topic introduction
Joins combine tables using keys. Most real questions need at least two tables.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Explain how each join type behaves
- Write multi-table joins
- Use LEFT JOIN anti-joins to find missing rows
- Write self joins

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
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
**Fan-out check:** after joining, compare row counts.

## 5. Why it is important
Facts (orders, sales) live apart from dimensions (customers, products); joins are how you analyse them together.

## 6. Real-world business example
Revenue by customer region = sales JOIN orders JOIN customers.

## 7. Syntax or formula
SELECT ...
FROM a
JOIN b ON b.a_id = a.id
LEFT JOIN c ON c.id = b.c_id
WHERE ...;

## 8. Step-by-step demonstration
**The code**

```sql
SELECT c.region, COUNT(DISTINCT o.customer_id) AS buyers, COUNT(*) AS orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status <> 'Cancelled'
GROUP BY c.region ORDER BY c.region;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT c.region, COUNT(DISTINCT o.customer_id) AS buyers, COUNT(*) AS orders` | Regions with distinct buyers and order counts. |
| `FROM customers c` | Start from customers (left side). |
| `LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status <> 'Cancelled'` | Keep all customers; attach only non-cancelled orders (the condition goes in ON to preserve the LEFT JOIN). |
| `GROUP BY c.region ORDER BY c.region;` | Per region. COUNT(*) counts customers with no orders as 1 row - see exercise. |

## 9. Practical exercise
Count customers per region who have NEVER ordered (anti-join).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
 region  | buyers | orders 
---------+--------+--------
 Central |     77 |    891
 East    |    155 |   1183
 North   |    342 |   2949
 South   |    487 |   3811
 West    |    394 |   3112
(5 rows)
```

**Practical exercise - what your answer should produce:**

```text
 region  | never_ordered 
---------+---------------
 Central |            23
 East    |            57
 North   |           127
 South   |           159
 West    |           158
(5 rows)
```

## 11. Common mistakes
- Putting right-table filters in WHERE of a LEFT JOIN (turns it into an INNER JOIN).
- Forgetting the ON condition (accidental CROSS JOIN).
- Not checking duplicate keys.
- Ambiguous column names (qualify with alias).

## 12. Best practices
- Alias tables short and consistent.
- Join on keys, not names.
- Check row counts before/after.

## 13. Beginner questions
1. INNER vs LEFT join?
2. What is a self join?

## 14. Intermediate questions
1. How to find customers without orders?

## 15. Advanced questions
1. Why does a WHERE on the right table break a LEFT JOIN?

## 16. Interview questions
1. Explain joins to a non-technical person.
2. What is a CROSS JOIN used for?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT c.region, COUNT(*) AS never_ordered
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
GROUP BY c.region
ORDER BY c.region;
```
Customers with no match have NULL order_id on the right side.

**Beginner questions**

1. INNER keeps matches only; LEFT keeps all left rows.
2. Joining a table to itself, e.g., employees to their managers.

**Intermediate questions**

1. LEFT JOIN orders and WHERE orders.id IS NULL, or NOT EXISTS.

**Advanced questions**

1. NULL rows fail the condition and are removed; put the condition in ON.

**Interview questions**

1. Matching rows from two lists by an ID, optionally keeping unmatched rows from one side.
2. Generating combinations, e.g., all regions x all months for a complete grid.

## 18. Completion checklist
- [ ] I can explain how each join type behaves
- [ ] I can write multi-table joins
- [ ] I can use LEFT JOIN anti-joins to find missing rows
- [ ] I can write self joins
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
