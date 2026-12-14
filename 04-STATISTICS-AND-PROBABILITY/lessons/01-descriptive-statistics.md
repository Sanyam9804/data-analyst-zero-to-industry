# Lesson 1: Descriptive Statistics (Mean, Median, Mode, Spread)

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `01-descriptive-statistics.md`

## 1. Topic introduction
Descriptive statistics summarise a dataset with a few numbers: where the centre is and how spread out the values are.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Calculate and interpret mean, median and mode
- Calculate range, variance and standard deviation
- Choose the right measure for skewed data
- Explain sample vs population formulas

## 3. Prerequisites
None.

## 4. Concept explanation
**Centre**
- **Mean** `x̄ = Σx / n`: the balance point. Pulled by outliers.
- **Median**: middle value when sorted. Robust to outliers. Use for incomes, order values.
- **Mode**: most frequent value (best for categories).

**Spread**
- **Range** = max - min.
- **Variance** `s² = Σ(x - x̄)² / (n - 1)` (sample) or divide by `n` (population): average squared distance from the mean.
- **Standard deviation** `s = √variance`: typical distance from the mean, in the same unit as the data.
- **Coefficient of variation** = s / mean: spread relative to size.

**Interpretation:** if mean > median, the data is right-skewed (a few big values). A small standard deviation means values cluster tightly; a large one means they vary a lot. Always report mean AND median for money data.
**Sample vs population:** use `n-1` (Bessel's correction) when your data is a sample of a bigger group.

## 5. Why it is important
Every report begins with centre and spread; the wrong measure (mean of a skewed variable) misleads decisions.

## 6. Real-world business example
Average order value is Rs. 3,100 but the median is Rs. 1,800: a few huge orders lift the mean. Plan shipping offers around the median.

## 7. Syntax or formula
mean = Σx / n
variance (sample) = Σ(x - mean)² / (n - 1)
std = √variance
CV = std / mean

## 8. Step-by-step demonstration
**The code**

```python
h = pd.read_csv(D + 'hr_attrition.csv')
x = h['monthly_income']
print('mean  ', round(x.mean()))
print('median', round(x.median()))
print('std   ', round(x.std()))
print('range ', x.max() - x.min())
print('CV    ', round(x.std() / x.mean(), 2))
```

**Line by line**

| Line | What it does |
|---|---|
| `h = pd.read_csv(D + 'hr_attrition.csv')` | Load HR data (1,500 employees). |
| `x = h['monthly_income']` | Pick the variable. |
| `print('mean  ', round(x.mean()))` | Arithmetic mean. |
| `print('median', round(x.median()))` | Middle value; compare with the mean. |
| `print('std   ', round(x.std()))` | Sample standard deviation (pandas uses n-1). |
| `print('range ', x.max() - x.min())` | Spread between extremes. |
| `print('CV    ', round(x.std() / x.mean(), 2))` | Relative variability. |

## 9. Practical exercise
Compute mean, median and standard deviation of `years_at_company`. Is the distribution skewed? Say which direction and why.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
mean   40415
median 35550
std    20789
range  100900.0
CV     0.51
```

**Practical exercise - what your answer should produce:**

```text
4.7 3.7 4.11
skew 1.4
```

## 11. Common mistakes
- Using the mean for skewed data without the median.
- Dividing by n instead of n-1 for a sample.
- Interpreting standard deviation without units.
- Calling mode meaningful for continuous data.

## 12. Best practices
- Report centre + spread together.
- Plot a histogram before trusting a mean.
- State sample vs population.

## 13. Beginner questions
1. What is the median of 3, 5, 7, 100?
2. Which is resistant to outliers: mean or median?

## 14. Intermediate questions
1. Why divide by n-1 for sample variance?

## 15. Advanced questions
1. Two stores have the same mean sales but different standard deviations. What does it mean?

## 16. Interview questions
1. Mean vs median - when use which?
2. What does a standard deviation of 0 mean?

## 17. Detailed solutions
**Practical exercise**

```python
x = pd.read_csv(D+'hr_attrition.csv')['years_at_company']
print(round(x.mean(),2), round(x.median(),2), round(x.std(),2))
print('skew', round(x.skew(),2))
```
Mean above median and positive skew indicate right skew: many newer employees, a few very long-serving.

**Beginner questions**

1. 6 (average of 5 and 7).
2. Median.

**Intermediate questions**

1. It corrects the underestimate of spread when the sample mean is used instead of the true mean (unbiased estimator).

**Advanced questions**

1. The store with higher SD is less predictable; it needs more safety stock and a different forecast.

**Interview questions**

1. Mean for symmetric data; median for skewed data or outliers.
2. All values are identical.

## 18. Completion checklist
- [ ] I can calculate and interpret mean, median and mode
- [ ] I can calculate range, variance and standard deviation
- [ ] I can choose the right measure for skewed data
- [ ] I can explain sample vs population formulas
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
