# Lesson 6: Hypothesis Testing (Null, Alternative, p-value, Errors, Significance)

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `06-hypothesis-testing.md`

## 1. Topic introduction
Hypothesis tests decide whether a difference you see is likely real or just random noise.

## 2. Learning objectives
By the end of this lesson you will be able to:
- State null and alternative hypotheses
- Explain p-value, significance level alpha, Type I and II errors, power
- Run t-tests and chi-square tests with scipy
- Report results in plain English

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
**Process:** (1) State H0 (no effect/difference) and H1. (2) Choose alpha (usually 0.05). (3) Compute the test statistic and **p-value**. (4) If p < alpha, reject H0; else fail to reject. (5) Interpret with effect size.
- **p-value:** the probability of seeing a result at least this extreme if H0 were true. It is not the probability that H0 is true.
- **Type I error (false positive):** reject a true H0; probability = alpha. **Type II error (false negative):** fail to reject a false H0; probability = beta. **Power** = 1 - beta.
- **Statistical vs practical significance:** with huge samples tiny differences are 'significant'; always report the size of the effect and a CI.
- **Tests:** two-sample t-test (compare two means), paired t-test, chi-square test (association between categories), z-test for proportions, ANOVA (3+ means).
- Multiple tests inflate false positives (use Bonferroni or pre-register).

## 5. Why it is important
It is the basis of A/B testing and of claims like 'overtime workers leave more'.

## 6. Real-world business example
Is the churn rate for month-to-month contracts really higher, or is it noise? A chi-square test gives p < 0.001.

## 7. Syntax or formula
t = (x̄1 - x̄2) / √(s1²/n1 + s2²/n2)
chi-square = Σ (Observed - Expected)² / Expected

## 8. Step-by-step demonstration
**The code**

```python
from scipy import stats
h = pd.read_csv(D + 'hr_attrition.csv')
a = h[h.attrition == 'Yes'].monthly_income
b = h[h.attrition == 'No'].monthly_income
t, p = stats.ttest_ind(a, b, equal_var=False)
print('mean leavers', round(a.mean()), 'stayers', round(b.mean()), 't', round(t, 2), 'p', round(p, 4))
ct = pd.crosstab(h.overtime, h.attrition)
chi2, p2, dof, _ = stats.chi2_contingency(ct)
print(ct.to_string()); print('chi2', round(chi2, 1), 'p', p2)
```

**Line by line**

| Line | What it does |
|---|---|
| `from scipy import stats` | Import. |
| `h = pd.read_csv(D + 'hr_attrition.csv')` | Load HR data. |
| `a = h[h.attrition == 'Yes'].monthly_income` | Income of leavers. |
| `b = h[h.attrition == 'No'].monthly_income` | Income of stayers. |
| `t, p = stats.ttest_ind(a, b, equal_var=False)` | Welch two-sample t-test (does not assume equal variances). |
| `print('mean leavers', round(a.mean()), 'stayers', round(b.mean()), 't', round(t, 2), 'p', round(p, 4))` | Compare means and report the p-value. |
| `ct = pd.crosstab(h.overtime, h.attrition)` | Table of overtime vs attrition. |
| `chi2, p2, dof, _ = stats.chi2_contingency(ct)` | Chi-square test of independence. |
| `print(ct.to_string()); print('chi2', round(chi2, 1), 'p', p2)` | A tiny p-value means overtime and attrition are associated. |

## 9. Practical exercise
Test whether average `distance_from_home_km` differs between leavers and stayers (Welch t-test). State H0, H1 and the conclusion.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
mean leavers 31781 stayers 42547 t -9.42 p 0.0
attrition   No  Yes
overtime           
No         913  162
Yes        290  135
chi2 52.4 p 4.493436164259868e-13
```

**Practical exercise - what your answer should produce:**

```text
22.12 20.2 TtestResult(statistic=np.float64(2.6853525115235786), pvalue=np.float64(0.00750575534159882), df=np.float64(462.5378482406067))
```

## 11. Common mistakes
- Saying 'p=0.03 means 97% chance the effect is real'.
- p-hacking: trying many tests until one is significant.
- Ignoring effect size.
- Using a t-test on heavily skewed small samples without checking.

## 12. Best practices
- Write hypotheses before looking.
- Report effect size and CI.
- Correct for multiple comparisons.

## 13. Beginner questions
1. What is a null hypothesis?

## 14. Intermediate questions
1. What is a Type I error?

## 15. Advanced questions
1. A result is significant at p=0.001 but the difference is Rs. 3. Should we act?

## 16. Interview questions
1. Explain p-value to a non-technical person.

## 17. Detailed solutions
**Practical exercise**

```python
h = pd.read_csv(D+'hr_attrition.csv')
from scipy import stats
a=h[h.attrition=='Yes'].distance_from_home_km; b=h[h.attrition=='No'].distance_from_home_km
print(round(a.mean(),2), round(b.mean(),2), stats.ttest_ind(a,b,equal_var=False))
```
H0: means equal; H1: means differ. Use alpha 0.05 and read the p-value printed.

**Beginner questions**

1. The default claim of no effect/difference.

**Intermediate questions**

1. Rejecting a true null hypothesis (false positive).

**Advanced questions**

1. Probably not - statistically significant but practically trivial; consider effect size and cost.

**Interview questions**

1. If nothing was really going on, how surprising would our data be? A small p-value means very surprising, so something is probably going on.

## 18. Completion checklist
- [ ] I can state null and alternative hypotheses
- [ ] I can explain p-value, significance level alpha, Type I and II errors, power
- [ ] I can run t-tests and chi-square tests with scipy
- [ ] I can report results in plain English
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
