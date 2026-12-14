from lessonlib import mk
M = "04-STATISTICS-AND-PROBABILITY"
H = "h = pd.read_csv(D+'hr_attrition.csv')\n"
LESSONS = [
mk(M, "descriptive-statistics", "Lesson 1: Descriptive Statistics (Mean, Median, Mode, Spread)",
 "Descriptive statistics summarise a dataset with a few numbers: where the centre is and how spread out the values are.",
 ["Calculate and interpret mean, median and mode", "Calculate range, variance and standard deviation", "Choose the right measure for skewed data", "Explain sample vs population formulas"],
 """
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
**Sample vs population:** use `n-1` (Bessel's correction) when your data is a sample of a bigger group.""",
 "Every report begins with centre and spread; the wrong measure (mean of a skewed variable) misleads decisions.", "Average order value is Rs. 3,100 but the median is Rs. 1,800: a few huge orders lift the mean. Plan shipping offers around the median.",
 "mean = Σx / n\nvariance (sample) = Σ(x - mean)² / (n - 1)\nstd = √variance\nCV = std / mean",
 [("h = pd.read_csv(D + 'hr_attrition.csv')", "Load HR data (1,500 employees)."), ("x = h['monthly_income']", "Pick the variable."), ("print('mean  ', round(x.mean()))", "Arithmetic mean."), ("print('median', round(x.median()))", "Middle value; compare with the mean."), ("print('std   ', round(x.std()))", "Sample standard deviation (pandas uses n-1)."), ("print('range ', x.max() - x.min())", "Spread between extremes."), ("print('CV    ', round(x.std() / x.mean(), 2))", "Relative variability.")],
 "Compute mean, median and standard deviation of `years_at_company`. Is the distribution skewed? Say which direction and why.", "x = pd.read_csv(D+'hr_attrition.csv')['years_at_company']\nprint(round(x.mean(),2), round(x.median(),2), round(x.std(),2))\nprint('skew', round(x.skew(),2))", "Mean above median and positive skew indicate right skew: many newer employees, a few very long-serving.",
 ["Using the mean for skewed data without the median.", "Dividing by n instead of n-1 for a sample.", "Interpreting standard deviation without units.", "Calling mode meaningful for continuous data."],
 ["Report centre + spread together.", "Plot a histogram before trusting a mean.", "State sample vs population."],
 [("What is the median of 3, 5, 7, 100?", "6 (average of 5 and 7)."), ("Which is resistant to outliers: mean or median?", "Median.")],
 [("Why divide by n-1 for sample variance?", "It corrects the underestimate of spread when the sample mean is used instead of the true mean (unbiased estimator).")], [("Two stores have the same mean sales but different standard deviations. What does it mean?", "The store with higher SD is less predictable; it needs more safety stock and a different forecast.")],
 [("Mean vs median - when use which?", "Mean for symmetric data; median for skewed data or outliers."), ("What does a standard deviation of 0 mean?", "All values are identical.")], kind="python", prereq="None."),

mk(M, "percentiles-quartiles-outliers-shape", "Lesson 2: Percentiles, Quartiles, IQR, Outliers, Skewness and Kurtosis",
 "These tools describe the shape of data and help you find unusual values.",
 ["Compute percentiles, quartiles and IQR", "Detect outliers with the 1.5xIQR rule and z-scores", "Interpret skewness and kurtosis", "Read a box plot"],
 """
- **Percentile p**: value below which p% of the data falls. **Quartiles**: Q1 (25th), Q2 = median, Q3 (75th). **IQR = Q3 - Q1**.
- **Tukey fences:** lower = Q1 - 1.5 IQR; upper = Q3 + 1.5 IQR. Values outside are *potential outliers* (investigate, do not auto-delete).
- **Z-score** `z = (x - mean) / std`: how many standard deviations from the mean. |z| > 3 is unusual for roughly normal data.
- **Skewness:** 0 symmetric; > 0 right tail; < 0 left tail. **Kurtosis** (excess): 0 like a normal curve; > 0 heavy tails (more extreme values); < 0 light tails.
- **Box plot:** box = Q1..Q3, line = median, whiskers = fences, dots = outliers.
- Outliers can be errors (typo), genuine rare events (a bulk order) or a different population; the response differs.""",
 "Outlier handling changes averages and models; an analyst must justify every exclusion.", "A Rs. 9,00,000 order among Rs. 2,000 orders: genuine B2B bulk sale or a data entry error? Check, then decide.",
 "IQR = Q3 - Q1\nFences: Q1 - 1.5*IQR, Q3 + 1.5*IQR\nz = (x - mean)/std",
 [("s = pd.read_csv(D + 'sales_flat.csv')['revenue']", "Revenue per sales line."), ("q1, q3 = s.quantile([0.25, 0.75])", "First and third quartile."), ("iqr = q3 - q1", "Interquartile range."), ("hi = q3 + 1.5 * iqr", "Upper outlier fence."), ("print(round(q1), round(q3), round(iqr), round(hi))", "Show the quartiles and fence."), ("print('outliers above fence:', (s > hi).sum(), 'of', len(s))", "How many lines exceed the fence."), ("print('skew', round(s.skew(), 2), 'kurtosis', round(s.kurt(), 2))", "Strong positive skew and heavy tails.")],
 "For `monthly_income` in `hr_attrition.csv` compute Q1, Q3, IQR, the upper fence and how many employees are above it.", H + "x=h.monthly_income\nq1,q3=x.quantile([.25,.75]); iqr=q3-q1; hi=q3+1.5*iqr\nprint(q1,q3,iqr,hi,(x>hi).sum())", "Employees above the fence are high earners (maybe managers), not necessarily errors.",
 ["Deleting every outlier automatically.", "Using z-scores on highly skewed data.", "Confusing percentile with percent."],
 ["Visualise first.", "Document each exclusion.", "Run results with and without outliers."],
 [("What is the IQR?", "Q3 minus Q1, the spread of the middle 50%."), ("What does a z-score of 2 mean?", "The value is 2 standard deviations above the mean.")], [("Which fence rule flags outliers?", "Below Q1-1.5 IQR or above Q3+1.5 IQR.")], [("Revenue skewness is +4. What do you do before modelling?", "Consider a log transform or use median/percentile summaries; check outliers for validity.")],
 [("How do you handle outliers?", "Investigate cause; fix errors, keep genuine values but use robust statistics, or analyse separately; always document.")], kind="python"),

mk(M, "probability-basics", "Lesson 3: Probability (Basic, Independent, Dependent, Conditional, Bayes)",
 "Probability measures uncertainty. It underlies hypothesis tests, A/B tests and risk scores.",
 ["Compute basic probabilities", "Distinguish independent and dependent events", "Use the addition and multiplication rules", "Compute conditional probability and apply Bayes' theorem"],
 """
- **P(A) = favourable outcomes / all outcomes** (0 to 1).
- **Complement:** P(not A) = 1 - P(A).
- **Addition rule:** P(A or B) = P(A) + P(B) - P(A and B).
- **Independent events** (one does not affect the other): P(A and B) = P(A) x P(B).
- **Dependent events / conditional probability:** `P(A|B) = P(A and B) / P(B)`.
- **Bayes:** `P(A|B) = P(B|A) x P(A) / P(B)`. Updates a belief with evidence.
- Business use: P(churn | month-to-month contract), P(buy | added to cart). Conditional rates from data are *estimates*.""",
 "Conversion rates, risk and fraud scores are conditional probabilities; Bayes explains why rare-event alarms are mostly false.", "If 30% of customers churn, but 48% of month-to-month customers churn, P(churn | month-to-month) = 0.48, so contract type is informative.",
 "P(A and B) = P(A) x P(B)  (independent)\nP(A|B) = P(A and B) / P(B)\nBayes: P(A|B) = P(B|A) P(A) / P(B)",
 [("c = pd.read_csv(D + 'churn.csv')", "Load churn data."), ("p_churn = (c.churned == 'Yes').mean()", "P(churn): overall churn probability."), ("m2m = c.contract == 'Month-to-month'", "Boolean flag for month-to-month."), ("print('P(churn)            ', round(p_churn, 3))", "Overall churn probability."), ("print('P(m2m)              ', round(m2m.mean(), 3))", "Share on month-to-month."), ("print('P(churn | m2m)      ', round((c[m2m].churned == 'Yes').mean(), 3))", "Conditional probability."), ("print('P(churn | other)    ', round((c[~m2m].churned == 'Yes').mean(), 3))", "Compare: contract type changes risk.")],
 "A test for a disease has 99% sensitivity and 95% specificity; prevalence is 1%. Use Bayes: what is P(disease | positive)?", "p_d=0.01; sens=0.99; spec=0.95\np_pos = sens*p_d + (1-spec)*(1-p_d)\nprint(round(sens*p_d/p_pos,3))", "About 16.7%: with a rare condition most positives are false alarms (the base rate matters).",
 ["Assuming independence without checking.", "Confusing P(A|B) with P(B|A).", "Ignoring base rates."],
 ["Define the event and the population before computing.", "Show the denominator."],
 [("P(head) for a fair coin?", "0.5."), ("What is P(not A) if P(A)=0.3?", "0.7.")], [("Two independent events A (0.4) and B (0.5): P(A and B)?", "0.2.")], [("Why are alarms for rare events mostly false?", "Even a small false-positive rate applied to the huge non-event group exceeds true positives (base-rate fallacy).")],
 [("Explain conditional probability with a business example.", "P(purchase | clicked ad) - purchase probability among people who clicked.")], kind="python"),

mk(M, "distributions-normal-binomial", "Lesson 4: Probability Distributions (Normal and Binomial)",
 "Distributions describe how values or counts are spread. The normal and binomial cover many business problems.",
 ["Describe a probability distribution", "Use the normal distribution, z-scores and the 68-95-99.7 rule", "Use the binomial distribution for success counts", "Compute probabilities with scipy"],
 """
- **Normal:** bell-shaped, defined by mean μ and standard deviation σ. 68% within ±1σ, 95% within ±2σ, 99.7% within ±3σ. `z = (x-μ)/σ`; look up the probability with the standard normal table or `scipy.stats.norm.cdf`.
- **Central Limit Theorem:** the distribution of sample means is approximately normal for large samples, even if the data are not normal. This is why many tests work.
- **Binomial:** number of successes in n independent trials with success probability p: `P(X=k) = C(n,k) p^k (1-p)^(n-k)`; mean = np, variance = np(1-p). Example: number of conversions among 100 visitors.
- **Poisson** (bonus): counts of events per interval (tickets per day).""",
 "Confidence intervals, tests and forecasting error bands rely on these distributions.", "If a call centre gets conversions with p=0.07 per visitor, the chance of at least 10 conversions in 100 visitors is binomial.",
 "Normal: z = (x - μ)/σ\nBinomial: P(X=k) = C(n,k) p^k (1-p)^(n-k)",
 [("from scipy import stats", "Import the statistics module."), ("print('P(X<=60000) income normal(mean 40000,sd 12000):', round(stats.norm.cdf(60000, 40000, 12000), 4))", "Probability a normally distributed income is at most 60,000."), ("print('z for 60000:', round((60000-40000)/12000, 2))", "Same value as a z-score."), ("print('P(exactly 7 of 100 convert at p=0.07):', round(stats.binom.pmf(7, 100, 0.07), 4))", "Binomial point probability."), ("print('P(at least 10):', round(1 - stats.binom.cdf(9, 100, 0.07), 4))", "Cumulative: 1 minus P(X<=9).")],
 "Daily orders are roughly normal with mean 33 and SD 6. What fraction of days have more than 45 orders?", "from scipy import stats\nprint(round(1 - stats.norm.cdf(45, 33, 6), 4))", "z = 2; about 2.3% of days.",
 ["Assuming everything is normal.", "Using binomial when trials are not independent.", "Forgetting to convert to z-scores."],
 ["Check normality with a histogram/QQ plot.", "State assumptions."],
 [("What percentage lies within 2 standard deviations?", "About 95%.")], [("Mean and variance of Binomial(n=50, p=0.2)?", "Mean 10, variance 8.")], [("Why do sample means look normal?", "Central Limit Theorem.")],
 [("Where do you see the normal distribution in analytics?", "Errors, test statistics, many natural measurements; also sampling distributions of means.")], kind="python"),

mk(M, "sampling-and-confidence-intervals", "Lesson 5: Populations, Samples, Sampling Bias and Confidence Intervals",
 "You rarely see all the data. Sampling lets you estimate the whole from a part, and confidence intervals say how sure you are.",
 ["Define population, sample, parameter and statistic", "Explain random, stratified and biased sampling", "Compute the standard error and a confidence interval for a mean and a proportion", "Interpret a confidence interval correctly"],
 """
- **Population:** everyone you care about. **Sample:** the subset you measured. **Parameter** describes the population (μ), **statistic** describes the sample (x̄).
- **Sampling methods:** simple random, stratified (sample within groups), systematic, cluster, convenience (risky).
- **Sampling bias:** the sample differs systematically from the population (e.g., surveying only app users).
- **Standard error (SE)** of a mean = `s / √n`. Larger n -> smaller SE.
- **95% CI for a mean:** `x̄ ± t × SE` (t ≈ 1.96 for large n). **For a proportion:** `p̂ ± 1.96 √(p̂(1-p̂)/n)`.
- **Interpretation:** if we repeated the sampling many times, about 95% of such intervals would contain the true value. It is NOT 'a 95% chance the true value is in this interval'.
- Margin of error shrinks with the square root of n: 4x the sample halves the margin.""",
 "Reporting a single number without uncertainty is misleading; CIs are the honest way to report estimates.", "Churn rate in a sample of 5,000 is 30.8% ± 1.3 points: the true churn rate is probably between 29.5% and 32.1%.",
 "SE = s/√n\nCI (mean) = x̄ ± t·SE\nCI (proportion) = p̂ ± z·√(p̂(1-p̂)/n)",
 [("c = pd.read_csv(D + 'churn.csv')", "Load data."), ("p = (c.churned == 'Yes').mean(); n = len(c)", "Observed churn proportion and sample size."), ("se = (p * (1 - p) / n) ** 0.5", "Standard error of a proportion."), ("print('churn', round(p, 4), 'CI', round(p - 1.96*se, 4), round(p + 1.96*se, 4))", "95% confidence interval."), ("x = c.monthly_charges", "Now a mean."), ("from scipy import stats", "Import stats."), ("print(stats.t.interval(0.95, len(x)-1, loc=x.mean(), scale=stats.sem(x)))", "95% CI for the mean monthly charge.")],
 "Take a random sample of 500 customers (seed 1) and compute the 95% CI for churn. Does it contain the full-data churn rate?", "c = pd.read_csv(D+'churn.csv'); s = c.sample(500, random_state=1)\np=(s.churned=='Yes').mean(); se=(p*(1-p)/500)**.5\nprint(round(p-1.96*se,3), round(p+1.96*se,3), round((c.churned=='Yes').mean(),3))", "A wider interval (smaller n) that should contain the true rate about 95% of the time.",
 ["Saying '95% probability the mean lies in the interval'.", "Using a biased sample.", "Ignoring that n is small.", "Confusing SD with SE."],
 ["Report estimate + interval.", "Describe how the sample was drawn."],
 [("What is a sample?", "A subset of the population actually measured.")], [("How does n affect the margin of error?", "It shrinks with √n; quadrupling n halves it.")], [("A survey was sent only to app users. What is the risk?", "Selection/sampling bias: non-app users may differ, so results may not generalise.")],
 [("Explain a confidence interval to a manager.", "A range of plausible values for the true figure given our sample; wider means less certainty.")], kind="python"),

mk(M, "hypothesis-testing", "Lesson 6: Hypothesis Testing (Null, Alternative, p-value, Errors, Significance)",
 "Hypothesis tests decide whether a difference you see is likely real or just random noise.",
 ["State null and alternative hypotheses", "Explain p-value, significance level alpha, Type I and II errors, power", "Run t-tests and chi-square tests with scipy", "Report results in plain English"],
 """
**Process:** (1) State H0 (no effect/difference) and H1. (2) Choose alpha (usually 0.05). (3) Compute the test statistic and **p-value**. (4) If p < alpha, reject H0; else fail to reject. (5) Interpret with effect size.
- **p-value:** the probability of seeing a result at least this extreme if H0 were true. It is not the probability that H0 is true.
- **Type I error (false positive):** reject a true H0; probability = alpha. **Type II error (false negative):** fail to reject a false H0; probability = beta. **Power** = 1 - beta.
- **Statistical vs practical significance:** with huge samples tiny differences are 'significant'; always report the size of the effect and a CI.
- **Tests:** two-sample t-test (compare two means), paired t-test, chi-square test (association between categories), z-test for proportions, ANOVA (3+ means).
- Multiple tests inflate false positives (use Bonferroni or pre-register).""",
 "It is the basis of A/B testing and of claims like 'overtime workers leave more'.", "Is the churn rate for month-to-month contracts really higher, or is it noise? A chi-square test gives p < 0.001.",
 "t = (x̄1 - x̄2) / √(s1²/n1 + s2²/n2)\nchi-square = Σ (Observed - Expected)² / Expected",
 [("from scipy import stats", "Import."), ("h = pd.read_csv(D + 'hr_attrition.csv')", "Load HR data."), ("a = h[h.attrition == 'Yes'].monthly_income", "Income of leavers."), ("b = h[h.attrition == 'No'].monthly_income", "Income of stayers."), ("t, p = stats.ttest_ind(a, b, equal_var=False)", "Welch two-sample t-test (does not assume equal variances)."), ("print('mean leavers', round(a.mean()), 'stayers', round(b.mean()), 't', round(t, 2), 'p', round(p, 4))", "Compare means and report the p-value."), ("ct = pd.crosstab(h.overtime, h.attrition)", "Table of overtime vs attrition."), ("chi2, p2, dof, _ = stats.chi2_contingency(ct)", "Chi-square test of independence."), ("print(ct.to_string()); print('chi2', round(chi2, 1), 'p', p2)", "A tiny p-value means overtime and attrition are associated.")],
 "Test whether average `distance_from_home_km` differs between leavers and stayers (Welch t-test). State H0, H1 and the conclusion.", H + "from scipy import stats\na=h[h.attrition=='Yes'].distance_from_home_km; b=h[h.attrition=='No'].distance_from_home_km\nprint(round(a.mean(),2), round(b.mean(),2), stats.ttest_ind(a,b,equal_var=False))", "H0: means equal; H1: means differ. Use alpha 0.05 and read the p-value printed.",
 ["Saying 'p=0.03 means 97% chance the effect is real'.", "p-hacking: trying many tests until one is significant.", "Ignoring effect size.", "Using a t-test on heavily skewed small samples without checking."],
 ["Write hypotheses before looking.", "Report effect size and CI.", "Correct for multiple comparisons."],
 [("What is a null hypothesis?", "The default claim of no effect/difference.")], [("What is a Type I error?", "Rejecting a true null hypothesis (false positive).")], [("A result is significant at p=0.001 but the difference is Rs. 3. Should we act?", "Probably not - statistically significant but practically trivial; consider effect size and cost.")],
 [("Explain p-value to a non-technical person.", "If nothing was really going on, how surprising would our data be? A small p-value means very surprising, so something is probably going on.")], kind="python"),

mk(M, "correlation-regression", "Lesson 7: Correlation, Covariance and Regression Fundamentals",
 "How do two variables move together, and can we predict one from the other?",
 ["Compute covariance and Pearson correlation", "Interpret correlation strength and the causation warning", "Fit and interpret a simple linear regression (slope, intercept, R²)", "Check residuals and extrapolation risk"],
 """
- **Covariance** `cov(x,y) = Σ(x-x̄)(y-ȳ)/(n-1)`: direction of co-movement, but scale-dependent.
- **Pearson correlation** `r = cov(x,y)/(s_x s_y)`, between -1 and +1. |r| < 0.3 weak, 0.3-0.7 moderate, > 0.7 strong (rule of thumb). Measures *linear* association only.
- **Correlation is not causation:** confounders, reverse causation and coincidence can create correlation (ice-cream sales and drowning).
- **Simple linear regression:** `y = a + b x`; slope `b = cov/var(x)`, intercept `a = ȳ - b x̄`. Interpretation: each +1 in x is associated with +b in y.
- **R²** = share of the variance in y explained by x (0 to 1). **Residuals** = actual - predicted; they should look random.
- Do not extrapolate far outside the data range. Multiple regression adds more predictors.""",
 "Used to quantify relationships (price vs units, tenure vs income) and to build simple forecasts.", "HR: each extra year of tenure is associated with about Rs. 2,000 higher monthly income (slope), with R² showing how much tenure explains.",
 "r = cov(x,y)/(sx·sy)\nŷ = a + b·x,  b = cov(x,y)/var(x),  a = ȳ - b·x̄",
 [("from scipy import stats", "Import."), ("h = pd.read_csv(D + 'hr_attrition.csv')", "Load."), ("r = h.monthly_income.corr(h.years_at_company)", "Pearson correlation."), ("res = stats.linregress(h.years_at_company, h.monthly_income)", "Fit income = a + b x tenure."), ("print('r', round(r, 3), 'slope', round(res.slope), 'intercept', round(res.intercept), 'R2', round(res.rvalue**2, 3))", "Slope = rupees per extra year."), ("print('predicted income at 10 years:', round(res.intercept + res.slope * 10))", "Use the line for a prediction (within the data range).")],
 "Regress `unit_price` (x) on revenue per line from `sales_flat.csv`; report slope, R² and say whether price explains revenue well.", "from scipy import stats\ns=pd.read_csv(D+'sales_flat.csv'); r=stats.linregress(s.unit_price, s.revenue)\nprint(round(r.slope,3), round(r.rvalue**2,3))", "Slope near 1 (revenue about equals price times quantity) and R² shows how much of the variation price explains.",
 ["Concluding causation.", "Using Pearson on non-linear relationships.", "Extrapolating beyond the data.", "Ignoring outliers that drive r."],
 ["Always plot a scatter first.", "Report r with n and a CI.", "Check residuals."],
 [("What is the range of r?", "-1 to +1.")], [("What does R² = 0.64 mean?", "The model explains 64% of the variation in y.")], [("Correlation is 0.9 between ad spend and sales. Can we say ads cause sales?", "No: both may rise with season/budgets; run an experiment or control for confounders.")],
 [("Covariance vs correlation?", "Correlation is covariance standardised to -1..+1, so it is unit-free and comparable.")], kind="python"),

mk(M, "ab-testing", "Lesson 8: A/B Testing for Analysts",
 "A/B tests are controlled experiments that measure whether a change causes a better outcome.",
 ["Design an A/B test: hypothesis, metric, randomisation, sample size, duration", "Run a two-proportion z-test", "Interpret lift, p-value and confidence interval", "Recognise common pitfalls (peeking, novelty, SRM)"],
 """
**Design:** (1) Hypothesis ("A shorter checkout raises conversion"). (2) One primary metric (conversion rate) + guardrails (AOV, returns). (3) Randomly assign users to control (A) and variant (B). (4) Decide alpha (0.05), power (80%) and the minimum detectable effect, then compute the **sample size** in advance. (5) Run for full weekly cycles. (6) Analyse once.
**Analysis:** two-proportion z-test: `z = (p_B - p_A) / √(p(1-p)(1/n_A + 1/n_B))` with pooled p. **Lift** = (p_B - p_A)/p_A. Report a CI for the difference.
**Pitfalls:** peeking and stopping early, multiple metrics/segments (false positives), sample ratio mismatch (unequal split), novelty effects, interference between users, ignoring practical significance.""",
 "Experimentation turns opinions into evidence; frequent in product, marketing and e-commerce analyst roles.", "Email subject-line test: A gets 3.0% purchase rate, B 3.6%. Is the lift real?",
 "z = (pB - pA) / sqrt(p_pool (1 - p_pool) (1/nA + 1/nB))\nlift = (pB - pA) / pA",
 [("import math; from scipy import stats", "Imports (we compute the test by hand so the formula is visible)."), ("nA, xA = 5000, 250", "Control: 5000 users, 250 purchases (5.0%)."), ("nB, xB = 5000, 300", "Variant: 5000 users, 300 purchases (6.0%)."), ("pA, pB = xA/nA, xB/nB; pp = (xA+xB)/(nA+nB)", "Rates and pooled rate."), ("z = (pB-pA)/math.sqrt(pp*(1-pp)*(1/nA+1/nB))", "Test statistic."), ("print('lift', round((pB-pA)/pA, 3), 'z', round(z, 2), 'p', round(2*(1-stats.norm.cdf(abs(z))), 4))", "Two-sided p-value.")],
 "How many users per group are needed to detect a lift from 5% to 6% conversion with alpha 0.05 and power 80%? (use the normal approximation)", "from scipy import stats\np1,p2=0.05,0.06; za=stats.norm.ppf(0.975); zb=stats.norm.ppf(0.8)\nn=((za+zb)**2*(p1*(1-p1)+p2*(1-p2)))/(p2-p1)**2\nprint(round(n))", "About 8,000+ users per group: small lifts need big samples.",
 ["Stopping when p<0.05 first appears.", "Testing many variants without correction.", "No sample-size planning.", "Declaring success without looking at guardrails."],
 ["Pre-register hypothesis and metric.", "Randomise by user.", "Run whole weeks.", "Report CI and business impact in rupees."],
 [("What is an A/B test?", "A randomised experiment comparing two versions on a metric.")], [("What is lift?", "Relative improvement of variant over control.")], [("Why is peeking a problem?", "Repeated looks inflate the false-positive rate; use fixed horizon or sequential methods.")],
 [("How do you decide the test duration?", "From required sample size and traffic, rounded up to full weekly cycles.")], kind="python"),
]
