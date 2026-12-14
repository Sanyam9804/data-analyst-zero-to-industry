# Lesson 1: KPI Identification, Requirements Gathering and Stakeholder Communication

> Module: 08-BUSINESS-INTELLIGENCE | Lesson file: `01-kpis-and-requirements.md`

## 1. Topic introduction
Before building a report, agree what to measure and for whom.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Select KPIs that map to goals
- Write a KPI definition card
- Run a requirements interview
- Document dashboard requirements

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**KPI selection:** start from the goal (grow revenue profitably), choose 1 leading + 1 lagging metric, define formula, owner, source, refresh frequency, target and threshold colours. Avoid vanity metrics (page views without conversion).
**KPI card template:** Name | Definition | Formula | Numerator/Denominator | Filters (e.g., exclude cancelled) | Grain | Source table | Owner | Target | Refresh.
**Requirements interview questions:** What decision will this support? Who uses it and how often? Which 5 numbers matter most? Compared to what (target, last year)? What cuts (region, product)? What action follows a red KPI? What data exists? Deadline?
**Stakeholder communication:** confirm in writing, show wireframes early, agree on definitions, set refresh and ownership, manage scope (change log).
**Dashboard requirements doc:** purpose, audience, KPIs, filters, pages/wireframe, data sources, refresh, security (RLS), success criteria.

## 5. Why it is important
Most dashboard rework comes from unclear requirements, not technical errors.

## 6. Real-world business example
Sales head wants 'a dashboard': interview reveals the decision is weekly stock allocation, so the key views are sell-through by region and days of cover.

## 7. Syntax or formula
KPI = definition + formula + owner + target + source

## 8. Step-by-step demonstration
**The code**

```python
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
v = s[s.status != 'Returned']
kpi = {'Net revenue': v.revenue.sum(), 'Orders': v.order_id.nunique(), 'AOV': v.revenue.sum()/v.order_id.nunique(), 'Gross margin %': 100*v.profit.sum()/v.revenue.sum()}
print({k: round(x, 1) for k, x in kpi.items()})
```

**Line by line**

| Line | What it does |
|---|---|
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Source data. |
| `v = s[s.status != 'Returned']` | KPI filter: returns excluded (written in the KPI card). |
| `kpi = {'Net revenue': v.revenue.sum(), 'Orders': v.order_id.nunique(), 'AOV': v.revenue.sum()/v.order_id.nunique(), 'Gross margin %': 100*v.profit.sum()/v.revenue.sum()}` | Four KPIs computed exactly as defined. |
| `print({k: round(x, 1) for k, x in kpi.items()})` | Report them. |

## 9. Practical exercise
Write KPI cards for: Revenue, AOV, Repeat purchase rate, Return rate. Include definition, formula, filters and owner.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
{'Net revenue': np.float64(49037915.9), 'Orders': 10791, 'AOV': np.float64(4544.3), 'Gross margin %': np.float64(23.2)}
```

## 11. Common mistakes
- Vague KPI definitions.
- Too many KPIs.
- No owner or target.
- Building before requirements are agreed.

## 12. Best practices
- Sign-off on definitions.
- Wireframe first.
- Version the KPI dictionary.

## 13. Beginner questions
1. What is a KPI?

## 14. Intermediate questions
1. What goes in a KPI card?

## 15. Advanced questions
1. Stakeholders disagree on a definition. What do you do?

## 16. Interview questions
1. How do you gather requirements?

## 17. Detailed solutions
**Practical exercise**

```text
Template answer (see lesson text). Example: Repeat purchase rate = customers with >=2 non-cancelled orders in the period / customers with >=1 order; owner: CRM head.
```
A good card is unambiguous: two people calculating from it get the same number.

**Beginner questions**

1. A measurable value linked to a business goal.

**Intermediate questions**

1. Definition, formula, filters, source, owner, target, refresh.

**Advanced questions**

1. Show both numbers and the effect, facilitate a decision, record the agreed definition.

**Interview questions**

1. Interview on decisions, audience, metrics, cuts, comparisons and actions; confirm in writing with a wireframe.

## 18. Completion checklist
- [ ] I can select KPIs that map to goals
- [ ] I can write a KPI definition card
- [ ] I can run a requirements interview
- [ ] I can document dashboard requirements
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
