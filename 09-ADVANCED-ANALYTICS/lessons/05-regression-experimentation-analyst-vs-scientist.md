# Lesson 5: Linear Regression for Business, Business Experimentation and Analyst vs Data Scientist

> Module: 09-ADVANCED-ANALYTICS | Lesson file: `05-regression-experimentation-analyst-vs-scientist.md`

## 1. Topic introduction
Use regression to quantify drivers, experiments to prove causes, and know where analyst work ends and data science begins.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Fit a multiple linear regression and interpret coefficients
- Design a business experiment
- Distinguish analyst and data scientist deliverables
- Decide when to escalate to data science

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**Multiple regression:** `income = a + b1*tenure + b2*overtime + ...`; each coefficient = change in y per unit of that x holding the others constant. Check R², p-values, residual plots, multicollinearity.
**Experimentation:** randomise; one change at a time; pre-define metric, sample size and duration; analyse once; consider guardrail metrics and practical significance. When you cannot randomise: before/after with a control group (difference-in-differences) and a caveat about confounders.
**Analyst vs data scientist:** Analysts: descriptive/diagnostic, dashboards, SQL, A/B analysis, simple regressions, communication. Data scientists: predictive/ML models, feature engineering at scale, model deployment/monitoring, deeper statistics. **Entry analyst roles do not require ML**; a strong SQL/BI/statistics/communication base is the priority.

## 5. Why it is important
Interviewers check that you know the boundaries and can still use regression/experiments sensibly.

## 6. Real-world business example
Estimate how much each year of tenure adds to salary after controlling for department.

## 7. Syntax or formula
import statsmodels.formula.api as smf
smf.ols('income ~ tenure + C(overtime)', data=df).fit().summary()

## 8. Step-by-step demonstration
**The code**

```python
import statsmodels.formula.api as smf
h = pd.read_csv(D + 'hr_attrition.csv')
m = smf.ols('monthly_income ~ years_at_company + age + C(overtime) + C(department)', data=h).fit()
print(m.params.round(0).head(4).to_dict())
print('R2', round(m.rsquared, 3), 'p(tenure)', round(m.pvalues['years_at_company'], 5))
```

**Line by line**

| Line | What it does |
|---|---|
| `import statsmodels.formula.api as smf` | Formula interface. |
| `h = pd.read_csv(D + 'hr_attrition.csv')` | Data. |
| `m = smf.ols('monthly_income ~ years_at_company + age + C(overtime) + C(department)', data=h).fit()` | Multiple regression with categorical variables. |
| `print(m.params.round(0).head(4).to_dict())` | Coefficients: rupees per unit change. |
| `print('R2', round(m.rsquared, 3), 'p(tenure)', round(m.pvalues['years_at_company'], 5))` | Fit and significance. |

## 9. Practical exercise
Fit sales profit ~ discount_pct + quantity + C(category) on sales_flat and interpret the discount coefficient in one sentence.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
{'Intercept': 26365.0, 'C(overtime)[T.Yes]': 1205.0, 'C(department)[T.Finance]': -9147.0, 'C(department)[T.Human Resources]': 7202.0}
R2 0.474 p(tenure) 0.0
```

**Practical exercise - what your answer should produce:**

```text
-27.0 0.088
```

## 11. Common mistakes
- Interpreting coefficients causally.
- Ignoring multicollinearity.
- Overfitting with too many variables.

## 12. Best practices
- Start simple.
- Report limits.

## 13. Beginner questions
1. What does a regression coefficient mean?

## 14. Intermediate questions
1. What is R-squared?

## 15. Advanced questions
1. When do you hand a problem to data science?

## 16. Interview questions
1. Is ML required to be a data analyst?

## 17. Detailed solutions
**Practical exercise**

```python
import statsmodels.formula.api as smf
s=pd.read_csv(D+'sales_flat.csv'); m=smf.ols('profit ~ discount_pct + quantity + C(category)',data=s).fit(); print(round(m.params['discount_pct'],1), round(m.rsquared,3))
```
Coefficient = change in profit per extra discount point holding quantity and category constant; likely negative.

**Beginner questions**

1. Expected change in y for a one-unit increase in x, holding others constant.

**Intermediate questions**

1. Share of variance explained.

**Advanced questions**

1. When it needs production ML, large-scale feature engineering, or complex modelling beyond explainable methods.

**Interview questions**

1. No; it is optional growth, not an entry requirement.

## 18. Completion checklist
- [ ] I can fit a multiple linear regression and interpret coefficients
- [ ] I can design a business experiment
- [ ] I can distinguish analyst and data scientist deliverables
- [ ] I can decide when to escalate to data science
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
