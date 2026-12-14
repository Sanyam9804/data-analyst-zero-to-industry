# Lesson 3: The Data Analytics Lifecycle (Collection to Storytelling)

> Module: 01-DATA-ANALYTICS-FUNDAMENTALS | Lesson file: `03-data-lifecycle-collection-to-storytelling.md`

## 1. Topic introduction
Every analysis passes through the same stages. Learn the seven stages, what happens in each, and see a real mini-example run on messy data.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Name and order the stages of the analytics lifecycle
- Explain collection, processing, cleaning, transformation, analysis, visualisation and storytelling
- Spot data quality problems in a raw file
- Connect each stage to a tool

## 3. Prerequisites
None - this lesson starts from zero.

## 4. Concept explanation
**The lifecycle**

| # | Stage | Question it answers | Typical tools |
|---|---|---|---|
| 0 | Business question | What decision are we supporting? | Meetings, notes |
| 1 | **Data collection** | Where is the data? | SQL, APIs, exports, surveys, web forms |
| 2 | **Data processing** | Is it loaded in a usable form? | Power Query, pandas, ETL |
| 3 | **Data cleaning** | Is it correct and consistent? | Excel, SQL, pandas |
| 4 | **Data transformation** | Is it shaped for the analysis? | Calculated columns, joins, pivots |
| 5 | **Data analysis** | What is happening and why? | SQL, pivot tables, Python, statistics |
| 6 | **Data visualisation** | How do I show it clearly? | Power BI, Excel, Matplotlib |
| 7 | **Data storytelling** | What should the audience do? | Slides, dashboards, short memos |

**Analysts spend 50-70% of their time on stages 1-4.** Clean data is not glamorous, but wrong data makes every later stage wrong.

**Real-world example (ShopSphere):** Question: "Is our festive discounting hurting profit?" Collect orders + sales + products (SQL). Clean: remove cancelled orders. Transform: compute profit per line. Analyse: compare profit % in Oct-Dec vs other months. Visualise: a line chart of margin by month. Story: "Margins drop 4 points in festive months because 20% discounts are used on low-margin Electronics; cap Electronics discounts at 10%."

## 5. Why it is important
Interviewers ask 'walk me through your project'. The lifecycle is the skeleton of a good answer.

## 6. Real-world business example
A bank collects loan applications (collection), loads them to a warehouse (processing), fixes missing incomes (cleaning), builds age bands (transformation), finds approval rates by band (analysis), charts them (visualisation) and recommends a policy change (storytelling).

## 7. Syntax or formula
Lifecycle = Question -> Collect -> Process -> Clean -> Transform -> Analyse -> Visualise -> Story -> Action -> (new question)

## 8. Step-by-step demonstration
**The code**

```python
raw = pd.read_csv(D + 'messy_sales.csv')
print('rows:', len(raw))
print('duplicate rows:', raw.duplicated().sum())
print('missing quantity:', raw['quantity'].isna().sum())
print(raw['region'].str.strip().str.title().value_counts())
clean = raw.drop_duplicates()
print('rows after de-dup:', len(clean))
```

**Line by line**

| Line | What it does |
|---|---|
| `raw = pd.read_csv(D + 'messy_sales.csv')` | COLLECT: load the raw file exactly as received. |
| `print('rows:', len(raw))` | Know the size before changing anything. |
| `print('duplicate rows:', raw.duplicated().sum())` | CLEAN check 1: exact duplicates. |
| `print('missing quantity:', raw['quantity'].isna().sum())` | CLEAN check 2: missing values. |
| `print(raw['region'].str.strip().str.title().value_counts())` | CLEAN check 3: standardise text, then count - 5 regions instead of 12 spellings. |
| `clean = raw.drop_duplicates()` | TRANSFORM/CLEAN: remove duplicates (keep a copy of raw!). |
| `print('rows after de-dup:', len(clean))` | Prove the change with a before/after count. |

## 9. Practical exercise
Using `messy_sales.csv`, count how many rows have a *negative or zero* quantity. Decide (and write down) what you would do with them and why.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
rows: 1555
duplicate rows: 55
missing quantity: 46
region
South      528
North      391
West       375
East       153
Central    108
Name: count, dtype: int64
rows after de-dup: 1500
```

**Practical exercise - what your answer should produce:**

```text
3
```

## 11. Common mistakes
- Cleaning in place and losing the raw file.
- Skipping the business question and diving into data.
- Not recording what you changed (no audit trail).

## 12. Best practices
- Keep raw data read-only; clean into a new file.
- Log every cleaning decision with counts.
- Validate after each stage (row counts, totals).

## 13. Beginner questions
1. List the stages of the analytics lifecycle in order.
2. Which stage usually takes the most time?

## 14. Intermediate questions
1. What is the difference between data cleaning and data transformation?

## 15. Advanced questions
1. After cleaning, row count dropped from 1,610 to 1,555. How do you justify this to a stakeholder?

## 16. Interview questions
1. Walk me through the lifecycle of a project you did.
2. How do you ensure data quality?

## 17. Detailed solutions
**Practical exercise**

```python
m = pd.read_csv(D + 'messy_sales.csv')
print((m['quantity'] <= 0).sum())
```
Quantities <= 0 are invalid for a sale. Do not silently delete: flag, ask the data owner (maybe returns), then exclude from revenue analysis and document the decision.

**Beginner questions**

1. Question, collection, processing, cleaning, transformation, analysis, visualisation, storytelling.
2. Collection and cleaning (about half or more of project time).

**Intermediate questions**

1. Cleaning fixes errors (duplicates, missing, typos). Transformation reshapes or derives data (joins, new columns, aggregation) for analysis.

**Advanced questions**

1. Show the log: 55 exact duplicate rows removed. Reconcile totals before/after and confirm the removed rows were true duplicates (same order_id and all fields).

**Interview questions**

1. Use the 7-stage skeleton with one sentence and one number per stage.
2. Profile (types, nulls, duplicates, ranges), validate against source totals, document rules, re-run checks after every transformation.

## 18. Completion checklist
- [ ] I can name and order the stages of the analytics lifecycle
- [ ] I can explain collection, processing, cleaning, transformation, analysis, visualisation and storytelling
- [ ] I can spot data quality problems in a raw file
- [ ] I can connect each stage to a tool
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
