# Project 1 Report: Excel Sales Analysis

## Executive summary
After cleaning the raw export (documented in the Cleaning_Log sheet) the analysis shows:

- Revenue by year (clean lines): {2023: 975594.0, 2024: 1190870.0, 2025: 1497230.0}
- Region ranking: {'South': 1220435.0, 'West': 946428.0, 'North': 936455.0, 'East': 337737.0, 'Central': 222639.0}
- Category share: {'Electronics': 0.578, 'Fashion': 0.161, 'Home & Kitchen': 0.142, 'Sports': 0.05, 'Beauty': 0.045, 'Books & Stationery': 0.023}
- Top 3 products: {'Pulsar Smart Watch 007': 217129.0, 'Zenix Power Bank 028': 178631.0, 'Zenix Wireless Earbuds 026': 154554.0}
- Recommendation: focus stock and promotions on the top regions/categories, and review Central/East acquisition. Data caveat: 106 of 1,555 raw rows were dropped (55 duplicates, 51 invalid/missing quantities).

## Method
Power Query / formulas for cleaning, SUMIFS-driven summary tables, pivot tables and a dashboard (see solution workbook).

## Limitations
Synthetic data; unknown discounts assumed 0; rows with invalid quantity excluded rather than imputed.
