# Lesson 1: What Is Data? Types of Data

> Module: 01-DATA-ANALYTICS-FUNDAMENTALS | Lesson file: `01-what-is-data-and-types-of-data.md`

## 1. Topic introduction
Everything an analyst does starts with data. In this lesson you learn what data is and the main ways it is classified, so you always know what you can (and cannot) do with a column.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define data, information and insight
- Tell structured, semi-structured and unstructured data apart
- Classify a column as quantitative (discrete/continuous) or qualitative (nominal/ordinal)
- Explain primary vs secondary data with an example

## 3. Prerequisites
None - this lesson starts from zero.

## 4. Concept explanation
**Data** is a recorded fact: a number, word, date, click or image. **Information** is data that has been organised so it answers a question. An **insight** is information that tells you what to do.

*Example:* `1299` is data. "The average order was Rs. 1,299" is information. "Orders under Rs. 1,000 are shrinking, so test a free-shipping threshold" is an insight.

**Structured vs unstructured**
- *Structured*: rows and columns with a fixed schema (Excel sheets, SQL tables, CSV). Easy to analyse.
- *Semi-structured*: has tags but no fixed table shape (JSON, XML, logs).
- *Unstructured*: free text, images, audio, video, PDFs. Needs extra processing before analysis.

**Quantitative vs qualitative**
- *Quantitative* (numbers you can calculate with): **discrete** (counts: orders, tickets) or **continuous** (measurements: price, weight, time).
- *Qualitative* (categories/labels): **nominal** (no order: city, gender, payment method) or **ordinal** (ordered: rating 1-5, "Low/Medium/High").

**Primary vs secondary**
- *Primary data* you collect yourself for this question (survey, A/B test, interviews).
- *Secondary data* was collected by someone else for another reason (company database, government statistics, Kaggle files).

**A trap:** ID columns and phone numbers look numeric but are *labels*; you never average them. Ratings (1-5) are ordinal; averaging them is common but you must remember the gaps are not equal.

## 5. Why it is important
Choosing a chart, a formula or a statistic depends on the data type. Averaging a nominal column or summing an ID is a classic beginner error that produces confident but meaningless numbers.

## 6. Real-world business example
ShopSphere (our fictional retailer) stores orders in SQL tables (structured), product reviews as free text (unstructured), and web click events as JSON (semi-structured). The analyst's first job on any project is to list which columns exist and what type each one is.

## 7. Syntax or formula
No formula. Use this decision rule for any column:

1. Can I do arithmetic on it in a meaningful way? -> **Quantitative** (discrete or continuous)
2. Is it a label? -> **Qualitative**: ordered labels = ordinal, unordered = nominal
3. Is it an identifier or date? -> **Identifier / time** (special handling)

## 8. Step-by-step demonstration
**The code**

```python
cust = pd.read_csv(D + 'customers.csv')
print(cust.shape)
print(cust.dtypes.head(8))
print(cust['segment'].value_counts())
print(round(cust['customer_id'].mean(), 1))
```

**Line by line**

| Line | What it does |
|---|---|
| `cust = pd.read_csv(D + 'customers.csv')` | Load the customers table (structured data) into a pandas DataFrame. |
| `print(cust.shape)` | Show (rows, columns). |
| `print(cust.dtypes.head(8))` | Show the technical type pandas guessed for each column. |
| `print(cust['segment'].value_counts())` | A qualitative (nominal) column: count each category. |
| `print(round(cust['customer_id'].mean(), 1))` | Meaningless: an ID is a label, so this 'average' tells you nothing. This is the trap. |

## 9. Practical exercise
Open `15-PRACTICE-LAB/datasets/products.csv`. For every column write its data type (nominal, ordinal, discrete, continuous, identifier, date, boolean). Then use pandas to count how many products are in each `category`.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
(2000, 12)
customer_id    int64
first_name       str
last_name        str
gender           str
birth_date       str
city             str
state            str
region           str
dtype: object
segment
Regular    1077
Budget      488
Premium     435
Name: count, dtype: int64
1000.5
```

**Practical exercise - what your answer should produce:**

```text
product_id        int64
product_name        str
category            str
subcategory         str
brand               str
unit_cost       float64
unit_price      float64
launch_date         str
is_active          bool
dtype: object
category
Electronics           28
Fashion               24
Home & Kitchen        22
Beauty                16
Sports                16
Books & Stationery    14
Name: count, dtype: int64
```

## 11. Common mistakes
- Treating IDs, phone numbers or PIN codes as numbers to sum or average.
- Assuming every number column is quantitative (a '1-5' satisfaction code is ordinal).
- Ignoring that the same column can be stored as text (e.g., 'Rs. 1,299') and so cannot be summed until cleaned.

## 12. Best practices
- Write a data dictionary (column, type, meaning, example) before analysing.
- Check types as the first step of every project.
- Keep identifiers as text so leading zeros and long numbers are not damaged.

## 13. Beginner questions
1. Is 'city' qualitative or quantitative?
2. Give one example each of discrete and continuous data.
3. Is a customer review text structured?

## 14. Intermediate questions
1. Why shouldn't you average `customer_id`?
2. Is a 1-5 star rating nominal, ordinal or continuous? Explain.

## 15. Advanced questions
1. A column `pincode` contains 110001, 400001, 560001. A teammate calculates its mean. What do you say and what type should it be?

## 16. Interview questions
1. What is the difference between data, information and insight?
2. Primary vs secondary data - which would you prefer and why?

## 17. Detailed solutions
**Practical exercise**

```python
p = pd.read_csv(D + 'products.csv')
print(p.dtypes)
print(p['category'].value_counts())
```
`product_id` identifier; `product_name`, `category`, `subcategory`, `brand` nominal; `unit_cost`, `unit_price` continuous; `launch_date` date; `is_active` boolean (nominal).

**Beginner questions**

1. Qualitative (nominal) - it is a label with no order.
2. Discrete: number of orders (0,1,2...). Continuous: order value in rupees or delivery time in hours.
3. No - it is unstructured text.

**Intermediate questions**

1. It is an identifier (a label); the arithmetic result has no business meaning.
2. Ordinal: categories with a natural order but unequal/unknown gaps.

**Advanced questions**

1. Pincode is a nominal label; store as text. A mean of pincodes is meaningless. If you need geography, group by pincode or map to region.

**Interview questions**

1. Data = raw facts; information = organised data that answers a question; insight = information that drives a decision.
2. Primary fits the question exactly but costs time/money; secondary is cheap and fast but may not match the question. Start with secondary, collect primary when gaps matter.

## 18. Completion checklist
- [ ] I can define data, information and insight
- [ ] I can tell structured, semi-structured and unstructured data apart
- [ ] I can classify a column as quantitative (discrete/continuous) or qualitative (nominal/ordinal)
- [ ] I can explain primary vs secondary data with an example
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
