# Power BI Project A: Sales Performance Dashboard (Industry Project 3)

> **Validation status:** Not validated in Power BI Desktop (not available when this repo was built). The data files, M and DAX were written carefully, and every *checksum* value below was computed independently in Python from the same CSVs - if your report shows a different number, you have a model/DAX/filter mistake to find.

## Problem statement
ShopSphere's leadership wants one interactive report showing revenue, orders, average order value, profit, regional/product performance and date and category filters.

## Business requirements
- KPIs: Total revenue, Orders, AOV, Profit, Margin %, Return rate
- Monthly sales trend with YoY comparison
- Regional and product performance
- Profit analysis by category
- Filters: Year, Month, Category, Channel

## Data (already prepared in `05-POWER-BI/data/`)
`fact_sales.csv` (22,081 lines), `dim_date.csv`, `dim_product.csv`, `dim_customer.csv`, `dim_employee.csv`. Dictionary: `15-PRACTICE-LAB/datasets/DATA_DICTIONARY.md`. Cancelled orders are excluded by the measures.

## Data model
```
dim_date[date] 1 -> * fact_sales[order_date]
dim_product[product_id] 1 -> * fact_sales[product_id]
dim_customer[customer_id] 1 -> * fact_sales[customer_id]
dim_employee[employee_id] 1 -> * fact_sales[employee_id]
```
All single-direction. Mark `dim_date` as the date table; sort `month_name` by `month_num`.

## Power Query
M scripts are in `powerquery/`. Load with `Home > Get data > Blank Query > Advanced Editor`, paste, change the folder path, then Close & Apply.

## DAX measures
File: [`dax/sales_measures.dax`](../dax/sales_measures.dax). 18 measures: base (revenue, orders, AOV, profit), ratios, time intelligence (YTD, PY, YoY), % of total, ranking and a status label. Every measure is explained in Lesson 4-6 of this module.

## Report pages and visuals
**Page 1 - Executive overview:** 5 cards (Net Revenue, Orders, AOV, Profit, Margin %), line chart revenue by `dim_date[year_month]` with `[Revenue PY]`, bar chart by customer region, donut by category, slicers Year/Channel.
**Page 2 - Products:** table (product, revenue, profit, margin, rank) with data bars; scatter revenue vs margin; top-10 bar; drill-through from category.
**Page 3 - Profit & discounts:** margin by category, discount % vs margin, waterfall gross -> discount -> net -> cost -> profit.
**Page 4 - Detail:** matrix region x month with conditional formatting (drill-through target).

## Checksums - what your report must show (computed independently in Python)
| Check | Expected |
|---|---|
| Net Revenue (all years) | `51584298.55` |
| Orders | `11401` |
| AOV | `4524.54` |
| Total Profit | `12008575.97` |
| Margin % | `0.2328` |
| Net Revenue 2025 | `20755465.6` |
| Return rate % | `0.0535` |
| Electronics revenue share | `0.5594` |

## Insights (from the data, computed independently)
```text
Revenue by year: {2023: 13873157.0, 2024: 16955676.0, 2025: 20755466.0}
YoY 2025: 0.224
Revenue by region: {'South': 16582904.0, 'West': 13615004.0, 'North': 12555351.0, 'East': 5110208.0, 'Central': 3720832.0}
Category share: {'Electronics': 0.559, 'Home & Kitchen': 0.166, 'Fashion': 0.153, 'Sports': 0.049, 'Beauty': 0.048, 'Books & Stationery': 0.024}
Margin by category: {'Beauty': 0.52, 'Fashion': 0.431, 'Home & Kitchen': 0.321, 'Books & Stationery': 0.299, 'Sports': 0.276, 'Electronics': 0.121}
```
**How to turn these into recommendations:** growth is volume-led and concentrated in Electronics, which has the lowest margin, so protect margin by capping electronics discounts; invest in the high-margin Beauty/Fashion categories to improve mix; Central and East regions are small - test targeted acquisition there.


## Publishing notes
Publish to a workspace (Home > Publish), set scheduled refresh (needs a gateway if files are local), add RLS if regional managers should see only their data, and export a PDF/PNG of each page for your portfolio README (screenshots cannot be generated without Power BI Desktop - take them yourself).

## Interview discussion questions
1. Why did you model the data as a star schema?  2. Explain one measure line by line.  3. How did you validate your numbers?  4. What would you do if the totals did not match the source?  5. What recommendation would you give the business and why?
