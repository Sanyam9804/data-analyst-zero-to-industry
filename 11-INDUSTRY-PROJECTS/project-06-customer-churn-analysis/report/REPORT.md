# Project 6 Report: Customer Churn Analysis

## Executive summary
All numbers below were computed from the project data by code (see notebook).

```text
Customers 5000 | churn % 30.8 | monthly revenue lost Rs. 1340958
Churn % by contract: {'Month-to-month': 47.8, 'One year': 14.3, 'Two year': 4.0}
Churn % by tenure band: {'0-5': 60.8, '6-11': 45.3, '12-23': 40.1, '24+': 19.3}
Churn % auto-pay vs manual: {False: 33.5, True: 27.5}
Top reasons %: {'Price too high': 24.3, 'Found a competitor': 21.7, 'Poor customer support': 20.4, 'Low usage': 16.0}
High-risk active customers: 231 | monthly revenue at risk Rs. 192269
```

## Recommendations
- Offer annual-plan incentives to month-to-month customers, starting with the high-risk list (3+ tickets).
- Fix support quality: churn rises with ticket volume.
- Promote auto-pay, which has lower churn.
- Run the retention offer as an A/B test with a holdout group to measure real impact.
- Estimated value = saved customers x monthly charge x remaining lifetime (state assumptions).

## Limitations
Association, not causation; churn reasons are self-reported for churned customers only; synthetic data.
