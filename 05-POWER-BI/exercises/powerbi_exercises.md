# Power BI Exercises (questions only)

Data: `05-POWER-BI/data/`. Answers: `../answers/powerbi_answers.md`.

1. [Fundamentals] Name the three Power BI components and what each is for.
2. [Fundamentals] Which connection mode copies data into the model?
3. [Fundamentals] Load fact_sales.csv. How many rows?
4. [Fundamentals] How many distinct customers appear in dim_customer?
5. [Fundamentals] Why is a gateway needed?
6. [Power Query] Change order_date to Date type. Which step does Power Query record?
7. [Power Query] Remove cancelled rows from fact_sales. How many rows remain?
8. [Power Query] Add a conditional column `Size`: net_revenue >= 5000 'Large', >= 1000 'Medium', else 'Small'. How many Large lines (valid orders)?
9. [Power Query] Group by channel and sum net_revenue (valid orders). Which channel is biggest?
10. [Power Query] Merge fact_sales with dim_product on product_id and expand category. Which join kind do you use and why?
11. [Power Query] Append two monthly files with identical columns - which command?
12. [Power Query] Unpivot Jan, Feb, Mar columns into Month/Value - which command?
13. [Power Query] Write the M step that keeps only the Website channel.
14. [Power Query] Replace null churn_reason with 'Still active' (M).
15. [Modeling] Which table is the fact table and which are dimensions?
16. [Modeling] What cardinality and direction for dim_product -> fact_sales?
17. [Modeling] Why must the date table be marked?
18. [Modeling] What happens if two dimension tables are directly related with bi-directional filters?
19. [Modeling] Why hide fact key columns?
20. [Modeling] Star vs snowflake - which for Power BI by default?
21. [DAX] Write [Net Revenue] excluding cancelled orders; what is its total?
22. [DAX] Write [Orders] and give its value.
23. [DAX] Write [AOV] and give its value.
24. [DAX] Write [Units Sold] and give its value.
25. [DAX] Write [Profit Margin %] and give its value.
26. [DAX] Write [Website Revenue] with CALCULATE; give its value.
27. [DAX] Write [Revenue 2025] with a boolean filter on dim_date[year]; give the value.
28. [DAX] Write [Revenue % of Total] so it ignores the product filter.
29. [DAX] Write a rank of categories by revenue.
30. [DAX] Use SUMX to compute revenue as quantity x unit_price x (1 - discount_pct/100).
31. [DAX] What is the difference between SUMX and SUM here?
32. [DAX] Create a calculated column Price Band with SWITCH on unit_price (<500, <2000, else).
33. [DAX] What does DIVIDE(1, 0) return?
34. [DAX] Explain row context vs filter context in two sentences.
35. [Time intelligence] Write [Revenue YTD].
36. [Time intelligence] Write [Revenue PY] and [YoY %].
37. [Time intelligence] What is 2025 vs 2024 YoY %?
38. [Time intelligence] Write a 3-month moving average measure.
39. [Time intelligence] Why does SAMEPERIODLASTYEAR return blank in 2023?
40. [Time intelligence] How do you sort month names chronologically?
41. [Visualisation] Which visual for revenue trend?
42. [Visualisation] Which visual for share of 3 categories?
43. [Visualisation] How do you let users jump from a region to its product details?
44. [Visualisation] What is a bookmark used for?
45. [Visualisation] Name two dashboard design rules.
46. [Visualisation] Which region has the highest valid net revenue?
47. [Visualisation] Which product category has the highest net revenue?
48. [Advanced] Write an RLS filter so a manager sees only the North region.
49. [Advanced] Write a dynamic RLS filter using the login email.
50. [Advanced] Which parameters enable incremental refresh?
51. [Advanced] Which tool shows slow visuals?
52. [Advanced] Name three ways to speed up a slow report.
53. [Advanced] What are the typical workspace stages for deployment?
54. [Advanced] HR dashboard: attrition % for overtime workers?
55. [Advanced] Churn dashboard: churn % for month-to-month contracts?
56. [Advanced] Marketing dashboard: overall ROAS?
