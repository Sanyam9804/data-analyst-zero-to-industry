# Lesson 1: The Professional Cleaning Workflow - Requirements, Inspection and Profiling

> Module: 07-DATA-CLEANING-AND-EDA | Lesson file: `01-cleaning-workflow-and-profiling.md`

## 1. Topic introduction
A repeatable seven-step method to go from a raw file to analysis-ready data, starting with understanding what the business needs.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Translate a business request into data requirements
- Inspect and profile a dataset
- Identify data-quality issue types
- Write a cleaning plan before changing anything

## 3. Prerequisites
None.

## 4. Concept explanation
**The 7 steps:** 1) Understand the business question and grain (what is one row?). 2) Inspect (shape, types, samples). 3) Profile (missing %, unique counts, ranges, patterns). 4) List issues and decide a rule for each (fix, flag, drop, ask). 5) Clean in code, in order, logging counts. 6) Validate (totals, constraints, spot checks). 7) Document (data dictionary + cleaning log) and save a new file; never overwrite raw.
**Issue types:** missing values, duplicates, inconsistent formatting/case/spelling, wrong data types, impossible values, outliers, mixed units/currencies, inconsistent categories, broken referential integrity, date format mix.
**Decisions need a rule and an owner:** e.g., quantity <= 0 -> flag and exclude from revenue; ask the source system owner whether they are returns.

## 5. Why it is important
Dirty data silently produces wrong numbers; a documented method is what makes your analysis trustworthy.

## 6. Real-world business example
A manager sends a CSV export and asks for revenue by region by Friday. Profiling first finds 55 duplicate lines that would overstate revenue by 3-4%.

## 7. Syntax or formula
profile = dtype, % missing, n unique, min, max, top values
clean_log = {rule: rows_affected}

## 8. Step-by-step demonstration
**The code**

```python
m = pd.read_csv(D + 'messy_sales.csv')
prof = pd.DataFrame({'dtype': m.dtypes.astype(str), 'missing': m.isna().sum(), 'unique': m.nunique()})
print(prof)
print('duplicates:', m.duplicated().sum())
print(m.region.value_counts().head(8).to_dict())
print(m.quantity.describe().round(1).to_dict())
```

**Line by line**

| Line | What it does |
|---|---|
| `m = pd.read_csv(D + 'messy_sales.csv')` | Load raw. |
| `prof = pd.DataFrame({'dtype': m.dtypes.astype(str), 'missing': m.isna().sum(), 'unique': m.nunique()})` | Per-column profile. |
| `print(prof)` | Show it. |
| `print('duplicates:', m.duplicated().sum())` | Exact duplicate rows. |
| `print(m.region.value_counts().head(8).to_dict())` | Spot inconsistent labels. |
| `print(m.quantity.describe().round(1).to_dict())` | Ranges reveal impossible values (min < 0, max 250). |

## 9. Practical exercise
Profile messy_customers.csv: list at least 5 distinct issue types you can detect and the count of each (use pandas).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
                dtype  missing  unique
order_id        int64        0    1419
order_date        str        0     882
customer_id     int64        0     675
region            str        0      15
category          str        0       9
product_name      str        0     120
quantity      float64       46       9
unit_price        str        0     142
discount_pct  float64       30       5
revenue       float64        0     623
duplicates: 55
{'South': 479, 'North': 369, 'West': 343, 'East': 140, 'Central': 99, 'south': 25, ' SOUTH  ': 24, 'west': 17}
{'count': 1509.0, 'mean': 1.5, 'std': 7.9, 'min': -2.0, '25%': 1.0, '50%': 1.0, '75%': 1.0, 'max': 250.0}
```

**Practical exercise - what your answer should produce:**

```text
dup ids 30
missing email 55 invalid 65
gender values <StringArray>
['Female', 'Male', 'Not specified', 'female', 'F', 'male', 'M']
Length: 7, dtype: str
missing birth 46
cities 21
```

## 11. Common mistakes
- Cleaning before understanding the question.
- Overwriting the raw file.
- Dropping rows without a rule.
- No before/after counts.

## 12. Best practices
- Keep raw read-only.
- Log every rule.
- Validate totals after cleaning.

## 13. Beginner questions
1. What is the grain of a dataset?

## 14. Intermediate questions
1. Why keep a cleaning log?

## 15. Advanced questions
1. Quantities are negative. What do you do?

## 16. Interview questions
1. How do you handle missing data?

## 17. Detailed solutions
**Practical exercise**

```python
m = pd.read_csv(D+'messy_customers.csv')
print('dup ids', m.customer_id.duplicated().sum())
print('missing email', m.email.isna().sum(), 'invalid', (~m.email.dropna().str.contains('@')).sum())
print('gender values', m.gender.unique())
print('missing birth', m.birth_date.isna().sum())
print('cities', m.city.nunique())
```
See `answers/cleaning_log.json` for the full list.

**Beginner questions**

1. What one row represents.

**Intermediate questions**

1. So results are reproducible and auditable.

**Advanced questions**

1. Investigate (returns?), flag, exclude from revenue with a documented rule, ask the data owner.

**Interview questions**

1. Understand why it is missing, then drop, impute (median/mode/model) or flag, depending on impact; document the choice.

## 18. Completion checklist
- [ ] I can translate a business request into data requirements
- [ ] I can inspect and profile a dataset
- [ ] I can identify data-quality issue types
- [ ] I can write a cleaning plan before changing anything
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
