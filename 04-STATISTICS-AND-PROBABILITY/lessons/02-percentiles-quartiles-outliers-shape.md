# Lesson 2: Percentiles, Quartiles, IQR, Outliers, Skewness and Kurtosis

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `02-percentiles-quartiles-outliers-shape.md`

## 1. Topic introduction
These tools describe the shape of data and help you find unusual values.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Compute percentiles, quartiles and IQR
- Detect outliers with the 1.5xIQR rule and z-scores
- Interpret skewness and kurtosis
- Read a box plot

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **Percentile p**: value below which p% of the data falls. **Quartiles**: Q1 (25th), Q2 = median, Q3 (75th). **IQR = Q3 - Q1**.
- **Tukey fences:** lower = Q1 - 1.5 IQR; upper = Q3 + 1.5 IQR. Values outside are *potential outliers* (investigate, do not auto-delete).
- **Z-score** `z = (x - mean) / std`: how many standard deviations from the mean. |z| > 3 is unusual for roughly normal data.
- **Skewness:** 0 symmetric; > 0 right tail; < 0 left tail. **Kurtosis** (excess): 0 like a normal curve; > 0 heavy tails (more extreme values); < 0 light tails.
- **Box plot:** box = Q1..Q3, line = median, whiskers = fences, dots = outliers.
- Outliers can be errors (typo), genuine rare events (a bulk order) or a different population; the response differs.

## 5. Why it is important
Outlier handling changes averages and models; an analyst must justify every exclusion.

## 6. Real-world business example
A Rs. 9,00,000 order among Rs. 2,000 orders: genuine B2B bulk sale or a data entry error? Check, then decide.

## 7. Syntax or formula
IQR = Q3 - Q1
Fences: Q1 - 1.5*IQR, Q3 + 1.5*IQR
z = (x - mean)/std

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv')['revenue']
q1, q3 = s.quantile([0.25, 0.75])
iqr = q3 - q1
hi = q3 + 1.5 * iqr
print(round(q1), round(q3), round(iqr), round(hi))
print('outliers above fence:', (s > hi).sum(), 'of', len(s))
print('skew', round(s.skew(), 2), 'kurtosis', round(s.kurt(), 2))
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv')['revenue']` | Revenue per sales line. |
| `q1, q3 = s.quantile([0.25, 0.75])` | First and third quartile. |
| `iqr = q3 - q1` | Interquartile range. |
| `hi = q3 + 1.5 * iqr` | Upper outlier fence. |
| `print(round(q1), round(q3), round(iqr), round(hi))` | Show the quartiles and fence. |
| `print('outliers above fence:', (s > hi).sum(), 'of', len(s))` | How many lines exceed the fence. |
| `print('skew', round(s.skew(), 2), 'kurtosis', round(s.kurt(), 2))` | Strong positive skew and heavy tails. |

## 9. Practical exercise
For `monthly_income` in `hr_attrition.csv` compute Q1, Q3, IQR, the upper fence and how many employees are above it.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
429 2459 2030 5504
outliers above fence: 2036 of 20990
skew 4.7 kurtosis 28.44
```

**Practical exercise - what your answer should produce:**

```text
23575.0 55525.0 31950.0 103450.0 5
```

## 11. Common mistakes
- Deleting every outlier automatically.
- Using z-scores on highly skewed data.
- Confusing percentile with percent.

## 12. Best practices
- Visualise first.
- Document each exclusion.
- Run results with and without outliers.

## 13. Beginner questions
1. What is the IQR?
2. What does a z-score of 2 mean?

## 14. Intermediate questions
1. Which fence rule flags outliers?

## 15. Advanced questions
1. Revenue skewness is +4. What do you do before modelling?

## 16. Interview questions
1. How do you handle outliers?

## 17. Detailed solutions
**Practical exercise**

```python
h = pd.read_csv(D+'hr_attrition.csv')
x=h.monthly_income
q1,q3=x.quantile([.25,.75]); iqr=q3-q1; hi=q3+1.5*iqr
print(q1,q3,iqr,hi,(x>hi).sum())
```
Employees above the fence are high earners (maybe managers), not necessarily errors.

**Beginner questions**

1. Q3 minus Q1, the spread of the middle 50%.
2. The value is 2 standard deviations above the mean.

**Intermediate questions**

1. Below Q1-1.5 IQR or above Q3+1.5 IQR.

**Advanced questions**

1. Consider a log transform or use median/percentile summaries; check outliers for validity.

**Interview questions**

1. Investigate cause; fix errors, keep genuine values but use robust statistics, or analyse separately; always document.

## 18. Completion checklist
- [ ] I can compute percentiles, quartiles and IQR
- [ ] I can detect outliers with the 1.5xIQR rule and z-scores
- [ ] I can interpret skewness and kurtosis
- [ ] I can read a box plot
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
