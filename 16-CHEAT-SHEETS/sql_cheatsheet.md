# SQL (PostgreSQL) Cheat Sheet
```sql
SELECT [DISTINCT] cols FROM t [JOIN t2 ON ...] WHERE cond GROUP BY cols HAVING agg_cond ORDER BY col [DESC] LIMIT n OFFSET m;
-- order of execution: FROM > WHERE > GROUP BY > HAVING > SELECT > ORDER BY > LIMIT
```
| Need | Syntax |
|---|---|
| Filter | `=, <>, <, >=, BETWEEN a AND b, IN (...), LIKE 'A%', ILIKE, IS NULL` |
| Aggregate | `COUNT(*), COUNT(DISTINCT x), SUM, AVG, MIN, MAX, COUNT(*) FILTER (WHERE c)` |
| Join | `INNER / LEFT / RIGHT / FULL JOIN ... ON a.id=b.id` ; anti-join: `LEFT JOIN ... WHERE b.id IS NULL` or `NOT EXISTS` |
| Conditional | `CASE WHEN c THEN a ELSE b END` ; `COALESCE(x,0)` ; `NULLIF(x,0)` |
| CTE | `WITH a AS (...), b AS (...) SELECT ...` |
| Window | `ROW_NUMBER()/RANK()/DENSE_RANK() OVER (PARTITION BY g ORDER BY x DESC)` ; `LAG(x) OVER (ORDER BY d)` ; `SUM(x) OVER (ORDER BY d)` ; `AVG(x) OVER (ORDER BY d ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` |
| Dates | `DATE_TRUNC('month', d)`, `EXTRACT(YEAR FROM d)`, `d + INTERVAL '1 month'`, `d2 - d1`, `TO_CHAR(d,'YYYY-MM')`, `AGE()` |
| Text | `UPPER, TRIM, LEFT, SPLIT_PART(t,'@',2), REPLACE, ||` |
| Top-N per group | `ROW_NUMBER() ... WHERE rn <= N` (outer query) |
| Percentiles | `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY x)` |
| Set ops | `UNION [ALL], INTERSECT, EXCEPT` |
| DDL/DML | `CREATE TABLE ...; INSERT ...; UPDATE ... WHERE ...; DELETE ... WHERE ...; BEGIN/COMMIT/ROLLBACK` |
| Performance | `EXPLAIN (ANALYZE)`, index FK/filter columns, sargable ranges, avoid SELECT * |
