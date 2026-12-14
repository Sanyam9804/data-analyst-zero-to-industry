# Lesson 2: Fixing Missing Values, Duplicates, Outliers, Formats and Types

> Module: 07-DATA-CLEANING-AND-EDA | Lesson file: `02-fixing-quality-issues.md`

## 1. Topic introduction
The tactics for each issue type with pandas and SQL equivalents.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Treat missing values with the right strategy
- Remove duplicates safely
- Detect outliers (IQR, z-score) and decide
- Standardise text, categories, dates and numbers

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
| Issue | Detect | Fix (pandas) | SQL |
|---|---|---|---|
| Missing | `df.isna().sum()` | `fillna`, `dropna`, flag column | `COALESCE`, `WHERE x IS NOT NULL` |
| Duplicates | `df.duplicated()` | `drop_duplicates(subset=..)` | `ROW_NUMBER() OVER (PARTITION BY key ORDER BY ..) = 1` |
| Text case/spaces | `value_counts()` | `.str.strip().str.title()` | `TRIM`, `INITCAP` |
| Category variants | `unique()` | `replace`/`map` dictionary | `CASE WHEN` / mapping table |
| Wrong type | `dtypes` | `to_numeric/to_datetime(errors='coerce')` | `::numeric`, `TO_DATE` |
| Impossible values | `describe()`, rules | set NaN or flag | `CASE WHEN` |
| Outliers | IQR fence, z-score | keep/flag/winsorise (`clip`) | `PERCENTILE_CONT` fences |
**Missing-value strategy:** missing completely at random -> median/mode fill is usually fine; if missingness is informative -> keep a flag; > 40% missing -> consider dropping the column; never fill with 0 unless 0 is true meaning.
**Never silently delete outliers**; explain the choice.

## 5. Why it is important
These tactics cover > 90% of cleaning work.

## 6. Real-world business example
Gender coded M/F/male/female/Not specified -> Male/Female/Unknown, counted before and after.

## 7. Syntax or formula
df.drop_duplicates(subset=['order_id','product_name'])
df.col.fillna(df.col.median())
df.col.clip(lower, upper)

## 8. Step-by-step demonstration
**The code**

```python
m = pd.read_csv(D + 'messy_hr.csv')
m['monthly_income'] = pd.to_numeric(m.monthly_income.astype(str).str.replace(r'[^0-9.]', '', regex=True))
m['overtime'] = m.overtime.astype(str).str.lower().map({'yes': 'Yes', 'y': 'Yes', 'true': 'Yes', 'no': 'No', 'n': 'No'})
m['age'] = m.age.where(m.age.between(18, 70))
print(m.overtime.value_counts().to_dict(), m.age.isna().sum())
print(round(m.monthly_income.mean()))
```

**Line by line**

| Line | What it does |
|---|---|
| `m = pd.read_csv(D + 'messy_hr.csv')` | Load messy HR data. |
| `m['monthly_income'] = pd.to_numeric(m.monthly_income.astype(str).str.replace(r'[^0-9.]', '', regex=True))` | Strip 'INR ' and commas, convert. |
| `m['overtime'] = m.overtime.astype(str).str.lower().map({'yes': 'Yes', 'y': 'Yes', 'true': 'Yes', 'no': 'No', 'n': 'No'})` | One coding for overtime. |
| `m['age'] = m.age.where(m.age.between(18, 70))` | Impossible ages become NaN. |
| `print(m.overtime.value_counts().to_dict(), m.age.isna().sum())` | Result of the rules. |
| `print(round(m.monthly_income.mean()))` | Income is now numeric and averageable. |

## 9. Practical exercise
Clean messy_customers.csv: standardise names, gender, city, mark invalid emails, set impossible birth dates to NaT, remove duplicate customer_ids. Report row count and what each rule changed.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
{'No': 701, 'Yes': 299} 40
40209
```

**Practical exercise - what your answer should produce:**

```text
930 900
```

## 11. Common mistakes
- Filling missing with zeros blindly.
- Deduplicating on all columns when near-duplicates differ only by case.
- Winsorising without telling anyone.

## 12. Best practices
- Standardise text first, then deduplicate.
- Create flag columns for imputed values.

## 13. Beginner questions
1. How do you remove duplicates in pandas?

## 14. Intermediate questions
1. When use median instead of mean to impute?

## 15. Advanced questions
1. Near duplicates differ in case. How do you find them?

## 16. Interview questions
1. How do you detect outliers?

## 17. Detailed solutions
**Practical exercise**

```python
import subprocess  # reference solution lives in 07-DATA-CLEANING-AND-EDA/solutions/cleaning_solutions.py
m=pd.read_csv(D+'messy_customers.csv'); print(len(m), m.drop_duplicates('customer_id').shape[0])
```
After de-duplication by customer_id you should have 900 rows.

**Beginner questions**

1. drop_duplicates(subset=[...]).

**Intermediate questions**

1. For skewed data or outliers.

**Advanced questions**

1. Normalise (lower/strip) a key then duplicated().

**Interview questions**

1. IQR fences, z-scores, domain rules; then investigate.

## 18. Completion checklist
- [ ] I can treat missing values with the right strategy
- [ ] I can remove duplicates safely
- [ ] I can detect outliers (IQR, z-score) and decide
- [ ] I can standardise text, categories, dates and numbers
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
