# Project 2 Report: SQL E-commerce Analysis

## Executive summary
34 queries answer: top customers/products, monthly revenue, AOV, repeat customers, product/category/regional performance.

```text
  yr  | revenue  | yoy_pct 
------+----------+---------
 2023 | 13873157 |        
 2024 | 16955676 |    22.2
 2025 | 20755466 |    22.4
(3 rows)

      category      | revenue  | share_pct 
--------------------+----------+-----------
 Electronics        | 28855114 |      55.9
 Home & Kitchen     |  8570373 |      16.6
 Fashion            |  7914250 |      15.3
 Sports             |  2524064 |       4.9
 Beauty             |  2458127 |       4.8
 Books & Stationery |  1262371 |       2.4
(6 rows)

 repeat_customers | buyers | repeat_pct 
------------------+--------+------------
             1142 |   1455 |       78.5
(1 row)

      category      | margin_pct 
--------------------+------------
 Beauty             |       52.0
 Fashion            |       43.1
 Home & Kitchen     |       32.1
 Books & Stationery |       29.9
 Sports             |       27.6
 Electronics        |       12.1
(6 rows)
```

## Interpretation guide
1. Revenue grows every year, driven by order volume. 2. Electronics dominates revenue but has the lowest margin (Q14). 3. Repeat rate (Q11) shows a large one-time buyer base: invest in retention. 4. Compare channel revenue and cancellation (Q10, Q16).

## Recommendations
- Cap Electronics discounts and push higher-margin categories.
- Launch a second-purchase campaign: the average gap to the second order is in Q27.
- Review stock for low-cover products (Q31 and the inventory case study).

Full outputs: query_results.md.
