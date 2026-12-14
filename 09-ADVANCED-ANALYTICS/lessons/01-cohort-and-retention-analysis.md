# Lesson 1: Cohort and Retention Analysis

> Module: 09-ADVANCED-ANALYTICS | Lesson file: `01-cohort-and-retention-analysis.md`

## 1. Topic introduction
Cohorts group customers by when they started so you can compare retention fairly.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define cohorts and activity periods
- Build a retention matrix in pandas
- Read a retention heatmap
- Spot improving or worsening cohorts

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**Cohort** = customers who first purchased in the same month. **Offset** = months since the cohort month. **Retention(offset k)** = customers from the cohort active in month k / cohort size.
Steps: (1) first-order month per customer, (2) activity table of customer-month, (3) join, compute offset, (4) pivot cohort x offset, (5) divide by cohort size, (6) heatmap.
Interpretation: month-0 is 100%; a steep drop at month 1 means weak onboarding; flat tails show a loyal core; later cohorts with higher retention show improvement.

## 5. Why it is important
Aggregate retention hides whether newer customers behave better or worse than older ones.

## 6. Real-world business example
Cohort retention shows the Jan-2024 cohort retains 6% in month 3.

## 7. Syntax or formula
offset = (activity_month - cohort_month) in months
retention = active_in_offset / cohort_size

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
s['m'] = s.order_date.dt.to_period('M')
first = s.groupby('customer_id').m.min().rename('cohort')
a = s[['customer_id', 'm']].drop_duplicates().join(first, on='customer_id')
a['offset'] = (a.m - a.cohort).apply(lambda x: x.n)
mat = a.pivot_table(index='cohort', columns='offset', values='customer_id', aggfunc='nunique')
ret = mat.div(mat[0], axis=0).round(3)
print(ret.loc['2024-01':'2024-03', [0, 1, 2, 3]])
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load. |
| `s['m'] = s.order_date.dt.to_period('M')` | Month period. |
| `first = s.groupby('customer_id').m.min().rename('cohort')` | Cohort month per customer. |
| `a = s[['customer_id', 'm']].drop_duplicates().join(first, on='customer_id')` | Activity table with cohort. |
| `a['offset'] = (a.m - a.cohort).apply(lambda x: x.n)` | Months since first purchase. |
| `mat = a.pivot_table(index='cohort', columns='offset', values='customer_id', aggfunc='nunique')` | Active customers per cohort and offset. |
| `ret = mat.div(mat[0], axis=0).round(3)` | Retention matrix. |
| `print(ret.loc['2024-01':'2024-03', [0, 1, 2, 3]])` | Three cohorts, first four months. |

## 9. Practical exercise
Compute the average month-1 retention across cohorts of 2024 and plot nothing - just report the number.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
offset     0      1      2      3
cohort                           
2024-01  1.0  0.275  0.225  0.200
2024-02  1.0  0.189  0.189  0.162
2024-03  1.0  0.189  0.270  0.216
```

**Practical exercise - what your answer should produce:**

```text
0.2211
```

## 11. Common mistakes
- Using calendar months instead of offsets.
- Immature cohorts (recent) included in averages.
- Counting orders instead of distinct customers.

## 12. Best practices
- Exclude incomplete periods.
- Use a heatmap.

## 13. Beginner questions
1. What is a cohort?

## 14. Intermediate questions
1. How is retention computed?

## 15. Advanced questions
1. Why are recent cohorts tricky?

## 16. Interview questions
1. Explain cohort analysis to a manager.

## 17. Detailed solutions
**Practical exercise**

```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
s['m']=s.order_date.dt.to_period('M'); f=s.groupby('customer_id').m.min().rename('c'); a=s[['customer_id','m']].drop_duplicates().join(f,on='customer_id'); a['o']=(a.m-a.c).apply(lambda x:x.n); mt=a.pivot_table(index='c',columns='o',values='customer_id',aggfunc='nunique'); r=mt.div(mt[0],axis=0); print(round(r.loc['2024-01':'2024-12',1].mean(),4))
```
Average of the month-1 column for 2024 cohorts.

**Beginner questions**

1. Customers grouped by start period.

**Intermediate questions**

1. Active in offset / cohort size.

**Advanced questions**

1. They have not had time to reach later offsets.

**Interview questions**

1. We track groups of customers who joined together to see how many keep buying over time.

## 18. Completion checklist
- [ ] I can define cohorts and activity periods
- [ ] I can build a retention matrix in pandas
- [ ] I can read a retention heatmap
- [ ] I can spot improving or worsening cohorts
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
