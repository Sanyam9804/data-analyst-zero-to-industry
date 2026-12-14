# Power BI Answer Key

Numeric answers were computed independently in Python (Power BI Desktop was not available): your report should match.

**1. [Fundamentals] Name the three Power BI components and what each is for.**

Desktop = author; Service = share/refresh; Mobile = consume.

**2. [Fundamentals] Which connection mode copies data into the model?**

Import.

**3. [Fundamentals] Load fact_sales.csv. How many rows?**



Expected value:
```text
22081
```

**4. [Fundamentals] How many distinct customers appear in dim_customer?**



Expected value:
```text
2000
```

**5. [Fundamentals] Why is a gateway needed?**

To refresh on-premises sources from the Service.

**6. [Power Query] Change order_date to Date type. Which step does Power Query record?**

Changed Type (Table.TransformColumnTypes).

**7. [Power Query] Remove cancelled rows from fact_sales. How many rows remain?**



Expected value:
```text
20990
```

**8. [Power Query] Add a conditional column `Size`: net_revenue >= 5000 'Large', >= 1000 'Medium', else 'Small'. How many Large lines (valid orders)?**



Expected value:
```text
2314
```

**9. [Power Query] Group by channel and sum net_revenue (valid orders). Which channel is biggest?**



Expected value:
```text
channel
Mobile App     17881372.0
Website        15524404.0
Marketplace    10509939.0
Store           7668583.0
Name: net_revenue, dtype: float64
```

**10. [Power Query] Merge fact_sales with dim_product on product_id and expand category. Which join kind do you use and why?**

Left outer (keep all sales lines; every line should match a product).

**11. [Power Query] Append two monthly files with identical columns - which command?**

Append Queries.

**12. [Power Query] Unpivot Jan, Feb, Mar columns into Month/Value - which command?**

Select the id columns, Unpivot Other Columns.

**13. [Power Query] Write the M step that keeps only the Website channel.**

Table.SelectRows(Prev, each [channel] = "Website")

**14. [Power Query] Replace null churn_reason with 'Still active' (M).**

Table.ReplaceValue(Prev, null, "Still active", Replacer.ReplaceValue, {"churn_reason"})

**15. [Modeling] Which table is the fact table and which are dimensions?**

fact_sales is the fact; dim_date, dim_product, dim_customer, dim_employee are dimensions.

**16. [Modeling] What cardinality and direction for dim_product -> fact_sales?**

One-to-many, single direction (dimension filters fact).

**17. [Modeling] Why must the date table be marked?**

So time-intelligence functions find a valid continuous date column.

**18. [Modeling] What happens if two dimension tables are directly related with bi-directional filters?**

Ambiguous paths, unexpected totals and slower queries.

**19. [Modeling] Why hide fact key columns?**

To force users to slice by dimensions and avoid wrong aggregations.

**20. [Modeling] Star vs snowflake - which for Power BI by default?**

Star.

**21. [DAX] Write [Net Revenue] excluding cancelled orders; what is its total?**

CALCULATE(SUM(fact_sales[net_revenue]), fact_sales[status] <> "Cancelled")

Expected value:
```text
51584298.55
```

**22. [DAX] Write [Orders] and give its value.**

CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> "Cancelled")

Expected value:
```text
11401
```

**23. [DAX] Write [AOV] and give its value.**

DIVIDE([Net Revenue],[Orders])

Expected value:
```text
4524.54
```

**24. [DAX] Write [Units Sold] and give its value.**

CALCULATE(SUM(fact_sales[quantity]), fact_sales[status] <> "Cancelled")

Expected value:
```text
25216
```

**25. [DAX] Write [Profit Margin %] and give its value.**

DIVIDE([Total Profit],[Net Revenue])

Expected value:
```text
0.2328
```

**26. [DAX] Write [Website Revenue] with CALCULATE; give its value.**

CALCULATE([Net Revenue], fact_sales[channel] = "Website")

Expected value:
```text
15524404.15
```

**27. [DAX] Write [Revenue 2025] with a boolean filter on dim_date[year]; give the value.**

CALCULATE([Net Revenue], dim_date[year] = 2025)

Expected value:
```text
20755465.6
```

**28. [DAX] Write [Revenue % of Total] so it ignores the product filter.**

DIVIDE([Net Revenue], CALCULATE([Net Revenue], REMOVEFILTERS(dim_product)))

**29. [DAX] Write a rank of categories by revenue.**

RANKX(ALL(dim_product[category]), [Net Revenue], , DESC)

**30. [DAX] Use SUMX to compute revenue as quantity x unit_price x (1 - discount_pct/100).**

SUMX(fact_sales, fact_sales[quantity] * fact_sales[unit_price] * (1 - fact_sales[discount_pct]/100))

**31. [DAX] What is the difference between SUMX and SUM here?**

SUM aggregates one stored column; SUMX evaluates an expression for each row (row context) then sums.

**32. [DAX] Create a calculated column Price Band with SWITCH on unit_price (<500, <2000, else).**

SWITCH(TRUE(), fact_sales[unit_price] < 500, "Low", fact_sales[unit_price] < 2000, "Mid", "High")

**33. [DAX] What does DIVIDE(1, 0) return?**

BLANK (or the alternate result if supplied).

**34. [DAX] Explain row context vs filter context in two sentences.**

Row context = the current row inside a calculated column or iterator. Filter context = the set of filters (slicers, axes, CALCULATE) applied before a measure is evaluated.

**35. [Time intelligence] Write [Revenue YTD].**

TOTALYTD([Net Revenue], dim_date[date])

**36. [Time intelligence] Write [Revenue PY] and [YoY %].**

CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date])); DIVIDE([Net Revenue]-[Revenue PY],[Revenue PY])

**37. [Time intelligence] What is 2025 vs 2024 YoY %?**



Expected value:
```text
0.2241
```

**38. [Time intelligence] Write a 3-month moving average measure.**

AVERAGEX(DATESINPERIOD(dim_date[date], MAX(dim_date[date]), -3, MONTH), [Net Revenue])

**39. [Time intelligence] Why does SAMEPERIODLASTYEAR return blank in 2023?**

There is no 2022 data in the date/fact range.

**40. [Time intelligence] How do you sort month names chronologically?**

Select month_name > Column tools > Sort by column > month_num.

**41. [Visualisation] Which visual for revenue trend?**

Line chart.

**42. [Visualisation] Which visual for share of 3 categories?**

Donut/pie (or 100% stacked bar).

**43. [Visualisation] How do you let users jump from a region to its product details?**

Create a detail page with a drill-through field (region) and right-click > Drill through.

**44. [Visualisation] What is a bookmark used for?**

Saving a report state (filters/visibility) for navigation or toggles.

**45. [Visualisation] Name two dashboard design rules.**

KPIs at top-left; limited colours; titles state the insight; no 3D.

**46. [Visualisation] Which region has the highest valid net revenue?**



Expected value:
```text
region
South    16582904.0
Name: net_revenue, dtype: float64
```

**47. [Visualisation] Which product category has the highest net revenue?**



Expected value:
```text
category
Electronics    28855114.0
Name: net_revenue, dtype: float64
```

**48. [Advanced] Write an RLS filter so a manager sees only the North region.**

dim_customer[region] = "North"

**49. [Advanced] Write a dynamic RLS filter using the login email.**

dim_employee[email] = USERPRINCIPALNAME() (needs an email column in the table).

**50. [Advanced] Which parameters enable incremental refresh?**

RangeStart and RangeEnd (Date/Time).

**51. [Advanced] Which tool shows slow visuals?**

Performance Analyzer.

**52. [Advanced] Name three ways to speed up a slow report.**

Reduce visuals, remove unused columns/high-cardinality columns, use measures with variables, avoid bi-directional filters, aggregate tables.

**53. [Advanced] What are the typical workspace stages for deployment?**

Development, test, production (deployment pipeline).

**54. [Advanced] HR dashboard: attrition % for overtime workers?**



Expected value:
```text
0.3176
```

**55. [Advanced] Churn dashboard: churn % for month-to-month contracts?**



Expected value:
```text
0.4782
```

**56. [Advanced] Marketing dashboard: overall ROAS?**



Expected value:
```text
4.327
```
