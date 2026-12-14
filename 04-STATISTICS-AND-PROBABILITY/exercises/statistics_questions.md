# Statistics Questions (questions only)

Use Python (pandas, scipy) or Excel. Datasets: `15-PRACTICE-LAB/datasets/` (hr_attrition, churn, sales_flat). Answers: `../answers/statistics_answers.md`.


## Beginner

1. Find the mean of 12, 15, 11, 18, 14.
2. Find the median of 7, 3, 9, 5, 100, 4.
3. Find the mode of 2, 3, 3, 5, 3, 7, 7.
4. Range of 20, 45, 12, 39, 51.
5. Sample variance of 4, 8, 6, 5, 3.
6. Sample standard deviation of 4, 8, 6, 5, 3.
7. What is P(rolling a 5 or 6) on a fair die?
8. A bag has 3 red and 7 blue balls. P(red)?
9. P(not A) if P(A) = 0.35.
10. Two independent events A (0.3) and B (0.6). P(A and B)?
11. P(A or B) if P(A)=0.5, P(B)=0.4, P(A and B)=0.2.
12. Z-score of a value 75 when mean is 60 and SD is 10.
13. What percentage of normal data lies within one SD of the mean? (compute)
14. Compute the mean income in the HR dataset.
15. Compute the median income in the HR dataset and compare with the mean.
16. What is the overall attrition rate in the HR data?
17. What is the overall churn rate in the churn dataset?
18. How many employees work overtime?
19. Coefficient of variation of sales revenue per line.
20. Interpret: mean revenue per line is above the median. What does that say?

## Intermediate

21. Compute Q1, Q3 and IQR of revenue per line.
22. Upper outlier fence for revenue and the number of lines above it.
23. Skewness and excess kurtosis of income.
24. Percentile rank: what share of employees earn less than 50,000?
25. The 90th percentile of income.
26. P(attrition | overtime = Yes).
27. P(attrition | overtime = No).
28. Risk ratio: attrition rate of overtime / non-overtime.
29. P(churn | Month-to-month).
30. P(Month-to-month | churned) (reverse conditional).
31. Are 'overtime' and 'gender' independent? Compute expected P(both) vs observed.
32. Bayes: 2% of transactions are fraud. A rule flags 90% of fraud and 5% of genuine ones. P(fraud | flagged)?
33. Binomial: P(exactly 3 conversions in 20 visitors) at p=0.1.
34. Binomial: P(at least 1 conversion in 20 visitors) at p=0.1.
35. Mean and SD of Binomial(n=100, p=0.3).
36. Normal(50, 8): P(X > 62).
37. Normal(50, 8): the value below which 90% of observations fall.
38. 95% CI for the mean monthly income (t-interval).
39. 95% CI for the churn proportion.
40. Standard error of mean revenue per line.
41. Margin of error for a poll with p=0.5, n=1000.

## Advanced

42. t-test: do leavers and stayers differ in mean income? Report t and p.
43. Chi-square test: is overtime associated with attrition?
44. Chi-square test: is contract type associated with churn?
45. Correlation between tenure and income and its p-value.
46. Spearman rank correlation of tenure and income.
47. Simple regression of income on tenure: slope, intercept, R².
48. Predict income for an employee with 12 years of tenure.
49. Two-proportion z-test: A 250/5000, B 300/5000. Report z and p.
50. 95% CI for the difference in conversion (B - A) for the same test.
51. Sample size per arm to detect 5% -> 6% (alpha 5%, power 80%).
52. Power analysis idea: what is the Type II error if power is 80%?
53. Mann-Whitney test (non-parametric) for income of leavers vs stayers.
54. ANOVA: does mean monthly income differ across departments?
55. Bootstrap 95% CI for the median revenue per line (1,000 resamples, seed 1).
56. Check normality of income with the Shapiro-Wilk test on a 500-row sample (seed 1).
57. Z-score outliers: how many employees have |z|>3 in income?
58. Expected value: a promo gives Rs.200 off with probability 0.15 and nothing otherwise; cost to company?
59. Covariance and correlation of revenue and cost per line.
