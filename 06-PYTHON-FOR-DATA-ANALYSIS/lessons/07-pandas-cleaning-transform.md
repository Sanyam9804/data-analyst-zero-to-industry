# Lesson 7: Pandas Data Cleaning and Transformation

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `07-pandas-cleaning-transform.md`

## 1. Topic introduction
Fix real-world messiness: missing values, duplicates, types, text and outliers.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Handle missing values (drop, fill, flag)
- Remove duplicates
- Convert types and parse dates
- Clean text with .str
- Use apply, map and replace; cap outliers

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
- **Missing:** `df.isna().sum()`, `df.dropna(subset=[...])`, `df.fillna({'col': 0})`, fill with median `df.col.fillna(df.col.median())`; add a flag column before filling.
- **Duplicates:** `df.duplicated().sum()`, `df.drop_duplicates(subset=[...], keep='first')`.
- **Types:** `pd.to_numeric(s, errors='coerce')`, `pd.to_datetime(s, errors='coerce', dayfirst=True)`, `s.astype('category')`.
- **Text:** `s.str.strip().str.title()`, `.str.replace(r'[^\d.]', '', regex=True)`, `.str.lower()`, `.str.contains()`.
- **Map/replace:** `s.map({'M':'Male','F':'Female'})`, `s.replace({'Bangalore':'Bengaluru'})`.
- **Apply:** `df.apply(func, axis=1)`; prefer vectorised code, use apply only when needed.
- **Outliers:** IQR fences, `clip(lower, upper)`, flag don't delete.
- **Always log counts** before/after each rule.

## 5. Why it is important
Analysts spend most of their time here; the cleaning log is part of a trustworthy report.

## 6. Real-world business example
messy_sales.csv has text prices, mixed dates, duplicates - this lesson fixes them.

## 7. Syntax or formula
pd.to_numeric(s.str.replace(r'[^\d.]', '', regex=True))
df.drop_duplicates()

## 8. Step-by-step demonstration
**The code**

```python
m = pd.read_csv(D + 'messy_sales.csv')
print(len(m), m.duplicated().sum())
m = m.drop_duplicates()
m['region'] = m.region.str.strip().str.title()
m['unit_price'] = pd.to_numeric(m.unit_price.astype(str).str.replace(r'[^0-9.]', '', regex=True))
m['discount_pct'] = pd.to_numeric(m.discount_pct, errors='coerce')
print(len(m), m.region.unique())
print(m[['unit_price', 'discount_pct']].describe().round(1))
```

**Line by line**

| Line | What it does |
|---|---|
| `m = pd.read_csv(D + 'messy_sales.csv')` | Load the messy file. |
| `print(len(m), m.duplicated().sum())` | Rows and exact duplicates. |
| `m = m.drop_duplicates()` | Remove duplicates. |
| `m['region'] = m.region.str.strip().str.title()` | Standardise text. |
| `m['unit_price'] = pd.to_numeric(m.unit_price.astype(str).str.replace(r'[^0-9.]', '', regex=True))` | Strip 'Rs. ' and commas then convert. |
| `m['discount_pct'] = pd.to_numeric(m.discount_pct, errors='coerce')` | 'N/A' becomes NaN. |
| `print(len(m), m.region.unique())` | Row count and clean regions. |
| `print(m[['unit_price', 'discount_pct']].describe().round(1))` | Types are now numeric. |

## 9. Practical exercise
In messy_sales.csv count rows where quantity is missing, negative or zero, and rows where quantity > 50.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
1555 55
1500 <StringArray>
['South', 'East', 'North', 'Central', 'West']
Length: 5, dtype: str
       unit_price  discount_pct
count      1500.0        1470.0
mean       2425.0           6.9
std        4848.3           6.8
min           0.1           0.0
25%         369.0           0.0
50%         879.0           5.0
75%        2119.0          10.0
max       43059.0          20.0
```

**Practical exercise - what your answer should produce:**

```text
49 3
```

## 11. Common mistakes
- Dropping rows without recording how many.
- Filling NaN with 0 when 0 is meaningful.
- Parsing dates without dayfirst when needed.
- Chained assignment.

## 12. Best practices
- Keep raw untouched.
- Write a cleaning function.
- Assert expectations after cleaning (no duplicates, no nulls).

## 13. Beginner questions
1. How do you drop duplicates?

## 14. Intermediate questions
1. errors='coerce' does what?

## 15. Advanced questions
1. When fill with median vs mean?

## 16. Interview questions
1. How do you document cleaning?

## 17. Detailed solutions
**Practical exercise**

```python
m = pd.read_csv(D+'messy_sales.csv')
bad = m.quantity.isna() | (m.quantity <= 0)
print(bad.sum(), (m.quantity > 50).sum())
```
isna() | <= 0 captures missing and invalid values.

**Beginner questions**

1. df.drop_duplicates().

**Intermediate questions**

1. Turns unparseable values into NaN instead of raising.

**Advanced questions**

1. Median for skewed data/outliers.

**Interview questions**

1. A log of rules and counts changed per rule.

## 18. Completion checklist
- [ ] I can handle missing values (drop, fill, flag)
- [ ] I can remove duplicates
- [ ] I can convert types and parse dates
- [ ] I can clean text with .str
- [ ] I can use apply, map and replace; cap outliers
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
