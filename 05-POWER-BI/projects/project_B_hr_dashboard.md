# Power BI Project B: HR Analytics Dashboard (Industry Project 5)

> **Validation status:** Not validated in Power BI Desktop (not available when this repo was built). The data files, M and DAX were written carefully, and every *checksum* value below was computed independently in Python from the same CSVs - if your report shows a different number, you have a model/DAX/filter mistake to find.

## Problem statement
HR needs to understand headcount, attrition drivers and pay across 1,500 employees to prioritise retention actions.

## Business requirements
- Headcount, attrition %, average income and tenure
- Attrition by department, age band, tenure band, satisfaction, overtime
- Salary distribution and gender mix
- Hiring trend by year

## Data (already prepared in `05-POWER-BI/data/`)
`hr_attrition.csv` (1,500 rows). Hire date is derived from tenure.

## Data model
Single table model (a date table is optional). Create calculated columns Age Band, Tenure Band, Hire Year.

## Power Query
M scripts are in `powerquery/`. Load with `Home > Get data > Blank Query > Advanced Editor`, paste, change the folder path, then Close & Apply.

## DAX measures
File: [`dax/hr_measures.dax`](../dax/hr_measures.dax). Counts, rates and bands. `Attrition %` is a ratio of two measures so it is correct at any grain.

## Report pages and visuals
**Page 1 Overview:** cards (Headcount, Attrition %, Avg Income, Avg Tenure, Overtime %); column chart attrition % by department; donut gender; histogram-style column by income band.
**Page 2 Drivers:** attrition % by overtime, satisfaction, age band, tenure band; scatter income vs tenure coloured by attrition.
**Page 3 Hiring:** line chart hires by hire_year; table of role vs headcount vs attrition with conditional formatting.

## Checksums - what your report must show (computed independently in Python)
| Check | Expected |
|---|---|
| Headcount | `1500` |
| Attrition % | `0.198` |
| Avg income | `40415.33` |
| Attrition % with overtime | `0.3176` |
| Female % | `0.4373` |

## Insights (from the data, computed independently)
```text
Attrition by overtime: {'No': 0.151, 'Yes': 0.318}
Attrition by satisfaction: {1: 0.296, 2: 0.229, 3: 0.158, 4: 0.149}
Attrition by age band: {'<30': 0.302, '30-39': 0.189, '40-49': 0.139, '50+': 0.194}
Attrition by department: {'Operations': 0.245, 'Research & Development': 0.239, 'Finance': 0.218, 'Analytics': 0.157, 'Human Resources': 0.149, 'Sales': 0.138}
Income leavers vs stayers: {False: 42547.0, True: 31781.0}
```
**Recommendation pattern:** overtime and low satisfaction are the strongest risk indicators, and young/low-paid employees leave more; target retention conversations, workload review and pay benchmarking in the highest-risk departments. Note: these are associations from synthetic data, not proof of causation.


## Publishing notes
Publish to a workspace (Home > Publish), set scheduled refresh (needs a gateway if files are local), add RLS if regional managers should see only their data, and export a PDF/PNG of each page for your portfolio README (screenshots cannot be generated without Power BI Desktop - take them yourself).

## Interview discussion questions
1. Why did you model the data as a star schema?  2. Explain one measure line by line.  3. How did you validate your numbers?  4. What would you do if the totals did not match the source?  5. What recommendation would you give the business and why?
