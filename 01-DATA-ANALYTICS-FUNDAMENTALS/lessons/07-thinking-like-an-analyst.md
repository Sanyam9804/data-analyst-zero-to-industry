# Lesson 7: Thinking Like an Analyst (Questions, Hypotheses, Metrics)

> Module: 01-DATA-ANALYTICS-FUNDAMENTALS | Lesson file: `07-thinking-like-an-analyst.md`

## 1. Topic introduction
Tools are easy; framing problems is the real skill. Learn a repeatable way to turn a vague request into an analysis plan.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Turn a vague request into a precise question
- Write a hypothesis and the metric that tests it
- Apply a simple 'metric tree' to break a KPI down
- Plan an analysis in five lines

## 3. Prerequisites
None - this lesson starts from zero.

## 4. Concept explanation
**The 5-line analysis plan**
1. **Decision:** what will change because of this?
2. **Question:** one precise, measurable question.
3. **Metric:** definition, numerator, denominator, time period.
4. **Cut:** by which dimensions (region, channel, product, customer segment, time)?
5. **Output:** table, chart or dashboard, for whom, by when.

**Metric tree** - break a KPI into drivers so you know where to look:
`Revenue = Orders x Average order value`; `Orders = Customers x Orders per customer`; `AOV = Items per order x Average item price`.

**Hypothesis style:** "If X then Y because Z, measured by M." Example: "If free shipping starts at Rs. 999, AOV will rise because customers add items, measured by AOV per order."

**Investigating a decline**: check (1) is it real (data issue?), (2) where (segment), (3) when (timing), (4) what changed (price, mix, promotion, supply), (5) so what (action).

## 5. Why it is important
This is the most-asked interview scenario: 'revenue declined, what do you do?'. A structured approach beats guessing.

## 6. Real-world business example
Request: 'Why are sales down?'. Plan: Decision = adjust promotions; Metric = monthly net revenue vs same month last year; Cuts = region, category, channel; Output = 1-page deck.

## 7. Syntax or formula
Revenue = Orders x AOV
AOV = Revenue / Orders
Mix effect: change in the share of high/low-margin items

## 8. Step-by-step demonstration
**The code**

```sql
SELECT EXTRACT(YEAR FROM o.order_date)::int AS year,
       COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(d.line_revenue) / COUNT(DISTINCT o.order_id)) AS aov,
       ROUND(SUM(d.line_revenue)) AS revenue
FROM orders o JOIN sales_detail d USING (order_id)
WHERE o.status <> 'Cancelled' GROUP BY 1 ORDER BY 1;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT EXTRACT(YEAR FROM o.order_date)::int AS year,` | Year. |
| `       COUNT(DISTINCT o.order_id) AS orders,` | Driver 1: number of orders. |
| `       ROUND(SUM(d.line_revenue) / COUNT(DISTINCT o.order_id)) AS aov,` | Driver 2: average order value. |
| `       ROUND(SUM(d.line_revenue)) AS revenue` | Result = orders x AOV (approximately, before rounding). |
| `FROM orders o JOIN sales_detail d USING (order_id)` | Orders and their line revenue. |
| `WHERE o.status <> 'Cancelled' GROUP BY 1 ORDER BY 1;` | Valid orders only. |

## 9. Practical exercise
Using the metric tree, decide from the demo output whether 2025's revenue growth came mainly from more orders or higher AOV. Write one sentence.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
 year | orders | aov  | revenue  
------+--------+------+----------
 2023 |   3080 | 4504 | 13873157
 2024 |   3787 | 4477 | 16955676
 2025 |   4534 | 4578 | 20755466
(3 rows)
```

**Practical exercise - what your answer should produce:**

```text
Orders grew faster than AOV, so growth is volume-led (confirm with the numbers from the demo).
```

## 11. Common mistakes
- Starting queries without a defined metric.
- Looking only at the total and never at segments.
- Forgetting to check whether the data itself changed (tracking bug, new data source).

## 12. Best practices
- Write the metric definition before the query.
- Decompose KPIs into drivers.
- State the comparison base (vs last year? target?).

## 13. Beginner questions
1. What is a hypothesis in analytics?

## 14. Intermediate questions
1. Break down revenue into drivers.

## 15. Advanced questions
1. Revenue is down 10% YoY. Give your investigation steps.

## 16. Interview questions
1. How would you investigate declining revenue?
2. How do you handle a vague request?

## 17. Detailed solutions
**Practical exercise**

```text
Compare 2024 vs 2025 growth % of orders and of AOV; whichever grew more is the main driver.
```


**Beginner questions**

1. A testable statement about cause and effect that a metric can confirm or reject.

**Intermediate questions**

1. Revenue = number of customers x orders per customer x average order value.

**Advanced questions**

1. 1) Validate data/definitions. 2) Compare orders vs AOV. 3) Slice by region/category/channel/customer segment. 4) Check timing, promotions, stock-outs, pricing. 5) Quantify each factor and recommend action.

**Interview questions**

1. Use the five steps: validate, decompose, segment, find what changed, recommend and quantify impact.
2. Ask clarifying questions about decision, metric, period, audience; confirm in writing before analysing.

## 18. Completion checklist
- [ ] I can turn a vague request into a precise question
- [ ] I can write a hypothesis and the metric that tests it
- [ ] I can apply a simple 'metric tree' to break a KPI down
- [ ] I can plan an analysis in five lines
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
