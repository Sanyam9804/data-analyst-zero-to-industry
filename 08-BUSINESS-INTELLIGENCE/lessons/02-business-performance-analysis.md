# Lesson 2: Revenue, Profit, Customer Segmentation and Sales Analysis

> Module: 08-BUSINESS-INTELLIGENCE | Lesson file: `02-business-performance-analysis.md`

## 1. Topic introduction
Core analyses behind commercial dashboards.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Decompose revenue and profit
- Do price-volume-mix thinking
- Segment customers and products (ABC/Pareto)
- Analyse sales by region/channel/product

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
- **Revenue decomposition:** Revenue = Orders x AOV; AOV = Items per order x price per item. **Profit** = Revenue - COGS - discounts - operating costs; **margin %** = profit / revenue.
- **Price/volume/mix:** change in revenue = volume effect + price effect + mix effect (shift toward higher/lower priced items).
- **Segmentation:** by value (RFM tiers, ABC), by behaviour (new vs repeat), by demographics (region, age).
- **Pareto / ABC:** A = items making the first 80% of revenue, B = next 15%, C = last 5%.
- **Sales analysis cuts:** time (trend, seasonality), place (region/channel), product (category/brand), people (rep).
- Always compare to a benchmark: last period, last year, target.

## 5. Why it is important
These are the first analyses requested in nearly every retail/e-commerce analyst job.

## 6. Real-world business example
ABC analysis tells ops which products deserve strict stock control.

## 7. Syntax or formula
Revenue = Orders x AOV
Margin % = Profit / Revenue
Contribution = segment change / total change

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv')
p = s.groupby('product_name').revenue.sum().sort_values(ascending=False)
cum = p.cumsum() / p.sum()
abc = pd.cut(cum, [0, .8, .95, 1.0001], labels=['A', 'B', 'C'])
print(abc.value_counts().to_dict())
print(round(p[abc == 'A'].sum() / p.sum(), 3))
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv')` | Load. |
| `p = s.groupby('product_name').revenue.sum().sort_values(ascending=False)` | Revenue per product. |
| `cum = p.cumsum() / p.sum()` | Cumulative share. |
| `abc = pd.cut(cum, [0, .8, .95, 1.0001], labels=['A', 'B', 'C'])` | ABC classes. |
| `print(abc.value_counts().to_dict())` | Number of products in each class. |
| `print(round(p[abc == 'A'].sum() / p.sum(), 3))` | A products' share of revenue (~80%). |

## 9. Practical exercise
Segment customers into High/Medium/Low value using revenue terciles and report the share of revenue each tier contributes.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
{'A': 53, 'B': 37, 'C': 30}
0.797
```

**Practical exercise - what your answer should produce:**

```text
{'Low': 0.03, 'Medium': 0.169, 'High': 0.801}
```

## 11. Common mistakes
- Averaging margins instead of ratio of totals.
- Ignoring returns.
- Comparing unlike periods.

## 12. Best practices
- Use consistent definitions.
- Show contribution, not only totals.

## 13. Beginner questions
1. What is AOV?

## 14. Intermediate questions
1. What is ABC analysis?

## 15. Advanced questions
1. Revenue up 10%, profit flat. Why?

## 16. Interview questions
1. How would you segment customers?

## 17. Detailed solutions
**Practical exercise**

```python
s=pd.read_csv(D+'sales_flat.csv'); r=s.groupby('customer_id').revenue.sum(); t=pd.qcut(r,3,labels=['Low','Medium','High']); print((r.groupby(t,observed=True).sum()/r.sum()).round(3).to_dict())
```
Top tercile typically contributes more than 60% of revenue.

**Beginner questions**

1. Average order value = revenue / orders.

**Intermediate questions**

1. Classifying items by cumulative contribution (A top 80%).

**Advanced questions**

1. Lower margin mix or higher discounts/costs; check price, volume, mix and costs.

**Interview questions**

1. By value (RFM), behaviour (frequency/recency) and attributes; then tailor actions.

## 18. Completion checklist
- [ ] I can decompose revenue and profit
- [ ] I can do price-volume-mix thinking
- [ ] I can segment customers and products (ABC/Pareto)
- [ ] I can analyse sales by region/channel/product
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
