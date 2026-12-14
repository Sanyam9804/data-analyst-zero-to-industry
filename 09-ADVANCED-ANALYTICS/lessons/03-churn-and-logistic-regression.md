# Lesson 3: Churn Analysis and Logistic Regression Fundamentals

> Module: 09-ADVANCED-ANALYTICS | Lesson file: `03-churn-and-logistic-regression.md`

## 1. Topic introduction
Analyse who churns, then fit a simple logistic regression to score risk.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Define churn and compute churn by segment
- Explain logistic regression and odds ratios
- Fit and evaluate a simple model (accuracy, AUC)
- Use model scores to prioritise actions

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**Logistic regression** models the probability of a yes/no outcome: `P(churn) = 1 / (1 + e^-(b0 + b1 x1 + ...))`. Coefficients are log-odds; `exp(coef)` = **odds ratio** (>1 raises risk).
**Workflow:** define target -> train/test split (hold out 25%) -> fit -> evaluate on test (accuracy, precision/recall, ROC-AUC) -> interpret coefficients -> score customers -> decide a threshold using the business cost of a missed churner vs a wasted offer.
**Analyst vs data scientist:** analysts use simple, explainable models to support decisions; deep tuning, feature stores and deployment are data science/ML engineering and are optional for entry-level roles.
**Pitfalls:** leakage (using churn_reason to predict churn), imbalance, overfitting, correlation vs causation.

## 5. Why it is important
A churn score lets retention teams contact the right 10% instead of everyone.

## 6. Real-world business example
Top-decile risk customers have 3x the average churn rate.

## 7. Syntax or formula
odds = p/(1-p); odds ratio = exp(coef)
from sklearn.linear_model import LogisticRegression

## 8. Step-by-step demonstration
**The code**

```python
from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split; from sklearn.metrics import roc_auc_score, accuracy_score
c = pd.read_csv(D + 'churn.csv')
X = pd.get_dummies(c[['tenure_months', 'monthly_charges', 'support_tickets_6m', 'days_since_last_login', 'contract', 'payment_method']], drop_first=True).astype(float)
y = (c.churned == 'Yes').astype(int)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
m = LogisticRegression(max_iter=2000).fit((Xtr - Xtr.mean()) / Xtr.std(), ytr)
p = m.predict_proba((Xte - Xtr.mean()) / Xtr.std())[:, 1]
print('AUC', round(roc_auc_score(yte, p), 3), 'accuracy', round(accuracy_score(yte, p > 0.5), 3))
print(pd.Series(np.exp(m.coef_[0]), X.columns).round(2).sort_values(ascending=False).head(4).to_dict())
```

**Line by line**

| Line | What it does |
|---|---|
| `from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split; from sklearn.metrics import roc_auc_score, accuracy_score` | Import tools. |
| `c = pd.read_csv(D + 'churn.csv')` | Data. |
| `X = pd.get_dummies(c[['tenure_months', 'monthly_charges', 'support_tickets_6m', 'days_since_last_login', 'contract', 'payment_method']], drop_first=True).astype(float)` | Numeric features and one-hot categories (churn_reason is excluded: leakage). |
| `y = (c.churned == 'Yes').astype(int)` | Target. |
| `Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)` | Hold-out test set. |
| `m = LogisticRegression(max_iter=2000).fit((Xtr - Xtr.mean()) / Xtr.std(), ytr)` | Fit on standardised features. |
| `p = m.predict_proba((Xte - Xtr.mean()) / Xtr.std())[:, 1]` | Churn probabilities on the test set. |
| `print('AUC', round(roc_auc_score(yte, p), 3), 'accuracy', round(accuracy_score(yte, p > 0.5), 3))` | Performance. |
| `print(pd.Series(np.exp(m.coef_[0]), X.columns).round(2).sort_values(ascending=False).head(4).to_dict())` | Largest odds ratios per 1 SD increase. |

## 9. Practical exercise
Compute the churn rate in the top 10% highest-risk test customers versus overall (lift).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
AUC 0.815 accuracy 0.747
{'support_tickets_6m': 1.3, 'days_since_last_login': 1.26, 'payment_method_Net Banking': 1.26, 'payment_method_Manual UPI': 1.21}
```

**Practical exercise - what your answer should produce:**

```text
0.728 0.308 2.36
```

## 11. Common mistakes
- Leakage.
- Evaluating on training data.
- Reporting accuracy only on imbalanced data.
- Treating coefficients as causal.

## 12. Best practices
- Hold-out test.
- Explain results in plain language.
- Start with a baseline.

## 13. Beginner questions
1. What does logistic regression predict?

## 14. Intermediate questions
1. What is an odds ratio?

## 15. Advanced questions
1. Why is accuracy misleading for churn?

## 16. Interview questions
1. Do analysts need machine learning?

## 17. Detailed solutions
**Practical exercise**

```python
from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split
c=pd.read_csv(D+'churn.csv'); X=pd.get_dummies(c[['tenure_months','monthly_charges','support_tickets_6m','days_since_last_login','contract']],drop_first=True).astype(float); y=(c.churned=='Yes').astype(int)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y); mu,sd=Xtr.mean(),Xtr.std(); m=LogisticRegression(max_iter=2000).fit((Xtr-mu)/sd,ytr); p=m.predict_proba((Xte-mu)/sd)[:,1]
yv=yte.values; top=yv[np.argsort(-p)[:len(p)//10]]; print(round(top.mean(),3), round(yv.mean(),3), round(top.mean()/yv.mean(),2))
```
Lift = top-decile churn / overall churn.

**Beginner questions**

1. The probability of a binary outcome.

**Intermediate questions**

1. exp(coefficient): multiplicative change in odds per unit change in the feature.

**Advanced questions**

1. If only 30% churn, always predicting 'no churn' gets 70% accuracy; use AUC, precision/recall, lift.

**Interview questions**

1. Not for entry-level; understanding simple models and when to use them is a bonus.

## 18. Completion checklist
- [ ] I can define churn and compute churn by segment
- [ ] I can explain logistic regression and odds ratios
- [ ] I can fit and evaluate a simple model (accuracy, AUC)
- [ ] I can use model scores to prioritise actions
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
