# Lesson 8: A/B Testing for Analysts

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `08-ab-testing.md`

## 1. Topic introduction
A/B tests are controlled experiments that measure whether a change causes a better outcome.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Design an A/B test: hypothesis, metric, randomisation, sample size, duration
- Run a two-proportion z-test
- Interpret lift, p-value and confidence interval
- Recognise common pitfalls (peeking, novelty, SRM)

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
**Design:** (1) Hypothesis ("A shorter checkout raises conversion"). (2) One primary metric (conversion rate) + guardrails (AOV, returns). (3) Randomly assign users to control (A) and variant (B). (4) Decide alpha (0.05), power (80%) and the minimum detectable effect, then compute the **sample size** in advance. (5) Run for full weekly cycles. (6) Analyse once.
**Analysis:** two-proportion z-test: `z = (p_B - p_A) / √(p(1-p)(1/n_A + 1/n_B))` with pooled p. **Lift** = (p_B - p_A)/p_A. Report a CI for the difference.
**Pitfalls:** peeking and stopping early, multiple metrics/segments (false positives), sample ratio mismatch (unequal split), novelty effects, interference between users, ignoring practical significance.

## 5. Why it is important
Experimentation turns opinions into evidence; frequent in product, marketing and e-commerce analyst roles.

## 6. Real-world business example
Email subject-line test: A gets 3.0% purchase rate, B 3.6%. Is the lift real?

## 7. Syntax or formula
z = (pB - pA) / sqrt(p_pool (1 - p_pool) (1/nA + 1/nB))
lift = (pB - pA) / pA

## 8. Step-by-step demonstration
**The code**

```python
import math; from scipy import stats
nA, xA = 5000, 250
nB, xB = 5000, 300
pA, pB = xA/nA, xB/nB; pp = (xA+xB)/(nA+nB)
z = (pB-pA)/math.sqrt(pp*(1-pp)*(1/nA+1/nB))
print('lift', round((pB-pA)/pA, 3), 'z', round(z, 2), 'p', round(2*(1-stats.norm.cdf(abs(z))), 4))
```

**Line by line**

| Line | What it does |
|---|---|
| `import math; from scipy import stats` | Imports (we compute the test by hand so the formula is visible). |
| `nA, xA = 5000, 250` | Control: 5000 users, 250 purchases (5.0%). |
| `nB, xB = 5000, 300` | Variant: 5000 users, 300 purchases (6.0%). |
| `pA, pB = xA/nA, xB/nB; pp = (xA+xB)/(nA+nB)` | Rates and pooled rate. |
| `z = (pB-pA)/math.sqrt(pp*(1-pp)*(1/nA+1/nB))` | Test statistic. |
| `print('lift', round((pB-pA)/pA, 3), 'z', round(z, 2), 'p', round(2*(1-stats.norm.cdf(abs(z))), 4))` | Two-sided p-value. |

## 9. Practical exercise
How many users per group are needed to detect a lift from 5% to 6% conversion with alpha 0.05 and power 80%? (use the normal approximation)

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
lift 0.2 z 2.19 p 0.0283
```

**Practical exercise - what your answer should produce:**

```text
8155
```

## 11. Common mistakes
- Stopping when p<0.05 first appears.
- Testing many variants without correction.
- No sample-size planning.
- Declaring success without looking at guardrails.

## 12. Best practices
- Pre-register hypothesis and metric.
- Randomise by user.
- Run whole weeks.
- Report CI and business impact in rupees.

## 13. Beginner questions
1. What is an A/B test?

## 14. Intermediate questions
1. What is lift?

## 15. Advanced questions
1. Why is peeking a problem?

## 16. Interview questions
1. How do you decide the test duration?

## 17. Detailed solutions
**Practical exercise**

```python
from scipy import stats
p1,p2=0.05,0.06; za=stats.norm.ppf(0.975); zb=stats.norm.ppf(0.8)
n=((za+zb)**2*(p1*(1-p1)+p2*(1-p2)))/(p2-p1)**2
print(round(n))
```
About 8,000+ users per group: small lifts need big samples.

**Beginner questions**

1. A randomised experiment comparing two versions on a metric.

**Intermediate questions**

1. Relative improvement of variant over control.

**Advanced questions**

1. Repeated looks inflate the false-positive rate; use fixed horizon or sequential methods.

**Interview questions**

1. From required sample size and traffic, rounded up to full weekly cycles.

## 18. Completion checklist
- [ ] I can design an A/B test: hypothesis, metric, randomisation, sample size, duration
- [ ] I can run a two-proportion z-test
- [ ] I can interpret lift, p-value and confidence interval
- [ ] I can recognise common pitfalls (peeking, novelty, SRM)
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
