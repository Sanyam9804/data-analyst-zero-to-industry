# Lesson 8: Advanced Power BI (RLS, OLS, Refresh, Gateway, Performance, Deployment)

> Module: 05-POWER-BI | Lesson file: `08-advanced-powerbi-security-refresh.md`

## 1. Topic introduction
Production features: securing data, refreshing it, tuning it and deploying it.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create row-level security roles
- Explain object-level security basics
- Configure scheduled and incremental refresh; explain gateways
- Use Performance Analyzer and optimise DAX
- Describe workspaces and deployment practices

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

- **Row-level security (RLS):** Modeling > Manage roles > add a DAX filter on a table, e.g. `[region] = "North"` on dim_customer, or dynamic `[manager_email] = USERPRINCIPALNAME()`. Test with *View as*. In the Service assign users/groups to the role. Applies to viewers, not workspace Admin/Member/Contributor.
- **Object-level security (OLS):** hide tables/columns from roles (set via external tools such as Tabular Editor).
- **Scheduled refresh:** Service > dataset settings > schedule (up to 8/day on Pro). **Incremental refresh:** define `RangeStart` and `RangeEnd` Date/Time parameters, filter the date column, then set the policy (e.g., store 3 years, refresh last 7 days). Requires a source that supports query folding for best results.
- **Gateway:** software that lets the Service refresh on-premises sources (standard/enterprise gateway; personal mode for single users). Keep it on a reliable machine and keep credentials current.
- **Performance:** use Performance Analyzer (View tab) to time visuals (DAX query vs display); reduce visuals per page; avoid bi-directional filters, high-cardinality columns, iterators over large tables; use variables; use measures not calculated columns; aggregate tables for very large data.
- **Deployment:** Workspaces (dev/test/prod), deployment pipelines, apps for distribution, sensitivity labels, certified datasets, version control of PBIP/TMDL files, documentation of measures.

## 5. Why it is important
Enterprises care about security and reliability as much as visuals.

## 6. Real-world business example
Regional managers see only their region via RLS on a single shared report.

## 7. Syntax or formula
RLS filter on dim_customer: [region] = USERPRINCIPALNAME() lookups or fixed value
Parameters: RangeStart, RangeEnd (Date/Time)

## 8. Step-by-step demonstration
**The code**

```text
Modeling > Manage roles > New role 'North Manager'
Table filter on dim_customer: [region] = "North"
Modeling > View as > North Manager
Service > dataset > Security > add members
```

**Line by line**

| Line | What it does |
|---|---|
| `Modeling > Manage roles > New role 'North Manager'` | Create a role. |
| `Table filter on dim_customer: [region] = "North"` | Rows are limited to North customers. |
| `Modeling > View as > North Manager` | Test the role. |
| `Service > dataset > Security > add members` | Assign people to the role after publishing. |

## 9. Practical exercise
Create the role in the demo and use View as. What net revenue does a North Manager see? (revenue of customers in the North region)

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
12555351.25
```

**Practical exercise - what your answer should produce:**

```text
12555351.25
```

## 11. Common mistakes
- Forgetting to assign members in the Service.
- Testing RLS only as the owner.
- Incremental refresh without parameters named exactly RangeStart/RangeEnd.

## 12. Best practices
- Use groups for role membership.
- Document every role.
- Monitor refresh failures.

## 13. Beginner questions
1. What is RLS?

## 14. Intermediate questions
1. Why a gateway?

## 15. Advanced questions
1. How does incremental refresh help?

## 16. Interview questions
1. How do you find a slow visual?

## 17. Detailed solutions
**Practical exercise**

```text
Steps as in the demo.
```
Compare with the value below.

**Beginner questions**

1. Row-level security restricting rows visible to a user.

**Intermediate questions**

1. To refresh on-premises data sources from the Service.

**Advanced questions**

1. Only recent partitions are refreshed, reducing time and load.

**Interview questions**

1. Performance Analyzer; check DAX query time and optimise the measure or model.

## 18. Completion checklist
- [ ] I can create row-level security roles
- [ ] I can explain object-level security basics
- [ ] I can configure scheduled and incremental refresh; explain gateways
- [ ] I can use Performance Analyzer and optimise DAX
- [ ] I can describe workspaces and deployment practices
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
