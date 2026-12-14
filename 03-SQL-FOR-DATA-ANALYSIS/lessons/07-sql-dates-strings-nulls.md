# Lesson 7: Date, String and NULL Functions in PostgreSQL

> Module: 03-SQL-FOR-DATA-ANALYSIS | Lesson file: `07-sql-dates-strings-nulls.md`

## 1. Topic introduction
Real data needs date arithmetic, text cleaning and careful NULL handling.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use EXTRACT, DATE_TRUNC, TO_CHAR, AGE, INTERVAL
- Use string functions: LENGTH, LEFT, SPLIT_PART, REPLACE, TRIM, UPPER, ||
- Handle NULLs with COALESCE, NULLIF, IS DISTINCT FROM
- Cast types with ::

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
**Dates:** `CURRENT_DATE`, `EXTRACT(YEAR FROM d)`, `DATE_TRUNC('month', d)`, `d + 7`, `d2 - d1` (days), `d + INTERVAL '1 month'`, `AGE(d2, d1)`, `TO_CHAR(d, 'YYYY-MM')`, `generate_series(start, end, step)` for calendars.
**Strings:** `LENGTH`, `LOWER/UPPER`, `TRIM`, `LEFT/RIGHT`, `SUBSTRING(t FROM 1 FOR 3)`, `SPLIT_PART(t, '@', 2)`, `REPLACE`, `POSITION`, `a || b`, `CONCAT_WS(', ', a, b)`; regex `~`, `REGEXP_REPLACE`.
**NULL:** `COALESCE`, `NULLIF`, `IS DISTINCT FROM` (null-safe comparison). `COUNT(*)` vs `COUNT(col)`.
**Casting:** `value::INTEGER`, `CAST(value AS NUMERIC)`.

## 5. Why it is important
Time-series and cleaning tasks fill analysts' days.

## 6. Real-world business example
Monthly trend report: DATE_TRUNC('month', order_date).

## 7. Syntax or formula
DATE_TRUNC('month', d)::date   EXTRACT(DOW FROM d)   SPLIT_PART(email, '@', 2)   COALESCE(x, 0)

## 8. Step-by-step demonstration
**The code**

```sql
SELECT DATE_TRUNC('month', order_date)::date AS month,
       TO_CHAR(order_date, 'Mon YYYY') AS label,
       COUNT(*) AS orders
FROM orders
WHERE order_date >= DATE '2025-01-01' AND order_date < DATE '2025-04-01'
GROUP BY 1, 2 ORDER BY 1;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT DATE_TRUNC('month', order_date)::date AS month,` | Round each date down to its month start. |
| `       TO_CHAR(order_date, 'Mon YYYY') AS label,` | A readable label (not for sorting). |
| `       COUNT(*) AS orders` | Orders in the month. |
| `FROM orders` | Source. |
| `WHERE order_date >= DATE '2025-01-01' AND order_date < DATE '2025-04-01'` | First quarter of 2025. |
| `GROUP BY 1, 2 ORDER BY 1;` | Group by month and label; sort by month. |

## 9. Practical exercise
Show the number of customers per email domain (text after @), ignoring customers with no email, top 3.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
   month    |  label   | orders 
------------+----------+--------
 2025-01-01 | Jan 2025 |    329
 2025-02-01 | Feb 2025 |    302
 2025-03-01 | Mar 2025 |    345
(3 rows)
```

**Practical exercise - what your answer should produce:**

```text
    domain    | customers 
--------------+-----------
 mail.example |      1868
(1 row)
```

## 11. Common mistakes
- Sorting months by their text label (Apr comes first alphabetically).
- Using BETWEEN with timestamps and missing the last day.
- Integer division of day counts.
- Comparing text dates in different formats.

## 12. Best practices
- Store dates as DATE/TIMESTAMP.
- Use DATE_TRUNC for periods.
- Use ISO format for literals.

## 13. Beginner questions
1. What does DATE_TRUNC('month', d) return?
2. How do you add a month?

## 14. Intermediate questions
1. How do you get the weekday name?

## 15. Advanced questions
1. IS DISTINCT FROM vs <>?

## 16. Interview questions
1. How do you calculate age?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT SPLIT_PART(email, '@', 2) AS domain, COUNT(*) AS customers
FROM customers
WHERE email IS NOT NULL
GROUP BY 1
ORDER BY customers DESC
LIMIT 3;
```
SPLIT_PART extracts the domain.

**Beginner questions**

1. The first day of d's month.
2. d + INTERVAL '1 month'.

**Intermediate questions**

1. TO_CHAR(d, 'Day') or EXTRACT(ISODOW ...).

**Advanced questions**

1. IS DISTINCT FROM treats NULL as a comparable value; <> returns NULL if either side is NULL.

**Interview questions**

1. AGE(CURRENT_DATE, birth_date) or EXTRACT(YEAR FROM AGE(...)).

## 18. Completion checklist
- [ ] I can use EXTRACT, DATE_TRUNC, TO_CHAR, AGE, INTERVAL
- [ ] I can use string functions: LENGTH, LEFT, SPLIT_PART, REPLACE, TRIM, UPPER, ||
- [ ] I can handle NULLs with COALESCE, NULLIF, IS DISTINCT FROM
- [ ] I can cast types with ::
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
