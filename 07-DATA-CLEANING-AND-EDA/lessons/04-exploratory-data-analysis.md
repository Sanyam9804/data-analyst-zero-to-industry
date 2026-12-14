# Lesson 4: Exploratory Data Analysis - Trends, Patterns, Correlations and Insights

> Module: 07-DATA-CLEANING-AND-EDA | Lesson file: `04-exploratory-data-analysis.md`

## 1. Topic introduction
EDA is structured curiosity: look at distributions, segments, time and relationships, then write down what matters.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Run univariate, bivariate and time-series EDA
- Find trends and seasonality
- Run correlation analysis
- Turn findings into insight statements

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**EDA ladder:** 1) one variable (histogram, value_counts) 2) two variables (groupby, scatter, crosstab) 3) time (monthly line, YoY, seasonality) 4) segments (region, category, customer type) 5) correlations (`df.corr`) 6) anomalies. After each step write one sentence in the form **what - how big - so what**.
**Correlation caution:** association only. Check segments for Simpson's paradox (a trend reversing inside subgroups).
**Insight template:** "Month-to-month customers churn at 48% versus 4-14% for annual plans (n = 5,000), so shifting 10% of them to annual contracts could cut churn by about X points."
**Stop when** you can answer the business question with evidence and caveats.

## 5. Why it is important
Interviews and projects are judged on the quality of insights, not the number of charts.

## 6. Real-world business example
Seasonality: Oct-Dec revenue is 30% above average; plan stock and promos accordingly.

## 7. Syntax or formula
df.groupby(seg).metric.agg([...])
df.corr(numeric_only=True)
df.resample('MS').sum()

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
m = s.groupby(s.order_date.dt.month).revenue.sum()
print((m / m.mean()).round(2).to_dict())
print(s[['quantity', 'unit_price', 'discount_pct', 'revenue', 'profit']].corr().round(2).loc['profit'].to_dict())
print(s.groupby('discount_pct').apply(lambda d: d.profit.sum() / d.revenue.sum()).round(3).to_dict())
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load. |
| `m = s.groupby(s.order_date.dt.month).revenue.sum()` | Revenue by calendar month (all years). |
| `print((m / m.mean()).round(2).to_dict())` | Seasonality index: >1 means above-average month. |
| `print(s[['quantity', 'unit_price', 'discount_pct', 'revenue', 'profit']].corr().round(2).loc['profit'].to_dict())` | What relates to profit? |
| `print(s.groupby('discount_pct').apply(lambda d: d.profit.sum() / d.revenue.sum()).round(3).to_dict())` | Margin falls as discount rises. |

## 9. Practical exercise
Find three insights about profit using sales_flat (each with a number and a recommended action).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
{1: 0.8, 2: 0.76, 3: 0.83, 4: 0.86, 5: 0.91, 6: 0.95, 7: 0.93, 8: 1.05, 9: 1.06, 10: 1.19, 11: 1.4, 12: 1.26}
{'quantity': 0.1, 'unit_price': 0.66, 'discount_pct': -0.21, 'revenue': 0.73, 'profit': 1.0}
{0: 0.285, 5: 0.244, 10: 0.212, 15: 0.164, 20: 0.107}
```

**Practical exercise - what your answer should produce:**

```text
{'Electronics': 0.121, 'Sports': 0.276, 'Books & Stationery': 0.299, 'Home & Kitchen': 0.321, 'Fashion': 0.431, 'Beauty': 0.52}
{'Marketplace': 2494574.0, 'Mobile App': 4127372.0, 'Store': 1809021.0, 'Website': 3577608.0}
```

## 11. Common mistakes
- Making dozens of charts without a question.
- Reporting correlation as cause.
- Ignoring segments.

## 12. Best practices
- Write the insight sentence immediately.
- Quantify everything.

## 13. Beginner questions
1. What is EDA?

## 14. Intermediate questions
1. What is seasonality?

## 15. Advanced questions
1. What is Simpson's paradox?

## 16. Interview questions
1. How do you present an insight?

## 17. Detailed solutions
**Practical exercise**

```python
s=pd.read_csv(D+'sales_flat.csv')
print((s.groupby('category').profit.sum()/s.groupby('category').revenue.sum()).round(3).sort_values().to_dict())
print(s.groupby('channel').profit.sum().round(0).to_dict())
```
Example: Electronics margin is lowest (~15-18%) yet drives most revenue -> cap electronics discounts.

**Beginner questions**

1. Exploring data to find structure, quality issues and patterns.

**Intermediate questions**

1. A repeating pattern tied to the calendar.

**Advanced questions**

1. A trend present in aggregated data reverses within subgroups.

**Interview questions**

1. What happened, how big, why it matters, what to do.

## 18. Completion checklist
- [ ] I can run univariate, bivariate and time-series EDA
- [ ] I can find trends and seasonality
- [ ] I can run correlation analysis
- [ ] I can turn findings into insight statements
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
