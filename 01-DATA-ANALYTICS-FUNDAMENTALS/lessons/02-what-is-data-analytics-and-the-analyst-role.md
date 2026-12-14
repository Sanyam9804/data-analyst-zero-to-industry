# Lesson 2: What Is Data Analytics? What Does a Data Analyst Do?

> Module: 01-DATA-ANALYTICS-FUNDAMENTALS | Lesson file: `02-what-is-data-analytics-and-the-analyst-role.md`

## 1. Topic introduction
Data analytics turns raw data into decisions. This lesson explains the job, the daily work and the skills of a Data Analyst so you know exactly what you are training for.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define data analytics in one sentence
- List the daily tasks of a Data Analyst
- Describe the core skills and tools
- Explain how analysts create business value

## 3. Prerequisites
None - this lesson starts from zero.

## 4. Concept explanation
**Data analytics** is the process of collecting, cleaning, examining and interpreting data to answer business questions and support decisions.

**A Data Analyst typically:**
1. Meets stakeholders to understand the question ("Why did Q3 sales fall in the South?").
2. Finds and extracts data (SQL queries, Excel files, APIs).
3. Cleans it (duplicates, missing values, wrong formats).
4. Analyses it (grouping, comparing, trends, statistics).
5. Visualises it (Excel/Power BI dashboards, charts).
6. Communicates findings and recommendations (slides, dashboards, short emails).
7. Maintains reports (weekly/monthly MIS, KPI dashboards).

**Skills ladder:** Excel -> SQL -> a BI tool (Power BI/Tableau) -> Python basics -> statistics -> communication. Communication is the skill that is most often missing in juniors.

**What an analyst is *not* paid for:** building complex models nobody uses. They are paid for *decisions improved*.

## 5. Why it is important
Knowing the real job prevents two mistakes: learning too many tools shallowly, and ignoring the business and communication side that hiring managers test in interviews.

## 6. Real-world business example
A category manager asks: 'Which products should we discount before Diwali?' The analyst pulls 3 years of sales (SQL), finds slow-moving high-stock products (inventory table), computes margins (Excel/pandas) and recommends 12 products with the discount % that still keeps margin above 15%.

## 7. Syntax or formula
Value of analysis = (Quality of question) x (Quality of data) x (Quality of communication)
If any factor is near zero the whole result is near zero.

## 8. Step-by-step demonstration
**The code**

```sql
SELECT category,
       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct/100.0))) AS revenue
FROM sales s JOIN products p USING (product_id)
GROUP BY category ORDER BY revenue DESC;
```

**Line by line**

| Line | What it does |
|---|---|
| `SELECT category,` | Group results by product category. |
| `       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct/100.0))) AS revenue` | Revenue = quantity x price after discount, summed per category. |
| `FROM sales s JOIN products p USING (product_id)` | Combine each sale line with its product to get the category. |
| `GROUP BY category ORDER BY revenue DESC;` | One row per category, biggest first - a first 'where is the money?' answer. |

## 9. Practical exercise
Pretend a manager asks 'Which channel brings the most orders?'. Write the business question precisely, name the table and columns you would use, then run a query.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
      category      | revenue  
--------------------+----------
 Electronics        | 30140436
 Home & Kitchen     |  9066663
 Fashion            |  8300618
 Sports             |  2656196
 Beauty             |  2546946
 Books & Stationery |  1338389
(6 rows)
```

**Practical exercise - what your answer should produce:**

```text
   channel   | orders 
-------------+--------
 Mobile App  |   3945
 Website     |   3393
 Marketplace |   2289
 Store       |   1774
(4 rows)
```

## 11. Common mistakes
- Starting analysis before the business question is clear.
- Reporting numbers without a recommendation.
- Believing the job is only 'make dashboards'.

## 12. Best practices
- Restate the question back to the stakeholder in one sentence.
- Always finish with: finding -> reason -> recommended action.
- Document assumptions.

## 13. Beginner questions
1. Define data analytics in one sentence.
2. Name three daily tasks of a Data Analyst.

## 14. Intermediate questions
1. Why is communication called the most underrated analyst skill?

## 15. Advanced questions
1. A manager says 'sales are bad, analyse it'. What do you do first?

## 16. Interview questions
1. What does a Data Analyst do?
2. Why do you want to be a Data Analyst?

## 17. Detailed solutions
**Practical exercise**

```sql
SELECT channel, COUNT(*) AS orders
FROM orders
WHERE status <> 'Cancelled'
GROUP BY channel
ORDER BY orders DESC;
```
Question: 'How many non-cancelled orders came through each sales channel 2023-2025?' Table `orders`, columns `channel`, `status`.

**Beginner questions**

1. Using data to answer business questions and support decisions.
2. Writing SQL queries, cleaning data, building dashboards/reports, presenting insights.

**Intermediate questions**

1. Insights have no value until stakeholders understand and act on them; technical skill alone does not change decisions.

**Advanced questions**

1. Clarify: which metric (revenue/orders/margin), which period and compared with what (last year/target), which segment. Agree on a definition before pulling data.

**Interview questions**

1. Collects, cleans, analyses and visualises data to answer business questions, then communicates recommendations.
2. Structure answer: curiosity about how data drives decisions, a concrete project you built, and what business value you want to create.

## 18. Completion checklist
- [ ] I can define data analytics in one sentence
- [ ] I can list the daily tasks of a Data Analyst
- [ ] I can describe the core skills and tools
- [ ] I can explain how analysts create business value
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
