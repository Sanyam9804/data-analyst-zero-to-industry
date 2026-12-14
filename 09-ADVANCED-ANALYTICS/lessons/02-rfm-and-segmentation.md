# Lesson 2: Customer Segmentation and RFM Analysis

> Module: 09-ADVANCED-ANALYTICS | Lesson file: `02-rfm-and-segmentation.md`

## 1. Topic introduction
RFM turns purchase history into actionable segments using Recency, Frequency and Monetary value.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Compute R, F and M per customer
- Score with quintiles
- Create named segments
- Recommend actions per segment

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**R** days since last order (lower is better), **F** number of orders, **M** total spend. Score each 1-5 with quantiles (`pd.qcut`; rank first for ties). Combine into segments: Champions (R5 F5), Loyal, Potential loyalists, New, At risk, Cannot lose, Hibernating.
Actions: Champions -> early access/referrals; At risk -> win-back offers; New -> onboarding; Hibernating -> low-cost reactivation or stop spend.
Also: k-means clustering on standardised features is an optional, more advanced alternative.

## 5. Why it is important
RFM is the standard first segmentation for CRM and marketing teams.

## 6. Real-world business example
Targeting a win-back campaign at 'At risk' customers instead of everyone saves budget.

## 7. Syntax or formula
score = pd.qcut(metric.rank(method='first'), 5, labels=[1..5])

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
g = s.groupby('customer_id').agg(last=('order_date', 'max'), F=('order_id', 'nunique'), M=('revenue', 'sum'))
g['R'] = (pd.Timestamp('2025-12-31') - g['last']).dt.days
g['r'] = pd.qcut(g.R.rank(method='first', ascending=False), 5, labels=[1, 2, 3, 4, 5]).astype(int)
g['f'] = pd.qcut(g.F.rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)
g['m'] = pd.qcut(g.M.rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)
g['seg'] = np.select([(g.r >= 4) & (g.f >= 4), g.f >= 4, (g.r <= 2) & (g.f >= 3)], ['Champions', 'Loyal', 'At risk'], 'Others')
print(g.groupby('seg').agg(customers=('M', 'size'), revenue=('M', 'sum')).round(0).sort_values('revenue', ascending=False))
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load. |
| `g = s.groupby('customer_id').agg(last=('order_date', 'max'), F=('order_id', 'nunique'), M=('revenue', 'sum'))` | Per-customer base. |
| `g['R'] = (pd.Timestamp('2025-12-31') - g['last']).dt.days` | Recency in days. |
| `g['r'] = pd.qcut(g.R.rank(method='first', ascending=False), 5, labels=[1, 2, 3, 4, 5]).astype(int)` | Recent = high score. |
| `g['f'] = pd.qcut(g.F.rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)` | Frequency score. |
| `g['m'] = pd.qcut(g.M.rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)` | Monetary score. |
| `g['seg'] = np.select([(g.r >= 4) & (g.f >= 4), g.f >= 4, (g.r <= 2) & (g.f >= 3)], ['Champions', 'Loyal', 'At risk'], 'Others')` | Named segments. |
| `print(g.groupby('seg').agg(customers=('M', 'size'), revenue=('M', 'sum')).round(0).sort_values('revenue', ascending=False))` | Size and revenue per segment. |

## 9. Practical exercise
Add the share of total revenue per segment and recommend one action per segment.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
           customers     revenue
seg                             
Champions        351  30200436.0
Loyal            231  11308857.0
Others           740   7511604.0
At risk          133   2563402.0
```

**Practical exercise - what your answer should produce:**

```text
{'At risk': 0.05, 'Champions': 0.585, 'Loyal': 0.219, 'Others': 0.146}
```

## 11. Common mistakes
- Scoring with ties failing in qcut (use rank).
- Reversing recency direction.
- Not acting on segments.

## 12. Best practices
- Fix the as-of date.
- Review segment sizes.

## 13. Beginner questions
1. What does RFM stand for?

## 14. Intermediate questions
1. How do you handle ties in qcut?

## 15. Advanced questions
1. Which segment is the win-back target?

## 16. Interview questions
1. Alternatives to RFM?

## 17. Detailed solutions
**Practical exercise**

```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
g=s.groupby('customer_id').agg(last=('order_date','max'),F=('order_id','nunique'),M=('revenue','sum')); g['R']=(pd.Timestamp('2025-12-31')-g['last']).dt.days; g['r']=pd.qcut(g.R.rank(method='first',ascending=False),5,labels=False)+1; g['f']=pd.qcut(g.F.rank(method='first'),5,labels=False)+1; g['seg']=np.select([(g.r>=4)&(g.f>=4),g.f>=4,(g.r<=2)&(g.f>=3)],['Champions','Loyal','At risk'],'Others'); print((g.groupby('seg').M.sum()/g.M.sum()).round(3).to_dict())
```
Champions/Loyal typically hold a large share of revenue.

**Beginner questions**

1. Recency, Frequency, Monetary.

**Intermediate questions**

1. Rank the metric with method='first' before qcut.

**Advanced questions**

1. Customers who bought frequently but not recently (At risk).

**Interview questions**

1. Clustering (k-means), value-tier, behavioural segments, predictive CLV.

## 18. Completion checklist
- [ ] I can compute R, F and M per customer
- [ ] I can score with quintiles
- [ ] I can create named segments
- [ ] I can recommend actions per segment
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
