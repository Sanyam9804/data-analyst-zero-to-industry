# Lesson 4: Data Storytelling, Insight Generation and Actionable Recommendations

> Module: 08-BUSINESS-INTELLIGENCE | Lesson file: `04-data-storytelling-and-recommendations.md`

## 1. Topic introduction
Turn numbers into a narrative that triggers action.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Structure a data story (context, conflict, resolution)
- Generate insights that are specific and actionable
- Quantify the impact of a recommendation
- Present to stakeholders

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**Story structure:** Context (goal, baseline) -> Tension (what is wrong or surprising, with numbers) -> Evidence (2-3 charts) -> Resolution (recommended action) -> Impact (rupees/percent) -> Risks and next steps.
**Insight test (SMART-ish):** Is it *specific* (numbers), *new* (not obvious), *relevant* (ties to a goal), *actionable* (someone can act)?
**From insight to recommendation:** Insight: 'Month-to-month churn is 48%'. Recommendation: 'Offer a 10% discount for annual plans to month-to-month customers with 3+ tickets'. Impact: 'If 20% accept and churn falls to the annual level, we save ~X customers worth Rs. Y/month'. Metric to monitor: churn % of the targeted group vs a control group.
**Presenting:** 1 message per slide, headline titles, rehearse, expect 'so what?', and prepare the appendix.

## 5. Why it is important
Hiring managers assess storytelling through case-study questions and project walkthroughs.

## 6. Real-world business example
From 'Electronics margin is 17%' to 'cap electronics discounts at 10%: +Rs. 0.8M profit per year'.

## 7. Syntax or formula
Impact = affected customers x expected change x value per customer

## 8. Step-by-step demonstration
**The code**

```python
c = pd.read_csv(D + 'churn.csv')
risk = c[(c.churned == 'No') & (c.contract == 'Month-to-month') & (c.support_tickets_6m >= 3)]
rev_at_risk = risk.monthly_charges.sum()
save_rate = 0.20
print(len(risk), round(rev_at_risk), round(rev_at_risk * save_rate))
```

**Line by line**

| Line | What it does |
|---|---|
| `c = pd.read_csv(D + 'churn.csv')` | Churn data. |
| `risk = c[(c.churned == 'No') & (c.contract == 'Month-to-month') & (c.support_tickets_6m >= 3)]` | At-risk active customers. |
| `rev_at_risk = risk.monthly_charges.sum()` | Monthly revenue of that group. |
| `save_rate = 0.20` | Assumption: 20% can be saved. |
| `print(len(risk), round(rev_at_risk), round(rev_at_risk * save_rate))` | Customers, revenue at risk, revenue saved per month if the assumption holds. |

## 9. Practical exercise
Write a recommendation (insight, action, expected impact, how to measure, risk) for reducing returns using sales_flat.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
231 192269 38454
```

**Practical exercise - what your answer should produce:**

```text
{'Beauty': 0.06, 'Fashion': 0.059, 'Books & Stationery': 0.057, 'Home & Kitchen': 0.051, 'Sports': 0.05, 'Electronics': 0.045}
```

## 11. Common mistakes
- Presenting charts without a recommendation.
- Recommendations with no impact estimate.
- Overclaiming certainty.

## 12. Best practices
- State assumptions.
- Define success metric and test design.

## 13. Beginner questions
1. What is a data story?

## 14. Intermediate questions
1. What makes an insight actionable?

## 15. Advanced questions
1. How do you quantify impact?

## 16. Interview questions
1. Explain a project insight and recommendation.

## 17. Detailed solutions
**Practical exercise**

```python
s=pd.read_csv(D+'sales_flat.csv'); r=s[s.status=='Returned'].groupby('category').revenue.sum()/s.groupby('category').revenue.sum(); print(r.round(3).sort_values(ascending=False).to_dict())
```
Pick the category with the highest return share, propose a fix (better size guides/QA), estimate impact = returned revenue x reduction %.

**Beginner questions**

1. A narrative built on evidence that leads to a decision.

**Intermediate questions**

1. Someone can take a specific action based on it.

**Advanced questions**

1. Affected population x expected change x value, with stated assumptions and a range.

**Interview questions**

1. State finding with numbers, why it matters, action, expected impact and how you'd measure it.

## 18. Completion checklist
- [ ] I can structure a data story (context, conflict, resolution)
- [ ] I can generate insights that are specific and actionable
- [ ] I can quantify the impact of a recommendation
- [ ] I can present to stakeholders
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
