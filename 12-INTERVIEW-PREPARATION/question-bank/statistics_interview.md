# Statistics Interview Questions (13)

For each question: difficulty, ideal answer, simple explanation, practical example, follow-ups, common mistakes. Practise answering OUT LOUD first. Code results were produced by running the code on the practice data.

## Statistics Q1. Mean vs median vs mode - when do you use each?
**Difficulty:** Easy

**Ideal answer:** Mean for symmetric data; median for skewed data or outliers (income, order value); mode for categories or most common value.

**Simple explanation:** Average, middle, most frequent.

**Practical example:** Order values are right-skewed so report the median.

```python
s=pd.read_csv(D+'sales_flat.csv'); print(round(s.revenue.mean()), round(s.revenue.median()))
```
Result (executed):
```text
2458 939
```

**Follow-up questions:**
- What if mean > median?
- Which is affected by outliers?

**Common mistakes:** Reporting mean for skewed data.

## Statistics Q2. What is standard deviation?
**Difficulty:** Easy

**Ideal answer:** The typical distance of values from the mean (square root of variance); in the same units as the data. Larger = more spread.

**Simple explanation:** How much values wobble around the average.

**Practical example:** Two stores with equal mean sales but different SD have different predictability.

```python
import numpy as np; x=[4,8,6,5,3]; print(round(np.std(x,ddof=1),3))
```
Result (executed):
```text
1.924
```

**Follow-up questions:**
- Sample vs population formula?
- What is variance?

**Common mistakes:** Dividing by n for a sample.

## Statistics Q3. Explain the p-value to a non-technical person.
**Difficulty:** Medium

**Ideal answer:** It tells how surprising our data would be if nothing were really going on (null hypothesis true). A small value means such a result is unlikely by chance. It is not the probability the hypothesis is true.

**Simple explanation:** How easily could chance alone produce this?

**Practical example:** p = 0.001 for churn difference between contract types.

**Follow-up questions:**
- What is alpha?
- Statistical vs practical significance?

**Common mistakes:** Saying p is the probability the null is true.

## Statistics Q4. What are Type I and Type II errors?
**Difficulty:** Medium

**Ideal answer:** Type I: rejecting a true null (false positive), probability alpha. Type II: failing to reject a false null (false negative), probability beta; power = 1 - beta.

**Simple explanation:** False alarm vs missed detection.

**Practical example:** Declaring an A/B winner that is not real vs missing a real improvement.

**Follow-up questions:**
- How to reduce both?
- What affects power?

**Common mistakes:** Mixing up which is which.

## Statistics Q5. Correlation vs causation?
**Difficulty:** Medium

**Ideal answer:** Correlation measures association; causation means one variable produces change in another. Confounders, reverse causality or coincidence can create correlation; use experiments or careful design to infer cause.

**Simple explanation:** Moving together is not the same as causing.

**Practical example:** Ad spend and sales both rise at festivals.

**Follow-up questions:**
- How do you establish causation?
- What is a confounder?

**Common mistakes:** Claiming cause from a scatter plot.

## Statistics Q6. How does an A/B test work?
**Difficulty:** Medium

**Ideal answer:** Randomly split users into control and variant; define a primary metric, sample size and duration upfront; run; test the difference (z-test for proportions, t-test for means); report lift, CI and guardrails; decide.

**Simple explanation:** A controlled experiment between two versions.

**Practical example:** Checkout redesign conversion 5.0% vs 6.0%.

```python
import math; from scipy import stats; nA=nB=5000; xA,xB=250,300; pp=(xA+xB)/(nA+nB); z=(xB/nB-xA/nA)/math.sqrt(pp*(1-pp)*(2/nA)); print(round(z,2), round(2*(1-stats.norm.cdf(abs(z))),4))
```
Result (executed):
```text
2.19 0.0283
```

**Follow-up questions:**
- What is peeking?
- How do you size the test?

**Common mistakes:** Stopping early when p < 0.05.

## Statistics Q7. What is a confidence interval?
**Difficulty:** Medium

**Ideal answer:** A range of plausible values for a population parameter based on a sample; a 95% procedure captures the true value in about 95% of repeated samples. Width shrinks with larger n.

**Simple explanation:** An estimate with its uncertainty.

**Practical example:** Churn 30.8% (29.5%-32.1%).

```python
p=.308; n=5000; se=(p*(1-p)/n)**.5; print(round(p-1.96*se,4), round(p+1.96*se,4))
```
Result (executed):
```text
0.2952 0.3208
```

**Follow-up questions:**
- How does sample size affect it?
- CI vs prediction interval?

**Common mistakes:** Saying '95% probability the true value is inside this interval'.

## Statistics Q8. What is the central limit theorem?
**Difficulty:** Medium

**Ideal answer:** The distribution of sample means approaches a normal distribution as sample size grows, regardless of the population shape (given finite variance), which justifies many tests and intervals.

**Simple explanation:** Averages of large samples are bell-shaped.

**Practical example:** Mean order value of 100-order samples is roughly normal even if orders are skewed.

**Follow-up questions:**
- What sample size is enough?
- When does it fail?

**Common mistakes:** Applying it to a single skewed observation.

## Statistics Q9. How do you decide between a t-test and chi-square test?
**Difficulty:** Hard

**Ideal answer:** t-test compares means of a numeric variable between groups; chi-square tests association between two categorical variables (counts). Use non-parametric tests when assumptions fail.

**Simple explanation:** Numbers across groups vs counts across categories.

**Practical example:** Income of leavers vs stayers (t-test); overtime vs attrition (chi-square).

```python
from scipy import stats; h=pd.read_csv(D+'hr_attrition.csv'); ct=pd.crosstab(h.overtime,h.attrition); print(stats.chi2_contingency(ct)[1] < 0.05)
```
Result (executed):
```text
True
```

**Follow-up questions:**
- What assumptions does the t-test make?
- ANOVA?

**Common mistakes:** Using t-test on categorical data.

## Statistics Q10. How do you detect outliers statistically?
**Difficulty:** Medium

**Ideal answer:** IQR rule (below Q1-1.5 IQR or above Q3+1.5 IQR), z-score beyond 3, visual box plots; always investigate before removing.

**Simple explanation:** Find values far from the pack.

**Practical example:** Revenue lines above the Tukey fence.

**Follow-up questions:**
- Which is better for skewed data?
- Robust statistics?

**Common mistakes:** Z-scores on skewed data.

## Statistics Q11. What is regression and how do you interpret R-squared?
**Difficulty:** Medium

**Ideal answer:** Regression models a response as a function of predictors; slope = change in y per unit x; R-squared = share of variance explained (0-1); also check residuals and significance.

**Simple explanation:** A fitted line and how well it explains the data.

**Practical example:** Income vs tenure slope about Rs. 2,000 per year.

```python
from scipy import stats; h=pd.read_csv(D+'hr_attrition.csv'); r=stats.linregress(h.years_at_company,h.monthly_income); print(round(r.slope), round(r.rvalue**2,2))
```
Result (executed):
```text
2659 0.28
```

**Follow-up questions:**
- Multiple regression?
- Why can R-squared mislead?

**Common mistakes:** Interpreting coefficients causally.

## Statistics Q12. What is the difference between a population and a sample?
**Difficulty:** Easy

**Ideal answer:** Population is the entire group of interest; a sample is the subset actually observed. We estimate population parameters from sample statistics.

**Simple explanation:** Everyone vs the people you measured.

**Practical example:** All customers vs a survey of 500.

**Follow-up questions:**
- What is sampling bias?
- Random sampling types?

**Common mistakes:** Assuming the sample equals the population.

## Statistics Q13. What is probability of conditional events? Example.
**Difficulty:** Medium

**Ideal answer:** P(A|B) = P(A and B)/P(B): the chance of A given B has occurred. Example: P(churn | month-to-month) = 0.48 vs overall 0.31.

**Simple explanation:** Probability within a subgroup.

**Practical example:** Used in segment analysis and Bayes' rule.

```python
c=pd.read_csv(D+'churn.csv'); print(round((c[c.contract=='Month-to-month'].churned=='Yes').mean(),3))
```
Result (executed):
```text
0.478
```

**Follow-up questions:**
- P(A|B) vs P(B|A)?
- Bayes' theorem?

**Common mistakes:** Confusing the direction of conditioning.
