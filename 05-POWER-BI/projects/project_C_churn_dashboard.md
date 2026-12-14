# Power BI Project C: Customer Churn Dashboard (Industry Project 6)

> **Validation status:** Not validated in Power BI Desktop (not available when this repo was built). The data files, M and DAX were written carefully, and every *checksum* value below was computed independently in Python from the same CSVs - if your report shows a different number, you have a model/DAX/filter mistake to find.

## Problem statement
A subscription business loses customers. Retention wants to know who churns, why and who is at risk next.

## Business requirements
- Churn %, retention %, revenue at risk
- Churn by contract, plan, tenure band, payment method
- Churn reasons
- High-risk active customer list

## Data (already prepared in `05-POWER-BI/data/`)
`churn.csv` (5,000 customers).

## Data model
Single table (optionally a dim_contract lookup). Tenure Band calculated column.

## Power Query
M scripts are in `powerquery/`. Load with `Home > Get data > Blank Query > Advanced Editor`, paste, change the folder path, then Close & Apply.

## DAX measures
File: [`dax/churn_measures.dax`](../dax/churn_measures.dax). Churn rate, revenue at risk and a rule-based risk flag.

## Report pages and visuals
**Page 1 Overview:** cards (Customers, Churn %, Retention %, Revenue at Risk); bar churn % by contract; column churn % by tenure band; reasons bar (churned only).
**Page 2 Segments:** matrix contract x plan with churn % heat-map; payment method comparison; ticket count vs churn.
**Page 3 Action list:** table of high-risk active customers (month-to-month, 3+ tickets) with monthly charges, drill-through enabled.

## Checksums - what your report must show (computed independently in Python)
| Check | Expected |
|---|---|
| Customers | `5000` |
| Churn % | `0.3084` |
| Revenue at risk (monthly) | `1340958.0` |
| High risk active customers | `231` |

## Insights (from the data, computed independently)
```text
Churn by contract: {'Month-to-month': 0.478, 'One year': 0.143, 'Two year': 0.04}
Churn by plan: {'Basic': 0.281, 'Premium': 0.342, 'Standard': 0.311}
Churn by tenure band: {'0-5': 0.608, '6-11': 0.453, '12-23': 0.401, '24+': 0.193}
Churn by autopay: {False: 0.335, True: 0.275}
Top reasons: {'Price too high': 0.243, 'Found a competitor': 0.217, 'Poor customer support': 0.204}
```
**Recommendation pattern:** month-to-month customers with several support tickets are the main risk; offer annual-plan discounts, fix support quality and promote auto-pay. Estimate the value: revenue at risk x expected save-rate - cost of the offer.


## Publishing notes
Publish to a workspace (Home > Publish), set scheduled refresh (needs a gateway if files are local), add RLS if regional managers should see only their data, and export a PDF/PNG of each page for your portfolio README (screenshots cannot be generated without Power BI Desktop - take them yourself).

## Interview discussion questions
1. Why did you model the data as a star schema?  2. Explain one measure line by line.  3. How did you validate your numbers?  4. What would you do if the totals did not match the source?  5. What recommendation would you give the business and why?
