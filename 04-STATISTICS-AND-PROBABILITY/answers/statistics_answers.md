# Statistics Answer Key

Every numeric answer below was produced by running the shown code.


## Beginner

**Q1. Find the mean of 12, 15, 11, 18, 14.**

```python
print(np.mean([12,15,11,18,14]))
```
Result:
```text
14.0
```
Interpretation: Sum = 70, n = 5, mean = 14. The mean is the balance point of the data.

**Q2. Find the median of 7, 3, 9, 5, 100, 4.**

```python
print(np.median([7,3,9,5,100,4]))
```
Result:
```text
6.0
```
Interpretation: Sorted: 3,4,5,7,9,100. n is even so average the middle two (5 and 7) = 6. Note the outlier 100 does not move the median.

**Q3. Find the mode of 2, 3, 3, 5, 3, 7, 7.**

```python
print(stats.mode([2,3,3,5,3,7,7], keepdims=False).mode)
```
Result:
```text
3
```
Interpretation: 3 appears three times, most often.

**Q4. Range of 20, 45, 12, 39, 51.**

```python
print(max([20,45,12,39,51])-min([20,45,12,39,51]))
```
Result:
```text
39
```
Interpretation: 51 - 12 = 39.

**Q5. Sample variance of 4, 8, 6, 5, 3.**

```python
print(np.var([4,8,6,5,3], ddof=1))
```
Result:
```text
3.7
```
Interpretation: Mean = 5.2; squared deviations sum = 14.8; divide by n-1 = 4 -> 3.7.

**Q6. Sample standard deviation of 4, 8, 6, 5, 3.**

```python
print(round(np.std([4,8,6,5,3], ddof=1),4))
```
Result:
```text
1.9235
```
Interpretation: Square root of the variance 3.7 = 1.9235.

**Q7. What is P(rolling a 5 or 6) on a fair die?**

```python
print(round(2/6,4))
```
Result:
```text
0.3333
```
Interpretation: Two favourable outcomes out of six = 1/3.

**Q8. A bag has 3 red and 7 blue balls. P(red)?**

```python
print(3/10)
```
Result:
```text
0.3
```
Interpretation: Favourable / total = 0.3.

**Q9. P(not A) if P(A) = 0.35.**

```python
print(round(1-0.35,2))
```
Result:
```text
0.65
```
Interpretation: Complement rule: 1 - 0.35 = 0.65.

**Q10. Two independent events A (0.3) and B (0.6). P(A and B)?**

```python
print(round(0.3*0.6,2))
```
Result:
```text
0.18
```
Interpretation: Multiply for independent events: 0.18.

**Q11. P(A or B) if P(A)=0.5, P(B)=0.4, P(A and B)=0.2.**

```python
print(round(0.5+0.4-0.2,2))
```
Result:
```text
0.7
```
Interpretation: Addition rule: 0.5 + 0.4 - 0.2 = 0.7.

**Q12. Z-score of a value 75 when mean is 60 and SD is 10.**

```python
print((75-60)/10)
```
Result:
```text
1.5
```
Interpretation: z = 1.5: the value is 1.5 SD above the mean.

**Q13. What percentage of normal data lies within one SD of the mean? (compute)**

```python
print(round(stats.norm.cdf(1)-stats.norm.cdf(-1),4))
```
Result:
```text
0.6827
```
Interpretation: About 68.27%.

**Q14. Compute the mean income in the HR dataset.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(h.monthly_income.mean(),2))
```
Result:
```text
40415.33
```
Interpretation: Average monthly income across 1,500 employees.

**Q15. Compute the median income in the HR dataset and compare with the mean.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(h.monthly_income.median(), round(h.monthly_income.mean(),2))
```
Result:
```text
35550.0 40415.33
```
Interpretation: If mean > median the data is right-skewed; here they are close, so only mildly skewed.

**Q16. What is the overall attrition rate in the HR data?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((h.attrition=='Yes').mean(),4))
```
Result:
```text
0.198
```
Interpretation: Proportion of employees who left.

**Q17. What is the overall churn rate in the churn dataset?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((c.churned=='Yes').mean(),4))
```
Result:
```text
0.3084
```
Interpretation: Proportion of customers churned.

**Q18. How many employees work overtime?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print((h.overtime=='Yes').sum())
```
Result:
```text
425
```
Interpretation: Count of 'Yes' - a frequency (a categorical summary).

**Q19. Coefficient of variation of sales revenue per line.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(s.revenue.std()/s.revenue.mean(),3))
```
Result:
```text
1.839
```
Interpretation: CV > 1 means the standard deviation exceeds the mean: very spread out data.

**Q20. Interpret: mean revenue per line is above the median. What does that say?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(s.revenue.mean()), round(s.revenue.median()))
```
Result:
```text
2458 939
```
Interpretation: Mean > median: right-skewed - a few large lines pull the average up; quote the median for a typical line.


## Intermediate

**Q21. Compute Q1, Q3 and IQR of revenue per line.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
q1,q3=s.revenue.quantile([.25,.75]); print(round(q1,2), round(q3,2), round(q3-q1,2))
```
Result:
```text
429.0 2459.0 2030.0
```
Interpretation: IQR measures the spread of the middle 50%.

**Q22. Upper outlier fence for revenue and the number of lines above it.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
q1,q3=s.revenue.quantile([.25,.75]); hi=q3+1.5*(q3-q1); print(round(hi,2), (s.revenue>hi).sum())
```
Result:
```text
5504.0 2036
```
Interpretation: Lines above Q3+1.5 IQR are potential outliers; with skewed money data there are many, so investigate rather than delete.

**Q23. Skewness and excess kurtosis of income.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(h.monthly_income.skew(),3), round(h.monthly_income.kurt(),3))
```
Result:
```text
0.76 -0.131
```
Interpretation: Positive skew = right tail; kurtosis near 0 = normal-like tails.

**Q24. Percentile rank: what share of employees earn less than 50,000?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((h.monthly_income<50000).mean(),4))
```
Result:
```text
0.6833
```
Interpretation: 50,000 is at roughly this percentile.

**Q25. The 90th percentile of income.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(h.monthly_income.quantile(.9))
```
Result:
```text
70320.00000000003
```
Interpretation: 90% of employees earn at or below this.

**Q26. P(attrition | overtime = Yes).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((h[h.overtime=='Yes'].attrition=='Yes').mean(),4))
```
Result:
```text
0.3176
```
Interpretation: Conditional probability from the data.

**Q27. P(attrition | overtime = No).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((h[h.overtime=='No'].attrition=='Yes').mean(),4))
```
Result:
```text
0.1507
```
Interpretation: Compare with the previous answer: overtime roughly doubles the risk in this data.

**Q28. Risk ratio: attrition rate of overtime / non-overtime.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
a=(h[h.overtime=='Yes'].attrition=='Yes').mean(); b=(h[h.overtime=='No'].attrition=='Yes').mean(); print(round(a/b,2))
```
Result:
```text
2.11
```
Interpretation: A ratio above 1 means higher risk in the overtime group.

**Q29. P(churn | Month-to-month).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((c[c.contract=='Month-to-month'].churned=='Yes').mean(),4))
```
Result:
```text
0.4782
```
Interpretation: Conditional churn probability.

**Q30. P(Month-to-month | churned) (reverse conditional).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round((c[c.churned=='Yes'].contract=='Month-to-month').mean(),4))
```
Result:
```text
0.8593
```
Interpretation: Not the same as P(churn | m2m)! Reverse conditionals differ.

**Q31. Are 'overtime' and 'gender' independent? Compute expected P(both) vs observed.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
po=(h.overtime=='Yes').mean(); pg=(h.gender=='Female').mean(); pb=((h.overtime=='Yes')&(h.gender=='Female')).mean(); print(round(po*pg,4), round(pb,4))
```
Result:
```text
0.1239 0.124
```
Interpretation: If observed is close to the product, the variables are approximately independent.

**Q32. Bayes: 2% of transactions are fraud. A rule flags 90% of fraud and 5% of genuine ones. P(fraud | flagged)?**

```python
pf=.02; print(round(.9*pf/(.9*pf+.05*(1-pf)),4))
```
Result:
```text
0.2687
```
Interpretation: Only about 26%: most flags are false positives because fraud is rare.

**Q33. Binomial: P(exactly 3 conversions in 20 visitors) at p=0.1.**

```python
print(round(stats.binom.pmf(3,20,.1),4))
```
Result:
```text
0.1901
```
Interpretation: Use the binomial pmf.

**Q34. Binomial: P(at least 1 conversion in 20 visitors) at p=0.1.**

```python
print(round(1-stats.binom.pmf(0,20,.1),4))
```
Result:
```text
0.8784
```
Interpretation: Complement of zero conversions.

**Q35. Mean and SD of Binomial(n=100, p=0.3).**

```python
print(100*.3, round((100*.3*.7)**.5,4))
```
Result:
```text
30.0 4.5826
```
Interpretation: Mean = np = 30, SD = sqrt(np(1-p)).

**Q36. Normal(50, 8): P(X > 62).**

```python
print(round(1-stats.norm.cdf(62,50,8),4))
```
Result:
```text
0.0668
```
Interpretation: z = 1.5, upper tail about 6.7%.

**Q37. Normal(50, 8): the value below which 90% of observations fall.**

```python
print(round(stats.norm.ppf(.9,50,8),3))
```
Result:
```text
60.252
```
Interpretation: Inverse CDF (percent point function).

**Q38. 95% CI for the mean monthly income (t-interval).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print([round(v,1) for v in stats.t.interval(.95,len(h)-1,loc=h.monthly_income.mean(),scale=stats.sem(h.monthly_income))])
```
Result:
```text
[np.float64(39362.4), np.float64(41468.3)]
```
Interpretation: We are 95% confident (in the repeated-sampling sense) the population mean lies in this range.

**Q39. 95% CI for the churn proportion.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
p=(c.churned=='Yes').mean(); se=(p*(1-p)/len(c))**.5; print(round(p-1.96*se,4), round(p+1.96*se,4))
```
Result:
```text
0.2956 0.3212
```
Interpretation: Proportion CI = p ± 1.96 SE.

**Q40. Standard error of mean revenue per line.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(stats.sem(s.revenue),3))
```
Result:
```text
31.202
```
Interpretation: SE = s/sqrt(n): precision of the sample mean.

**Q41. Margin of error for a poll with p=0.5, n=1000.**

```python
print(round(1.96*(0.25/1000)**.5,4))
```
Result:
```text
0.031
```
Interpretation: About ±3.1 points - the famous poll margin of error.


## Advanced

**Q42. t-test: do leavers and stayers differ in mean income? Report t and p.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
a=h[h.attrition=='Yes'].monthly_income; b=h[h.attrition=='No'].monthly_income; t,p=stats.ttest_ind(a,b,equal_var=False); print(round(a.mean()),round(b.mean()),round(t,2),p)
```
Result:
```text
31781 42547 -9.42 1.1615468177369069e-19
```
Interpretation: H0: equal mean income. A small p-value means the difference is unlikely under H0.

**Q43. Chi-square test: is overtime associated with attrition?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
ct=pd.crosstab(h.overtime,h.attrition); chi2,p,dof,_=stats.chi2_contingency(ct); print(ct.values.tolist(), round(chi2,2), p, dof)
```
Result:
```text
[[913, 162], [290, 135]] 52.41 4.493436164259868e-13 1
```
Interpretation: p << 0.05, reject independence: overtime is associated with attrition (association, not proof of causation).

**Q44. Chi-square test: is contract type associated with churn?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
ct=pd.crosstab(c.contract,c.churned); chi2,p,dof,_=stats.chi2_contingency(ct); print(round(chi2,1), p, dof)
```
Result:
```text
867.2 4.991961832694783e-189 2
```
Interpretation: Highly significant: contract type matters for churn.

**Q45. Correlation between tenure and income and its p-value.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
r,p=stats.pearsonr(h.years_at_company,h.monthly_income); print(round(r,3),p)
```
Result:
```text
0.525 3.964971773438307e-107
```
Interpretation: Moderate-strong positive correlation; p tests H0: r=0.

**Q46. Spearman rank correlation of tenure and income.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
r,p=stats.spearmanr(h.years_at_company,h.monthly_income); print(round(r,3))
```
Result:
```text
0.468
```
Interpretation: Rank-based; robust to outliers and monotonic non-linear relations.

**Q47. Simple regression of income on tenure: slope, intercept, R².**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
r=stats.linregress(h.years_at_company,h.monthly_income); print(round(r.slope,1),round(r.intercept,1),round(r.rvalue**2,4))
```
Result:
```text
2658.8 27914.7 0.2759
```
Interpretation: Slope = extra income per year of tenure.

**Q48. Predict income for an employee with 12 years of tenure.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
r=stats.linregress(h.years_at_company,h.monthly_income); print(round(r.intercept+r.slope*12))
```
Result:
```text
59820
```
Interpretation: ŷ = a + b x; valid if 12 is within the observed range.

**Q49. Two-proportion z-test: A 250/5000, B 300/5000. Report z and p.**

```python
import math; nA=nB=5000; xA,xB=250,300; pp=(xA+xB)/(nA+nB); z=(xB/nB-xA/nA)/math.sqrt(pp*(1-pp)*(1/nA+1/nB)); print(round(z,3), round(2*(1-stats.norm.cdf(abs(z))),4))
```
Result:
```text
2.193 0.0283
```
Interpretation: A 1-point lift (5%->6%) is significant at 5% with 5,000 users per arm.

**Q50. 95% CI for the difference in conversion (B - A) for the same test.**

```python
import math; pA,pB,n=.05,.06,5000; se=math.sqrt(pA*(1-pA)/n+pB*(1-pB)/n); d=pB-pA; print(round(d-1.96*se,4), round(d+1.96*se,4))
```
Result:
```text
0.0011 0.0189
```
Interpretation: The interval excludes 0, supporting a real improvement.

**Q51. Sample size per arm to detect 5% -> 6% (alpha 5%, power 80%).**

```python
p1,p2=.05,.06; n=((stats.norm.ppf(.975)+stats.norm.ppf(.8))**2*(p1*(1-p1)+p2*(1-p2)))/(p2-p1)**2; print(round(n))
```
Result:
```text
8155
```
Interpretation: Small lifts need thousands of users.

**Q52. Power analysis idea: what is the Type II error if power is 80%?**

```python
print(round(1-.8,2))
```
Result:
```text
0.2
```
Interpretation: beta = 1 - power = 0.20.

**Q53. Mann-Whitney test (non-parametric) for income of leavers vs stayers.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
a=h[h.attrition=='Yes'].monthly_income; b=h[h.attrition=='No'].monthly_income; print(stats.mannwhitneyu(a,b).pvalue)
```
Result:
```text
9.61127691443697e-17
```
Interpretation: Rank-based alternative when normality is doubtful.

**Q54. ANOVA: does mean monthly income differ across departments?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
g=[d.monthly_income for _,d in h.groupby('department')]; f,p=stats.f_oneway(*g); print(round(f,2),p)
```
Result:
```text
87.68 5.583847658262916e-81
```
Interpretation: H0: all department means equal.

**Q55. Bootstrap 95% CI for the median revenue per line (1,000 resamples, seed 1).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
rng=np.random.default_rng(1); m=[np.median(rng.choice(s.revenue.values,len(s))) for _ in range(1000)]; print(np.round(np.percentile(m,[2.5,97.5]),2))
```
Result:
```text
[929.1 967.2]
```
Interpretation: Bootstrapping gives a CI for statistics without a formula.

**Q56. Check normality of income with the Shapiro-Wilk test on a 500-row sample (seed 1).**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(stats.shapiro(h.monthly_income.sample(500,random_state=1)).pvalue,4))
```
Result:
```text
0.0
```
Interpretation: Small p means non-normal; with large n tests flag trivial deviations, so also look at a QQ plot.

**Q57. Z-score outliers: how many employees have |z|>3 in income?**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
z=(h.monthly_income-h.monthly_income.mean())/h.monthly_income.std(); print((z.abs()>3).sum())
```
Result:
```text
6
```
Interpretation: Few or none: income is not heavy tailed here.

**Q58. Expected value: a promo gives Rs.200 off with probability 0.15 and nothing otherwise; cost to company?**

```python
print(round(.15*200,2))
```
Result:
```text
30.0
```
Interpretation: E[X] = Σ x p = Rs. 30 per customer on average.

**Q59. Covariance and correlation of revenue and cost per line.**

```python
h=pd.read_csv(D+'hr_attrition.csv'); c=pd.read_csv(D+'churn.csv'); s=pd.read_csv(D+'sales_flat.csv'); from scipy import stats
print(round(s.revenue.cov(s.cost),1), round(s.revenue.corr(s.cost),4))
```
Result:
```text
17553402.7 0.9887
```
Interpretation: Covariance depends on units; correlation near 1 indicates a near-linear relation.
