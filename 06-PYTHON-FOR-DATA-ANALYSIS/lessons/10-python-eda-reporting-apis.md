# Lesson 10: EDA, Profiling, Feature Engineering, Automated Reporting, APIs and Jupyter

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `10-python-eda-reporting-apis.md`

## 1. Topic introduction
Put it all together: a repeatable exploratory analysis workflow, simple feature engineering, API data and report automation.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Run a systematic EDA
- Profile data quality
- Engineer simple features
- Call a REST API with requests (and parse JSON)
- Automate an Excel/HTML report
- Use Jupyter notebooks effectively

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
**EDA checklist:** shape/dtypes -> missing/duplicates -> distributions (histograms) -> categories (value_counts) -> relationships (corr, groupby) -> time trends -> outliers -> hypotheses -> summary.
**Profiling:** per column: type, % missing, unique count, min/max, top values. A 10-line function can profile any DataFrame.
**Feature engineering basics:** date parts (month, weekday), ratios (profit margin), bins (`pd.cut`/`qcut`), flags (`is_weekend`), aggregates per customer (orders, total spend, recency), one-hot encoding (`pd.get_dummies`).
**APIs:** `requests.get(url, params=..., timeout=10)`; `r.raise_for_status()`; `r.json()`; pagination; keep secrets in environment variables; respect rate limits. (Network access is not needed for this lesson's demo: it parses a JSON string.)
**Automated reporting:** compute tables with pandas, write with `pd.ExcelWriter` (multiple sheets) or build HTML/markdown, schedule with cron/Task Scheduler.
**Jupyter:** cells run in order; restart and run all before sharing; keep narrative in Markdown; do not commit secrets or huge outputs.

## 5. Why it is important
This is the day-to-day workflow of a Python-using analyst.

## 6. Real-world business example
Monthly script writes Excel with KPIs and charts for managers.

## 7. Syntax or formula
pd.get_dummies(df, columns=['segment'])
requests.get(url, timeout=10).json()
with pd.ExcelWriter('out.xlsx') as w: df.to_excel(w, 'Sheet1')

## 8. Step-by-step demonstration
**The code**

```python
c = pd.read_csv(D + 'churn.csv')
prof = pd.DataFrame({'dtype': c.dtypes.astype(str), 'missing_%': (c.isna().mean()*100).round(1), 'unique': c.nunique()})
print(prof.head(8))
c['tenure_band'] = pd.cut(c.tenure_months, [-1, 5, 11, 23, 999], labels=['0-5', '6-11', '12-23', '24+'])
c['churn_flag'] = (c.churned == 'Yes').astype(int)
print(c.groupby('tenure_band', observed=True).churn_flag.mean().round(3))
import json; payload = json.loads('{"rates": {"USD": 0.012, "EUR": 0.011}}')
print(payload['rates']['USD'])
```

**Line by line**

| Line | What it does |
|---|---|
| `c = pd.read_csv(D + 'churn.csv')` | Load churn data. |
| `prof = pd.DataFrame({'dtype': c.dtypes.astype(str), 'missing_%': (c.isna().mean()*100).round(1), 'unique': c.nunique()})` | A mini data-profile table. |
| `print(prof.head(8))` | Profile of the first columns. |
| `c['tenure_band'] = pd.cut(c.tenure_months, [-1, 5, 11, 23, 999], labels=['0-5', '6-11', '12-23', '24+'])` | Feature: tenure bands. |
| `c['churn_flag'] = (c.churned == 'Yes').astype(int)` | Numeric target flag. |
| `print(c.groupby('tenure_band', observed=True).churn_flag.mean().round(3))` | Churn rate by band: churn falls with tenure. |
| `import json; payload = json.loads('{"rates": {"USD": 0.012, "EUR": 0.011}}')` | Simulated API response. |
| `print(payload['rates']['USD'])` | Read a value from the JSON. |

## 9. Practical exercise
Engineer features per customer from sales_flat: orders, total revenue, average order value, days since last order (as of 2025-12-31). Print the top 3 customers by revenue.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
                dtype  missing_%  unique
customer_id       str        0.0    5000
gender            str        0.0       2
senior_citizen   bool        0.0       2
city              str        0.0      17
start_date        str        0.0      71
tenure_months   int64        0.0      71
contract          str        0.0       3
plan              str        0.0       3
tenure_band
0-5      0.608
6-11     0.453
12-23    0.401
24+      0.193
Name: churn_flag, dtype: float64
0.012
```

**Practical exercise - what your answer should produce:**

```text
             orders   revenue       last     aov  recency_days
customer_id                                                   
1586            119  653199.0 2025-12-30  5489.1             1
1480            113  535489.8 2025-12-23  4738.8             8
1376             98  405251.9 2025-12-18  4135.2            13
```

## 11. Common mistakes
- Running notebook cells out of order.
- Leaking the target into features.
- Hard-coding API keys.
- No timeout on requests.

## 12. Best practices
- Restart & Run All before sharing.
- Wrap steps in functions.
- Store secrets in environment variables.

## 13. Beginner questions
1. What is EDA?

## 14. Intermediate questions
1. What does pd.cut do?

## 15. Advanced questions
1. How do you avoid exposing an API key?

## 16. Interview questions
1. What is feature engineering?

## 17. Detailed solutions
**Practical exercise**

```python
s = pd.read_csv(D+'sales_flat.csv', parse_dates=['order_date'])
f = s.groupby('customer_id').agg(orders=('order_id','nunique'), revenue=('revenue','sum'), last=('order_date','max'))
f['aov'] = f.revenue/f.orders
f['recency_days'] = (pd.Timestamp('2025-12-31') - f['last']).dt.days
print(f.sort_values('revenue', ascending=False).head(3).round(1))
```
One groupby builds the customer feature table (the basis for RFM and segmentation).

**Beginner questions**

1. Exploring data to understand structure, quality, patterns before modelling/reporting.

**Intermediate questions**

1. Bins numeric values into intervals.

**Advanced questions**

1. Environment variables or a secrets manager, never in the code or GitHub.

**Interview questions**

1. Creating informative variables from raw data.

## 18. Completion checklist
- [ ] I can run a systematic EDA
- [ ] I can profile data quality
- [ ] I can engineer simple features
- [ ] I can call a REST API with requests (and parse JSON)
- [ ] I can automate an Excel/HTML report
- [ ] I can use Jupyter notebooks effectively
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
