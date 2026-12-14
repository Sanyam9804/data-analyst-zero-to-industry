# Statistics Cheat Sheet
| Concept | Formula / rule | Interpretation |
|---|---|---|
| Mean | Σx/n | balance point; sensitive to outliers |
| Median | middle value | robust centre |
| Variance / SD (sample) | Σ(x-x̄)²/(n-1); √ | spread in the data's units |
| z-score | (x-μ)/σ | SDs from the mean; \|z\|>3 unusual |
| IQR / fences | Q3-Q1; Q1-1.5·IQR, Q3+1.5·IQR | outlier screen |
| Correlation | r = cov/(sx·sy) | -1..+1 linear association (not causation) |
| Probability | P(A or B)=P(A)+P(B)-P(A∩B); P(A\|B)=P(A∩B)/P(B) | Bayes: P(A\|B)=P(B\|A)P(A)/P(B) |
| Standard error | s/√n | precision of the mean |
| 95% CI (mean) | x̄ ± t·SE | plausible range for the true mean |
| CI (proportion) | p ± 1.96√(p(1-p)/n) | |
| Hypothesis test | H0 vs H1; reject if p < α | p = how surprising the data is if H0 true |
| Type I / II | α false positive / β false negative; power = 1-β | |
| Two-proportion z | (pB-pA)/√(p(1-p)(1/nA+1/nB)) | A/B test |
| Sample size per arm (two proportions) | ((zα/2+zβ)²(p1q1+p2q2))/(p2-p1)² | plan before the test |
| Regression | ŷ = a + b x; b = cov/var(x) | R² = share of variance explained |
Tests: t-test (means), chi-square (categories), ANOVA (3+ means), Mann-Whitney (non-parametric).
