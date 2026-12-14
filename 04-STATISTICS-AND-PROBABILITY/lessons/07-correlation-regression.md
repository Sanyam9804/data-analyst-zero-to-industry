# Lesson 7: Correlation, Covariance and Regression Fundamentals

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `07-correlation-regression.md`

## 1. Topic introduction
How do two variables move together, and can we predict one from the other?

## 2. Learning objectives
By the end of this lesson you will be able to:
- Compute covariance and Pearson correlation
- Interpret correlation strength and the causation warning
- Fit and interpret a simple linear regression (slope, intercept, R²)
- Check residuals and extrapolation risk

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **Covariance** `cov(x,y) = Σ(x-x̄)(y-ȳ)/(n-1)`: direction of co-movement, but scale-dependent.
- **Pearson correlation** `r = cov(x,y)/(s_x s_y)`, between -1 and +1. |r| < 0.3 weak, 0.3-0.7 moderate, > 0.7 strong (rule of thumb). Measures *linear* association only.
- **Correlation is not causation:** confounders, reverse causation and coincidence can create correlation (ice-cream sales and drowning).
- **Simple linear regression:** `y = a + b x`; slope `b = cov/var(x)`, intercept `a = ȳ - b x̄`. Interpretation: each +1 in x is associated with +b in y.
- **R²** = share of the variance in y explained by x (0 to 1). **Residuals** = actual - predicted; they should look random.
- Do not extrapolate far outside the data range. Multiple regression adds more predictors.

## 5. Why it is important
Used to quantify relationships (price vs units, tenure vs income) and to build simple forecasts.

## 6. Real-world business example
HR: each extra year of tenure is associated with about Rs. 2,000 higher monthly income (slope), with R² showing how much tenure explains.

## 7. Syntax or formula
r = cov(x,y)/(sx·sy)
ŷ = a + b·x,  b = cov(x,y)/var(x),  a = ȳ - b·x̄

## 8. Step-by-step demonstration
**The code**

```python
from scipy import stats
h = pd.read_csv(D + 'hr_attrition.csv')
r = h.monthly_income.corr(h.years_at_company)
res = stats.linregress(h.years_at_company, h.monthly_income)
print('r', round(r, 3), 'slope', round(res.slope), 'intercept', round(res.intercept), 'R2', round(res.rvalue**2, 3))
print('predicted income at 10 years:', round(res.intercept + res.slope * 10))
```

**Line by line**

| Line | What it does |
|---|---|
| `from scipy import stats` | Import. |
| `h = pd.read_csv(D + 'hr_attrition.csv')` | Load. |
| `r = h.monthly_income.corr(h.years_at_company)` | Pearson correlation. |
| `res = stats.linregress(h.years_at_company, h.monthly_income)` | Fit income = a + b x tenure. |
| `print('r', round(r, 3), 'slope', round(res.slope), 'intercept', round(res.intercept), 'R2', round(res.rvalue**2, 3))` | Slope = rupees per extra year. |
| `print('predicted income at 10 years:', round(res.intercept + res.slope * 10))` | Use the line for a prediction (within the data range). |

## 9. Practical exercise
Regress `unit_price` (x) on revenue per line from `sales_flat.csv`; report slope, R² and say whether price explains revenue well.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
r 0.525 slope 2659 intercept 27915 R2 0.276
predicted income at 10 years: 54503
```

**Practical exercise - what your answer should produce:**

```text
0.932 0.963
```

## 11. Common mistakes
- Concluding causation.
- Using Pearson on non-linear relationships.
- Extrapolating beyond the data.
- Ignoring outliers that drive r.

## 12. Best practices
- Always plot a scatter first.
- Report r with n and a CI.
- Check residuals.

## 13. Beginner questions
1. What is the range of r?

## 14. Intermediate questions
1. What does R² = 0.64 mean?

## 15. Advanced questions
1. Correlation is 0.9 between ad spend and sales. Can we say ads cause sales?

## 16. Interview questions
1. Covariance vs correlation?

## 17. Detailed solutions
**Practical exercise**

```python
from scipy import stats
s=pd.read_csv(D+'sales_flat.csv'); r=stats.linregress(s.unit_price, s.revenue)
print(round(r.slope,3), round(r.rvalue**2,3))
```
Slope near 1 (revenue about equals price times quantity) and R² shows how much of the variation price explains.

**Beginner questions**

1. -1 to +1.

**Intermediate questions**

1. The model explains 64% of the variation in y.

**Advanced questions**

1. No: both may rise with season/budgets; run an experiment or control for confounders.

**Interview questions**

1. Correlation is covariance standardised to -1..+1, so it is unit-free and comparable.

## 18. Completion checklist
- [ ] I can compute covariance and Pearson correlation
- [ ] I can interpret correlation strength and the causation warning
- [ ] I can fit and interpret a simple linear regression (slope, intercept, R²)
- [ ] I can check residuals and extrapolation risk
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
