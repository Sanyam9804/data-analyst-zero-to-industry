# Power BI Interview Questions (14)

For each question: difficulty, ideal answer, simple explanation, practical example, follow-ups, common mistakes. Practise answering OUT LOUD first. Code results were produced by running the code on the practice data.

## Power BI Q1. What is the difference between Import and DirectQuery?
**Difficulty:** Easy

**Ideal answer:** Import loads data into the in-memory model (fast, scheduled refresh, full DAX); DirectQuery queries the source live (fresh data, slower, feature limits).

**Simple explanation:** Copy the data or ask the source each time.

**Practical example:** Import for 22k rows; DirectQuery for a huge live database.

**Follow-up questions:**
- What is a composite model?
- What about Live connection?

**Common mistakes:** Using DirectQuery by default.

## Power BI Q2. What is a star schema and why does Power BI prefer it?
**Difficulty:** Medium

**Ideal answer:** A central fact table linked to dimension tables with 1:* relationships. It simplifies DAX, filters flow from dimensions to facts, compresses well and is fast.

**Simple explanation:** Facts in the middle, descriptions around them.

**Practical example:** fact_sales with dim_date, dim_product, dim_customer.

**Follow-up questions:**
- Star vs snowflake?
- When is many-to-many needed?

**Common mistakes:** Connecting fact tables directly.

## Power BI Q3. Calculated column vs measure?
**Difficulty:** Medium

**Ideal answer:** Calculated column: computed row by row at refresh and stored, uses row context. Measure: computed at query time in the current filter context, not stored. Prefer measures for aggregations.

**Simple explanation:** Per row and stored vs on the fly.

**Practical example:** Price Band is a column; Net Revenue is a measure.

**Follow-up questions:**
- Which uses more memory?
- Can a measure be used on an axis?

**Common mistakes:** Creating columns for everything.

## Power BI Q4. Explain row context and filter context.
**Difficulty:** Hard

**Ideal answer:** Row context is the current row when iterating (calculated column, SUMX). Filter context is the set of filters from slicers, visuals and CALCULATE determining which rows a measure sees. CALCULATE converts row context into filter context (context transition).

**Simple explanation:** Which row am I on vs which rows are visible.

**Practical example:** The same [Net Revenue] shows North's value in the North row of a table.

**Follow-up questions:**
- What does CALCULATE do?
- What is context transition?

**Common mistakes:** Confusing the two.

## Power BI Q5. What does CALCULATE do? Give an example.
**Difficulty:** Medium

**Ideal answer:** Evaluates an expression in a modified filter context. Example: Website Revenue = CALCULATE([Net Revenue], fact_sales[channel] = "Website").

**Simple explanation:** Recalculate with new filters.

**Practical example:** % of total uses CALCULATE with REMOVEFILTERS.

**Follow-up questions:**
- ALL vs ALLEXCEPT?
- Filter argument vs FILTER function?

**Common mistakes:** Using FILTER on whole tables unnecessarily.

## Power BI Q6. How do you calculate year-over-year growth?
**Difficulty:** Medium

**Ideal answer:** Prev year = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date])); YoY % = DIVIDE([Net Revenue] - [PY], [PY]). Needs a marked date table.

**Simple explanation:** Compare with the same period a year ago.

**Practical example:** YoY card on the executive page.

**Follow-up questions:**
- What if the date table is missing months?
- YTD vs rolling 12 months?

**Common mistakes:** Using the fact date column or an unmarked date table.

## Power BI Q7. What is Power Query and what is M?
**Difficulty:** Medium

**Ideal answer:** Power Query is the ETL layer for connecting, cleaning and shaping data with recorded steps; M is the language behind those steps.

**Simple explanation:** Repeatable cleaning steps.

**Practical example:** Remove duplicates, fix types, unpivot months.

**Follow-up questions:**
- What is query folding?
- Merge vs append?

**Common mistakes:** Doing cleaning in DAX.

## Power BI Q8. What are relationship cardinality and cross-filter direction?
**Difficulty:** Medium

**Ideal answer:** Cardinality: 1:*, 1:1, *:*. Direction: single (dimension filters fact) or both. Use single by default; bi-directional can cause ambiguity and slowness.

**Simple explanation:** How tables connect and which way filters travel.

**Practical example:** Product filters sales, not vice versa.

**Follow-up questions:**
- When would you use both?
- What is an inactive relationship?

**Common mistakes:** Bi-directional everywhere.

## Power BI Q9. How do you implement row-level security?
**Difficulty:** Hard

**Ideal answer:** Define roles in Desktop with DAX table filters (static or dynamic with USERPRINCIPALNAME), test with View as, publish, assign members in the Service. Does not apply to workspace admins/members with edit rights.

**Simple explanation:** Show each person only their rows.

**Practical example:** Regional managers see only their region.

**Follow-up questions:**
- Dynamic RLS design?
- RLS with DirectQuery?

**Common mistakes:** Forgetting to assign users.

## Power BI Q10. A dashboard is slow. What do you do?
**Difficulty:** Hard

**Ideal answer:** Use Performance Analyzer to find slow visuals; reduce visuals/cardinality; fix the model (star schema, remove unused columns); optimise DAX (variables, avoid iterators on big tables); avoid bi-directional filters; consider aggregations and incremental refresh.

**Simple explanation:** Measure first, then simplify the model and DAX.

**Practical example:** Replacing a calculated column with a measure.

**Follow-up questions:**
- What is VertiPaq?
- What are aggregation tables?

**Common mistakes:** Guessing without measuring.

## Power BI Q11. How do you design a good dashboard?
**Difficulty:** Medium

**Ideal answer:** Know the audience and decisions; KPIs top-left; trend then breakdown; limited colours; clear titles; slicers; drill-through for detail; test numbers against source.

**Simple explanation:** Answer the key question in 10 seconds.

**Practical example:** Sales exec page with 5 cards, trend and region bar.

**Follow-up questions:**
- Which visual for part-to-whole?
- How do you handle mobile?

**Common mistakes:** Too many visuals.

## Power BI Q12. What is a date table and why is it required?
**Difficulty:** Medium

**Ideal answer:** A continuous one-row-per-day table marked as the date table and related to fact dates; required for time-intelligence functions.

**Simple explanation:** A calendar the model can use for time logic.

**Practical example:** dim_date 2023-2025.

**Follow-up questions:**
- CALENDAR vs CALENDARAUTO?
- How do you sort month names?

**Common mistakes:** Relying on auto date/time.

## Power BI Q13. What are Import-mode refresh options and what is a gateway?
**Difficulty:** Medium

**Ideal answer:** Scheduled refresh in the Service (up to 8x/day on Pro), incremental refresh for large tables; an on-premises data gateway lets the Service reach local/on-prem sources.

**Simple explanation:** The gateway is the bridge to local data.

**Practical example:** Daily 6 a.m. refresh from PostgreSQL through a gateway.

**Follow-up questions:**
- Personal vs standard gateway?
- Why do refreshes fail?

**Common mistakes:** Expired credentials.

## Power BI Q14. SUM vs SUMX?
**Difficulty:** Hard

**Ideal answer:** SUM aggregates a single column; SUMX is an iterator that evaluates an expression for each row of a table and sums the results, e.g., quantity x price.

**Simple explanation:** Row-by-row maths then add.

**Practical example:** SUMX(fact_sales, fact_sales[quantity] * fact_sales[unit_price]).

**Follow-up questions:**
- Performance considerations?
- AVERAGEX example?

**Common mistakes:** Using SUM on an expression.
