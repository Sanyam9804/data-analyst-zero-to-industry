# Lesson 3: Probability (Basic, Independent, Dependent, Conditional, Bayes)

> Module: 04-STATISTICS-AND-PROBABILITY | Lesson file: `03-probability-basics.md`

## 1. Topic introduction
Probability measures uncertainty. It underlies hypothesis tests, A/B tests and risk scores.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Compute basic probabilities
- Distinguish independent and dependent events
- Use the addition and multiplication rules
- Compute conditional probability and apply Bayes' theorem

## 3. Prerequisites
Previous lesson in this module.

## 4. Concept explanation
- **P(A) = favourable outcomes / all outcomes** (0 to 1).
- **Complement:** P(not A) = 1 - P(A).
- **Addition rule:** P(A or B) = P(A) + P(B) - P(A and B).
- **Independent events** (one does not affect the other): P(A and B) = P(A) x P(B).
- **Dependent events / conditional probability:** `P(A|B) = P(A and B) / P(B)`.
- **Bayes:** `P(A|B) = P(B|A) x P(A) / P(B)`. Updates a belief with evidence.
- Business use: P(churn | month-to-month contract), P(buy | added to cart). Conditional rates from data are *estimates*.

## 5. Why it is important
Conversion rates, risk and fraud scores are conditional probabilities; Bayes explains why rare-event alarms are mostly false.

## 6. Real-world business example
If 30% of customers churn, but 48% of month-to-month customers churn, P(churn | month-to-month) = 0.48, so contract type is informative.

## 7. Syntax or formula
P(A and B) = P(A) x P(B)  (independent)
P(A|B) = P(A and B) / P(B)
Bayes: P(A|B) = P(B|A) P(A) / P(B)

## 8. Step-by-step demonstration
**The code**

```python
c = pd.read_csv(D + 'churn.csv')
p_churn = (c.churned == 'Yes').mean()
m2m = c.contract == 'Month-to-month'
print('P(churn)            ', round(p_churn, 3))
print('P(m2m)              ', round(m2m.mean(), 3))
print('P(churn | m2m)      ', round((c[m2m].churned == 'Yes').mean(), 3))
print('P(churn | other)    ', round((c[~m2m].churned == 'Yes').mean(), 3))
```

**Line by line**

| Line | What it does |
|---|---|
| `c = pd.read_csv(D + 'churn.csv')` | Load churn data. |
| `p_churn = (c.churned == 'Yes').mean()` | P(churn): overall churn probability. |
| `m2m = c.contract == 'Month-to-month'` | Boolean flag for month-to-month. |
| `print('P(churn)            ', round(p_churn, 3))` | Overall churn probability. |
| `print('P(m2m)              ', round(m2m.mean(), 3))` | Share on month-to-month. |
| `print('P(churn \| m2m)      ', round((c[m2m].churned == 'Yes').mean(), 3))` | Conditional probability. |
| `print('P(churn \| other)    ', round((c[~m2m].churned == 'Yes').mean(), 3))` | Compare: contract type changes risk. |

## 9. Practical exercise
A test for a disease has 99% sensitivity and 95% specificity; prevalence is 1%. Use Bayes: what is P(disease | positive)?

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
P(churn)             0.308
P(m2m)               0.554
P(churn | m2m)       0.478
P(churn | other)     0.097
```

**Practical exercise - what your answer should produce:**

```text
0.167
```

## 11. Common mistakes
- Assuming independence without checking.
- Confusing P(A|B) with P(B|A).
- Ignoring base rates.

## 12. Best practices
- Define the event and the population before computing.
- Show the denominator.

## 13. Beginner questions
1. P(head) for a fair coin?
2. What is P(not A) if P(A)=0.3?

## 14. Intermediate questions
1. Two independent events A (0.4) and B (0.5): P(A and B)?

## 15. Advanced questions
1. Why are alarms for rare events mostly false?

## 16. Interview questions
1. Explain conditional probability with a business example.

## 17. Detailed solutions
**Practical exercise**

```python
p_d=0.01; sens=0.99; spec=0.95
p_pos = sens*p_d + (1-spec)*(1-p_d)
print(round(sens*p_d/p_pos,3))
```
About 16.7%: with a rare condition most positives are false alarms (the base rate matters).

**Beginner questions**

1. 0.5.
2. 0.7.

**Intermediate questions**

1. 0.2.

**Advanced questions**

1. Even a small false-positive rate applied to the huge non-event group exceeds true positives (base-rate fallacy).

**Interview questions**

1. P(purchase | clicked ad) - purchase probability among people who clicked.

## 18. Completion checklist
- [ ] I can compute basic probabilities
- [ ] I can distinguish independent and dependent events
- [ ] I can use the addition and multiplication rules
- [ ] I can compute conditional probability and apply Bayes' theorem
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
