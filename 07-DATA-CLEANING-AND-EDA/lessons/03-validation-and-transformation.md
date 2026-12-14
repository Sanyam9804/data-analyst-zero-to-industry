# Lesson 3: Data Transformation and Validation

> Module: 07-DATA-CLEANING-AND-EDA | Lesson file: `03-validation-and-transformation.md`

## 1. Topic introduction
After cleaning, reshape data for analysis and prove it is right.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create derived columns, bins and flags
- Reshape with melt/pivot
- Validate with assertions and reconciliation
- Produce a clean output plus a data dictionary

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
- **Derived columns:** revenue = qty x price x (1 - discount); date parts; `pd.cut` bins; customer-level aggregates.
- **Reshape:** `melt` (wide -> long) like Unpivot; `pivot_table` (long -> wide).
- **Validation:** `assert df.order_id.is_unique`, no nulls in key columns, values within allowed sets, totals reconcile with source (`abs(clean.revenue.sum() - expected) < 0.01`), row counts explained by the log, spot-check 5 random rows by hand.
- **Deliverables:** cleaned file, cleaning log (rule -> rows affected), data dictionary, and a note of assumptions.

## 5. Why it is important
A pipeline without validation is a guess.

## 6. Real-world business example
Reconciling cleaned revenue to the finance system total before building the dashboard.

## 7. Syntax or formula
assert df.key.is_unique
assert df.qty.between(1, 50).all()

## 8. Step-by-step demonstration
**The code**

```python
c = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
assert c.order_date.notna().all()
assert (c.quantity > 0).all()
calc = (c.quantity * c.unit_price * (1 - c.discount_pct / 100)).round(2)
print('max difference vs revenue column:', round((calc - c.revenue).abs().max(), 4))
wide = c.pivot_table(index='category', columns=c.order_date.dt.year, values='revenue', aggfunc='sum').round(0)
print(wide.melt(ignore_index=False).head(3))
```

**Line by line**

| Line | What it does |
|---|---|
| `c = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Clean source data. |
| `assert c.order_date.notna().all()` | No missing dates. |
| `assert (c.quantity > 0).all()` | Quantities positive. |
| `calc = (c.quantity * c.unit_price * (1 - c.discount_pct / 100)).round(2)` | Recompute revenue. |
| `print('max difference vs revenue column:', round((calc - c.revenue).abs().max(), 4))` | Reconciliation check. |
| `wide = c.pivot_table(index='category', columns=c.order_date.dt.year, values='revenue', aggfunc='sum').round(0)` | Wide table. |
| `print(wide.melt(ignore_index=False).head(3))` | melt turns it long again. |

## 9. Practical exercise
Write 5 validation assertions for sales_flat (keys, ranges, allowed status values, revenue formula, date range) and run them.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
max difference vs revenue column: 0.0
                    order_date      value
category                                 
Beauty                    2023   673001.0
Books & Stationery        2023   317088.0
Electronics               2023  7733745.0
```

**Practical exercise - what your answer should produce:**

```text
all validations passed
```

## 11. Common mistakes
- Validating only the row count.
- Trusting totals without comparing to a source.
- No documentation.

## 12. Best practices
- Automate checks.
- Fail fast.

## 13. Beginner questions
1. What does assert do?

## 14. Intermediate questions
1. What is reconciliation?

## 15. Advanced questions
1. What would you put in a data dictionary?

## 16. Interview questions
1. How do you ensure data quality?

## 17. Detailed solutions
**Practical exercise**

```python
c=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
assert c.status.isin(['Delivered','Shipped','Returned']).all()
assert c.discount_pct.between(0,20).all()
assert c.order_date.between('2023-01-01','2025-12-31').all()
assert ((c.quantity*c.unit_price*(1-c.discount_pct/100)).round(2)-c.revenue).abs().max()<0.01
assert c.revenue.gt(0).all()
print('all validations passed')
```
Assertions fail loudly if the data breaks the rules.

**Beginner questions**

1. Raises an error if a condition is false.

**Intermediate questions**

1. Comparing your totals with an independent source.

**Advanced questions**

1. Column, type, meaning, allowed values, source, cleaning rules applied.

**Interview questions**

1. Profile, rule-based cleaning, validation checks, reconciliation, documentation.

## 18. Completion checklist
- [ ] I can create derived columns, bins and flags
- [ ] I can reshape with melt/pivot
- [ ] I can validate with assertions and reconciliation
- [ ] I can produce a clean output plus a data dictionary
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
