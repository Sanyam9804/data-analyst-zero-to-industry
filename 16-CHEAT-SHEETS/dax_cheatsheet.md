# DAX Cheat Sheet
```DAX
Total Sales = SUM(fact_sales[net_revenue])
Orders = DISTINCTCOUNT(fact_sales[order_id])
AOV = DIVIDE([Total Sales], [Orders])
Web Sales = CALCULATE([Total Sales], fact_sales[channel] = "Website")
% of Total = DIVIDE([Total Sales], CALCULATE([Total Sales], REMOVEFILTERS(dim_product)))
Revenue X = SUMX(fact_sales, fact_sales[quantity] * fact_sales[unit_price])
YTD = TOTALYTD([Total Sales], dim_date[date])          -- also TOTALQTD, TOTALMTD
PY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(dim_date[date]))
YoY % = DIVIDE([Total Sales] - [PY], [PY])
Rank = RANKX(ALL(dim_product[category]), [Total Sales], , DESC)
Status = SWITCH(TRUE(), [Margin %] >= 0.3, "Healthy", [Margin %] >= 0.2, "Watch", "Low")
Measure with variables = VAR x = [Total Sales] VAR y = [PY] RETURN DIVIDE(x - y, y)
```
Concepts: **row context** (iterators, calculated columns), **filter context** (slicers/visuals/CALCULATE), **context transition**, star schema, 1:* single-direction, marked date table.
Filter functions: `ALL, ALLEXCEPT, REMOVEFILTERS, ALLSELECTED, FILTER, VALUES, SELECTEDVALUE, RELATED`.
