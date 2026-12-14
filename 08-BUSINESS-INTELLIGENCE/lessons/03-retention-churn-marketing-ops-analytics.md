# Lesson 3: Retention, Churn, Marketing, Funnel and Operational Analytics

> Module: 08-BUSINESS-INTELLIGENCE | Lesson file: `03-retention-churn-marketing-ops-analytics.md`

## 1. Topic introduction
The analytics families used by growth, marketing and operations teams.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Compute retention and churn
- Compute marketing metrics (CTR, CVR, CAC, ROAS, ROI)
- Analyse a funnel
- Define operational KPIs

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
- **Retention** = customers active in period t+1 who were active in t / customers active in t. **Churn** = 1 - retention (needs a definition of 'active').
- **Marketing:** CTR = clicks/impressions; CVR = conversions/clicks; CPC = spend/clicks; **CAC** = spend / new customers; **ROAS** = revenue / spend; **ROI** = (revenue - spend) / spend; CLV ~ margin x expected lifetime.
- **Funnel:** sessions -> product view -> cart -> checkout -> purchase; step conversion and overall conversion; find the largest drop.
- **Operational:** fulfilment time (order -> ship), on-time %, stock-out rate, days of cover, return rate, cancellation rate, support tickets per 100 orders.

## 5. Why it is important
Different teams use different metrics; analysts translate each into formulas.

## 6. Real-world business example
Marketing: shift budget from low-ROAS to high-ROAS channels after checking saturation.

## 7. Syntax or formula
CAC = spend / new customers
ROAS = revenue / spend
Step conversion = users at step n / users at step n-1

## 8. Step-by-step demonstration
**The code**

```python
e = pd.read_csv(D + 'ecommerce_sessions.csv')
steps = ['viewed_product', 'added_to_cart', 'started_checkout', 'purchased']
n = [len(e)] + [int(e[x].sum()) for x in steps]
print(n)
print([round(b / a, 3) for a, b in zip(n[:-1], n[1:])])
m = pd.read_csv(D + 'marketing_campaigns.csv').groupby('channel')[['spend', 'revenue']].sum()
print((m.revenue / m.spend).round(2).sort_values(ascending=False).to_dict())
```

**Line by line**

| Line | What it does |
|---|---|
| `e = pd.read_csv(D + 'ecommerce_sessions.csv')` | Web sessions. |
| `steps = ['viewed_product', 'added_to_cart', 'started_checkout', 'purchased']` | Funnel steps. |
| `n = [len(e)] + [int(e[x].sum()) for x in steps]` | Counts at each step. |
| `print(n)` | Sessions -> view -> cart -> checkout -> purchase. |
| `print([round(b / a, 3) for a, b in zip(n[:-1], n[1:])])` | Step conversion rates: the biggest leak is view -> cart. |
| `m = pd.read_csv(D + 'marketing_campaigns.csv').groupby('channel')[['spend', 'revenue']].sum()` | Marketing by channel. |
| `print((m.revenue / m.spend).round(2).sort_values(ascending=False).to_dict())` | ROAS by channel. |

## 9. Practical exercise
Compute conversion rate by device and by channel; name the weakest combination.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
[20000, 13853, 3403, 1956, 1451]
[0.693, 0.246, 0.575, 0.742]
{'Email': 8.51, 'Affiliate': 7.01, 'Facebook/Instagram': 3.62, 'Google Search': 2.98, 'YouTube': 2.85, 'Influencer': 1.4}
```

**Practical exercise - what your answer should produce:**

```text
                       mean  size
device channel                   
Mobile Social Media  0.0442  2419
       Paid Search   0.0519  2889
Tablet Social Media  0.0529   170
```

## 11. Common mistakes
- Averaging campaign ratios.
- Attribution confusion.
- Ignoring cohort size.

## 12. Best practices
- Define 'active' clearly.
- Report numerator/denominator.

## 13. Beginner questions
1. What is ROAS?

## 14. Intermediate questions
1. CAC formula?

## 15. Advanced questions
1. Conversion fell but traffic rose. Why?

## 16. Interview questions
1. How do you analyse a funnel?

## 17. Detailed solutions
**Practical exercise**

```python
e=pd.read_csv(D+'ecommerce_sessions.csv'); g=e.groupby(['device','channel']).purchased.agg(['mean','size']).round(4); print(g.sort_values('mean').head(3))
```
Tablet or Social Media rows likely lowest; check sample size too.

**Beginner questions**

1. Revenue divided by ad spend.

**Intermediate questions**

1. Total acquisition spend / new customers acquired.

**Advanced questions**

1. Lower-quality traffic, site/app issue, mix shift to lower-converting channels/devices.

**Interview questions**

1. Count users per step, compute step and overall conversion, segment to find where and for whom drop-offs occur.

## 18. Completion checklist
- [ ] I can compute retention and churn
- [ ] I can compute marketing metrics (CTR, CVR, CAC, ROAS, ROI)
- [ ] I can analyse a funnel
- [ ] I can define operational KPIs
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
