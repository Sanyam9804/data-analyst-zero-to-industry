# Lesson 5: Populations, Samples, Sampling Bias and Confidence Intervals

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `05-sampling-and-confidence-intervals.md`

## 1. Topic introduction
You rarely see all the data. Sampling lets you estimate the whole from a part, and confidence intervals say how sure you are.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define population, sample, parameter and statistic
- Explain random, stratified and biased sampling
- Compute the standard error and a confidence interval for a mean and a proportion
- Interpret a confidence interval correctly

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **Population:** everyone you care about. **Sample:** the subset you measured. **Parameter** describes the population (μ), **statistic** describes the sample (x̄).
- **Sampling methods:** simple random, stratified (sample within groups), systematic, cluster, convenience (risky).
- **Sampling bias:** the sample differs systematically from the population (e.g., surveying only app users).
- **Standard error (SE)** of a mean = `s / √n`. Larger n -> smaller SE.
- **95% CI for a mean:** `x̄ ± t × SE` (t ≈ 1.96 for large n). **For a proportion:** `p̂ ± 1.96 √(p̂(1-p̂)/n)`.
- **Interpretation:** if we repeated the sampling many times, about 95% of such intervals would contain the true value. It is NOT 'a 95% chance the true value is in this interval'.
- Margin of error shrinks with the square root of n: 4x the sample halves the margin.

## 5. Why it is important
Reporting a single number without uncertainty is misleading; CIs are the honest way to report estimates.

## 6. Real-world business example
Churn rate in a sample of 5,000 is 30.8% ± 1.3 points: the true churn rate is probably between 29.5% and 32.1%.

## 7. Syntax or formula
SE = s/√n
CI (mean) = x̄ ± t·SE
CI (proportion) = p̂ ± z·√(p̂(1-p̂)/n)

## 8. Step-by-step demonstration
**The code**

```python
c = pd.read_csv(D + 'churn.csv')
p = (c.churned == 'Yes').mean(); n = len(c)
se = (p * (1 - p) / n) ** 0.5
print('churn', round(p, 4), 'CI', round(p - 1.96*se, 4), round(p + 1.96*se, 4))
x = c.monthly_charges
from scipy import stats
print(stats.t.interval(0.95, len(x)-1, loc=x.mean(), scale=stats.sem(x)))
```

**Line by line**

| Line | What it does |
|---|---|
| `c = pd.read_csv(D + 'churn.csv')` | Load data. |
| `p = (c.churned == 'Yes').mean(); n = len(c)` | Observed churn proportion and sample size. |
| `se = (p * (1 - p) / n) ** 0.5` | Standard error of a proportion. |
| `print('churn', round(p, 4), 'CI', round(p - 1.96*se, 4), round(p + 1.96*se, 4))` | 95% confidence interval. |
| `x = c.monthly_charges` | Now a mean. |
| `from scipy import stats` | Import stats. |
| `print(stats.t.interval(0.95, len(x)-1, loc=x.mean(), scale=stats.sem(x)))` | 95% CI for the mean monthly charge. |

## 9. Practical exercise
Take a random sample of 500 customers (seed 1) and compute the 95% CI for churn. Does it contain the full-data churn rate?

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
churn 0.3084 CI 0.2956 0.3212
(np.float64(840.9032821784118), np.float64(856.4967178215883))
```

**Practical exercise - what your answer should produce:**

```text
0.262 0.342 0.308
```

## 11. Common mistakes
- Saying '95% probability the mean lies in the interval'.
- Using a biased sample.
- Ignoring that n is small.
- Confusing SD with SE.

## 12. Best practices
- Report estimate + interval.
- Describe how the sample was drawn.

## 13. Beginner questions
1. What is a sample?

## 14. Intermediate questions
1. How does n affect the margin of error?

## 15. Advanced questions
1. A survey was sent only to app users. What is the risk?

## 16. Interview questions
1. Explain a confidence interval to a manager.

## 17. Detailed solutions
**Practical exercise**

```python
c = pd.read_csv(D+'churn.csv'); s = c.sample(500, random_state=1)
p=(s.churned=='Yes').mean(); se=(p*(1-p)/500)**.5
print(round(p-1.96*se,3), round(p+1.96*se,3), round((c.churned=='Yes').mean(),3))
```
A wider interval (smaller n) that should contain the true rate about 95% of the time.

**Beginner questions**

1. A subset of the population actually measured.

**Intermediate questions**

1. It shrinks with √n; quadrupling n halves it.

**Advanced questions**

1. Selection/sampling bias: non-app users may differ, so results may not generalise.

**Interview questions**

1. A range of plausible values for the true figure given our sample; wider means less certainty.

## 18. Completion checklist
- [ ] I can define population, sample, parameter and statistic
- [ ] I can explain random, stratified and biased sampling
- [ ] I can compute the standard error and a confidence interval for a mean and a proportion
- [ ] I can interpret a confidence interval correctly
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
