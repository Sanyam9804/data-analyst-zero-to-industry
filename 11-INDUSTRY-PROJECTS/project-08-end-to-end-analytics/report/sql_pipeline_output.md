# SQL pipeline output (real)

### 01_staging.sql
```text
DROP SCHEMA
CREATE SCHEMA
CREATE TABLE
COPY 1555
 raw_rows 
----------
     1555
(1 row)
```

### 02_clean.sql
```text
SELECT 1449
SELECT 1
 raw_rows | after_dedup | clean_rows | clean_revenue 
----------+-------------+------------+---------------
     1555 |        1500 |       1449 |    3663693.96
(1 row)
```

### 03_kpis_and_export.sql
```text
lines | orders | customers | revenue | aov  
-------+--------+-----------+---------+------
  1449 |   1371 |       659 | 3663694 | 2672
(1 row)

 region  | revenue | share_pct 
---------+---------+-----------
 South   | 1220435 |      33.3
 West    |  946428 |      25.8
 North   |  936455 |      25.6
 East    |  337737 |       9.2
 Central |  222639 |       6.1
(5 rows)

      category      | revenue 
--------------------+---------
 Electronics        | 2118194
 Fashion            |  589821
 Home & Kitchen     |  521306
 Sports             |  184489
 Beauty             |  165617
 Books & Stationery |   84267
(6 rows)

   month    | revenue 
------------+---------
 2023-01-01 |   25465
 2023-02-01 |   27996
 2023-03-01 |   49668
 2023-04-01 |   97765
 2023-05-01 |  133119
 2023-06-01 |   70815
(6 rows)

COPY 1449
```
