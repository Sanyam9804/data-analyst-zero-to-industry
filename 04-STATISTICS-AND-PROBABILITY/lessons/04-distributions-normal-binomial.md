# Lesson 4: Probability Distributions (Normal and Binomial)

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `04-distributions-normal-binomial.md`

## 1. Topic introduction
Distributions describe how values or counts are spread. The normal and binomial cover many business problems.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Describe a probability distribution
- Use the normal distribution, z-scores and the 68-95-99.7 rule
- Use the binomial distribution for success counts
- Compute probabilities with scipy

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **Normal:** bell-shaped, defined by mean μ and standard deviation σ. 68% within ±1σ, 95% within ±2σ, 99.7% within ±3σ. `z = (x-μ)/σ`; look up the probability with the standard normal table or `scipy.stats.norm.cdf`.
- **Central Limit Theorem:** the distribution of sample means is approximately normal for large samples, even if the data are not normal. This is why many tests work.
- **Binomial:** number of successes in n independent trials with success probability p: `P(X=k) = C(n,k) p^k (1-p)^(n-k)`; mean = np, variance = np(1-p). Example: number of conversions among 100 visitors.
- **Poisson** (bonus): counts of events per interval (tickets per day).

## 5. Why it is important
Confidence intervals, tests and forecasting error bands rely on these distributions.

## 6. Real-world business example
If a call centre gets conversions with p=0.07 per visitor, the chance of at least 10 conversions in 100 visitors is binomial.

## 7. Syntax or formula
Normal: z = (x - μ)/σ
Binomial: P(X=k) = C(n,k) p^k (1-p)^(n-k)

## 8. Step-by-step demonstration
**The code**

```python
from scipy import stats
print('P(X<=60000) income normal(mean 40000,sd 12000):', round(stats.norm.cdf(60000, 40000, 12000), 4))
print('z for 60000:', round((60000-40000)/12000, 2))
print('P(exactly 7 of 100 convert at p=0.07):', round(stats.binom.pmf(7, 100, 0.07), 4))
print('P(at least 10):', round(1 - stats.binom.cdf(9, 100, 0.07), 4))
```

**Line by line**

| Line | What it does |
|---|---|
| `from scipy import stats` | Import the statistics module. |
| `print('P(X<=60000) income normal(mean 40000,sd 12000):', round(stats.norm.cdf(60000, 40000, 12000), 4))` | Probability a normally distributed income is at most 60,000. |
| `print('z for 60000:', round((60000-40000)/12000, 2))` | Same value as a z-score. |
| `print('P(exactly 7 of 100 convert at p=0.07):', round(stats.binom.pmf(7, 100, 0.07), 4))` | Binomial point probability. |
| `print('P(at least 10):', round(1 - stats.binom.cdf(9, 100, 0.07), 4))` | Cumulative: 1 minus P(X<=9). |

## 9. Practical exercise
Daily orders are roughly normal with mean 33 and SD 6. What fraction of days have more than 45 orders?

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
P(X<=60000) income normal(mean 40000,sd 12000): 0.9522
z for 60000: 1.67
P(exactly 7 of 100 convert at p=0.07): 0.1545
P(at least 10): 0.162
```

**Practical exercise - what your answer should produce:**

```text
0.0228
```

## 11. Common mistakes
- Assuming everything is normal.
- Using binomial when trials are not independent.
- Forgetting to convert to z-scores.

## 12. Best practices
- Check normality with a histogram/QQ plot.
- State assumptions.

## 13. Beginner questions
1. What percentage lies within 2 standard deviations?

## 14. Intermediate questions
1. Mean and variance of Binomial(n=50, p=0.2)?

## 15. Advanced questions
1. Why do sample means look normal?

## 16. Interview questions
1. Where do you see the normal distribution in analytics?

## 17. Detailed solutions
**Practical exercise**

```python
from scipy import stats
print(round(1 - stats.norm.cdf(45, 33, 6), 4))
```
z = 2; about 2.3% of days.

**Beginner questions**

1. About 95%.

**Intermediate questions**

1. Mean 10, variance 8.

**Advanced questions**

1. Central Limit Theorem.

**Interview questions**

1. Errors, test statistics, many natural measurements; also sampling distributions of means.

## 18. Completion checklist
- [ ] I can describe a probability distribution
- [ ] I can use the normal distribution, z-scores and the 68-95-99.7 rule
- [ ] I can use the binomial distribution for success counts
- [ ] I can compute probabilities with scipy
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
