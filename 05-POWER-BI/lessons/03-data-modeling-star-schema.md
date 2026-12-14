# Lesson 3: Data Modeling (Star Schema, Relationships, Date Tables)

> Module: 05-POWER-BI | Lesson file: `03-data-modeling-star-schema.md`

## 1. Topic introduction
A good model makes DAX simple and reports fast. The recommended shape is the star schema.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Explain fact and dimension tables
- Compare star and snowflake schemas
- Create relationships with correct cardinality and filter direction
- Build and mark a date table
- Optimise a model

## 3. Prerequisites
Excel lessons and SQL basics are helpful (star schema, joins).

## 4. Concept explanation
**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.

- **Fact table** (events/transactions, numbers): fact_sales. **Dimension tables** (descriptions): dim_product, dim_customer, dim_date, dim_employee.
- **Star schema:** one central fact surrounded by dimensions, each joined by a single key (one-to-many, dimension -> fact). **Snowflake:** dimensions normalised into sub-dimensions (more joins, slower, harder).
- **Relationships:** Model view, drag key to key. **Cardinality:** One-to-many (1:*) is standard; many-to-many only when needed. **Cross-filter direction:** Single (dimension filters fact) is the default and safest; Both can create ambiguity and slow reports (use sparingly).
- **Date table:** one row per date, continuous, covering all data; create with DAX (`CALENDAR`/`CALENDARAUTO`) or import `dim_date`; **Mark as date table**; relate `dim_date[date]` to `fact_sales[order_date]`. Required for time intelligence.
- **Optimise:** remove unused columns, prefer integers for keys, avoid calculated columns on large tables (use measures), disable auto date/time, hide fact key columns and use measures for aggregations, reduce column cardinality (split datetime).

## 5. Why it is important
Most 'wrong total' bugs and slow reports come from a poor model, not from DAX.

## 6. Real-world business example
Relationship: dim_product[product_id] (1) -> fact_sales[product_id] (many); slicing by product category now filters sales.

## 7. Syntax or formula
dim_date[date] 1 ---> * fact_sales[order_date]
dim_product[product_id] 1 ---> * fact_sales[product_id]
dim_customer[customer_id] 1 ---> * fact_sales[customer_id]

## 8. Step-by-step demonstration
**The code**

```text
Model view > drag dim_product[product_id] onto fact_sales[product_id]
Repeat for customer, employee, date
Table tools > Mark as date table > dim_date[date]
Hide fact_sales key columns
```

**Line by line**

| Line | What it does |
|---|---|
| `Model view > drag dim_product[product_id] onto fact_sales[product_id]` | Creates a 1:* relationship (single direction). |
| `Repeat for customer, employee, date` | Complete the star. |
| `Table tools > Mark as date table > dim_date[date]` | Enables time intelligence. |
| `Hide fact_sales key columns` | Keep the field list clean; analysts use dimension fields instead. |

## 9. Practical exercise
Create the star model. Then check: sum of net_revenue by dim_product[category] must equal the total net_revenue (no fan-out). What is the total?

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
54049247.45
```

**Practical exercise - what your answer should produce:**

```text
54049247.45
```

## 11. Common mistakes
- Joining two fact tables directly.
- Bi-directional filters everywhere.
- Date table with gaps or not marked.
- Using the fact table's date column for time intelligence.

## 12. Best practices
- Keep it a star.
- One date table.
- Hide technical columns.

## 13. Beginner questions
1. What is a fact table?

## 14. Intermediate questions
1. What is cardinality?

## 15. Advanced questions
1. Why avoid bi-directional filtering?

## 16. Interview questions
1. Star vs snowflake?

## 17. Detailed solutions
**Practical exercise**

```text
Total net revenue (all statuses) shown below.
```
If a category total plus the others equals the grand total, the relationship is correct.

**Beginner questions**

1. A table of measurable events, e.g., sales lines.

**Intermediate questions**

1. The relationship type between tables: 1:*, 1:1, *:*.

**Advanced questions**

1. Ambiguous filter paths, performance cost and unexpected totals.

**Interview questions**

1. Star: denormalised dimensions, simpler/faster; snowflake: normalised sub-dimensions.

## 18. Completion checklist
- [ ] I can explain fact and dimension tables
- [ ] I can compare star and snowflake schemas
- [ ] I can create relationships with correct cardinality and filter direction
- [ ] I can build and mark a date table
- [ ] I can optimise a model
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
