# Lesson 5: Communicating Results to Stakeholders

> Module: 07-DATA-CLEANING-AND-EDA | Lesson file: `05-communicating-results.md`

## 1. Topic introduction
Analysis only matters if people understand and act. Learn the one-page structure for analytical findings.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Structure a findings summary (BLUF)
- Choose supporting visuals
- Explain methods and caveats simply
- Tailor to technical vs non-technical audiences

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**BLUF (bottom line up front):** Headline -> 3 supporting findings with numbers -> recommendation and expected impact -> caveats/assumptions -> next steps.
**Audience rules:** executives want decisions and impact in 1 page; managers want segments and actions; analysts want method and data notes (put in an appendix).
**Visuals:** one chart per message; title = the takeaway; highlight the key bar/line.
**Caveats:** data period, exclusions (cancelled orders), definitions (what is 'revenue'), sample size and uncertainty.
**Email format:** Subject = the answer. First line = the answer. Then bullets. Attach the file/dashboard link.

## 5. Why it is important
Interview question: 'How do you communicate insights to non-technical stakeholders?'

## 6. Real-world business example
Instead of 'The p-value is 0.001', say 'Month-to-month customers are far more likely to leave; this is very unlikely to be chance.'

## 7. Syntax or formula
Headline | 3 findings (with numbers) | Recommendation | Caveats | Next steps

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
y = s.groupby(s.order_date.dt.year).revenue.sum()
growth = (y[2025] / y[2024] - 1) * 100
top = s[s.order_date.dt.year == 2025].groupby('category').revenue.sum().nlargest(1)
print(f'HEADLINE: Revenue grew {growth:.1f}% in 2025 to Rs. {y[2025]/1e6:.1f}M.')
print(f'FINDING: {top.index[0]} contributed Rs. {top.iloc[0]/1e6:.1f}M ({top.iloc[0]/y[2025]*100:.0f}% of revenue).')
print('RECOMMENDATION: protect margin on this category; cap discounts at 10% and track weekly.')
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Load. |
| `y = s.groupby(s.order_date.dt.year).revenue.sum()` | Revenue by year. |
| `growth = (y[2025] / y[2024] - 1) * 100` | Growth in 2025. |
| `top = s[s.order_date.dt.year == 2025].groupby('category').revenue.sum().nlargest(1)` | Top category in 2025. |
| `print(f'HEADLINE: Revenue grew {growth:.1f}% in 2025 to Rs. {y[2025]/1e6:.1f}M.')` | Headline with a number. |
| `print(f'FINDING: {top.index[0]} contributed Rs. {top.iloc[0]/1e6:.1f}M ({top.iloc[0]/y[2025]*100:.0f}% of revenue).')` | Supporting finding. |
| `print('RECOMMENDATION: protect margin on this category; cap discounts at 10% and track weekly.')` | Action. |

## 9. Practical exercise
Write a 5-line summary (headline, 2 findings, recommendation, caveat) of the churn dataset for the CEO.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
HEADLINE: Revenue grew 22.4% in 2025 to Rs. 20.8M.
FINDING: Electronics contributed Rs. 11.8M (57% of revenue).
RECOMMENDATION: protect margin on this category; cap discounts at 10% and track weekly.
```

**Practical exercise - what your answer should produce:**

```text
HEADLINE: 31% of customers have churned.
FINDING: month-to-month customers churn at 48% vs 10% for annual or longer contracts.
RECOMMENDATION: offer an annual-plan incentive to month-to-month customers.
CAVEAT: associations from one snapshot; test the offer with an A/B experiment.
```

## 11. Common mistakes
- Burying the answer.
- Jargon.
- Too many charts.
- No recommendation.

## 12. Best practices
- Pyramid principle.
- One idea per slide.
- Rehearse the 60-second version.

## 13. Beginner questions
1. What is BLUF?

## 14. Intermediate questions
1. How do you adapt for executives?

## 15. Advanced questions
1. How do you explain uncertainty simply?

## 16. Interview questions
1. How do you communicate insights to non-technical stakeholders?

## 17. Detailed solutions
**Practical exercise**

```python
c=pd.read_csv(D+'churn.csv'); r=(c.churned=='Yes').mean(); m=(c[c.contract=='Month-to-month'].churned=='Yes').mean()
print(f'HEADLINE: {r:.0%} of customers have churned.')
print(f'FINDING: month-to-month customers churn at {m:.0%} vs {(c[c.contract!="Month-to-month"].churned=="Yes").mean():.0%} for annual or longer contracts.')
print('RECOMMENDATION: offer an annual-plan incentive to month-to-month customers.')
print('CAVEAT: associations from one snapshot; test the offer with an A/B experiment.')
```
Numbers first, action second, caveat last.

**Beginner questions**

1. Bottom line up front: give the answer first.

**Intermediate questions**

1. One page, decisions, impact, minimal method.

**Advanced questions**

1. Use ranges and plain words: 'likely between 29% and 32%'.

**Interview questions**

1. Lead with the answer and impact, use simple visuals and plain language, give a clear recommendation and caveats.

## 18. Completion checklist
- [ ] I can structure a findings summary (BLUF)
- [ ] I can choose supporting visuals
- [ ] I can explain methods and caveats simply
- [ ] I can tailor to technical vs non-technical audiences
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
