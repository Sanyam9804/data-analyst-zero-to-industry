# Project 8 Report: End-to-End Analytics (Excel + SQL + Python + Power BI)

## Executive summary
All numbers below were computed from the project data by code (see notebook).

```text
Clean rows 1449 | revenue Rs. 3,663,694 | orders 1371 | customers 659
Revenue by region: {'South': 1220435.0, 'West': 946428.0, 'North': 936455.0, 'East': 337737.0, 'Central': 222639.0}
Revenue by category: {'Electronics': 2118194.0, 'Fashion': 589821.0, 'Home & Kitchen': 521306.0, 'Sports': 184489.0, 'Beauty': 165617.0, 'Books & Stationery': 84267.0}
AOV Rs. 2,672

Validation: SQL cleaning produced 1449 rows and revenue 3,663,693.96; the independent pandas solution produced 1449 rows and revenue 3,663,693.96. They match.
```

## Recommendations
- Prioritise stock and campaigns for the top regions and Electronics.
- Fix the data feed: 106 of 1,555 rows were duplicates or invalid, so add validation at source.
- Automate the SQL cleaning as a scheduled job and point Power BI at the clean table.

## Limitations
Data is deliberately dirty synthetic data; discount 'N/A' assumed 0; invalid quantities excluded rather than corrected.
