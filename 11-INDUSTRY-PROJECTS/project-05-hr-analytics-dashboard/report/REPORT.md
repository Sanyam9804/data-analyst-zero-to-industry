# Project 5 Report: HR Analytics

## Executive summary
All numbers below were computed from the project data by code (see notebook).

```text
Headcount 1500 | attrition % 19.8 | avg income 40415 | avg tenure yrs 4.7
Attrition % overtime vs not: {'No': 15.1, 'Yes': 31.8}
Attrition % by satisfaction: {1: 29.6, 2: 22.9, 3: 15.8, 4: 14.9}
Attrition % by department: {'Operations': 24.5, 'Research & Development': 23.9, 'Finance': 21.8, 'Analytics': 15.7, 'Human Resources': 14.9, 'Sales': 13.8}
Avg income leavers vs stayers: {False: 42547.0, True: 31781.0}
Gender mix %: {'Male': 56.3, 'Female': 43.7} | avg income by gender: {'Female': 39493.0, 'Male': 41132.0}
```

## Recommendations
- Review overtime policy and workload in high-attrition departments; overtime workers leave at about twice the rate.
- Target retention conversations for employees with satisfaction 1-2 and below-median pay.
- Benchmark pay for early-tenure staff.
- Track attrition monthly with the dashboard.

## Limitations
Associations only; synthetic data; the gender income gap is raw and not adjusted for role or tenure.
