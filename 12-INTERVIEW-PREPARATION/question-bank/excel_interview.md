# Excel Interview Questions (15)

For each question: difficulty, ideal answer, simple explanation, practical example, follow-ups, common mistakes. Practise answering OUT LOUD first. Code results were produced by running the code on the practice data.

## Excel Q1. What is the difference between COUNT, COUNTA and COUNTBLANK?
**Difficulty:** Easy

**Ideal answer:** COUNT counts numeric cells, COUNTA counts non-empty cells of any type, COUNTBLANK counts empty cells.

**Simple explanation:** Numbers only, anything filled, or empty.

**Practical example:** In a column with 100 rows where 90 hold names and 10 are empty, COUNTA = 90, COUNTBLANK = 10, COUNT = 0 (names are text).

**Follow-up questions:**
- Which would you use to count responses in a survey?
- What does COUNTIF add?

**Common mistakes:** Using COUNT on text columns.

## Excel Q2. Explain relative, absolute and mixed cell references.
**Difficulty:** Easy

**Ideal answer:** Relative (A1) adjusts when copied; absolute ($A$1) never changes; mixed ($A1 or A$1) locks only the column or row. F4 toggles.

**Simple explanation:** Dollar signs freeze the part that follows.

**Practical example:** A tax-rate cell $F$1 stays fixed while =B2*$F$1 is copied down.

**Follow-up questions:**
- When do you need a mixed reference?
- How do you toggle quickly?

**Common mistakes:** Forgetting $ in a lookup range so it drifts.

## Excel Q3. VLOOKUP vs INDEX-MATCH vs XLOOKUP: which do you prefer and why?
**Difficulty:** Medium

**Ideal answer:** XLOOKUP when available: any direction, exact match default, not-found argument. INDEX-MATCH for compatibility; it looks left and does not break when columns are inserted. VLOOKUP only looks right and uses a fragile column number.

**Simple explanation:** XLOOKUP is the modern, safest option.

**Practical example:** =XLOOKUP(A2, HR!A:A, HR!E:E, "Not found") returns the department for an employee id.

**Follow-up questions:**
- How do you handle duplicates in the key?
- What if the key types differ?

**Common mistakes:** Omitting FALSE in VLOOKUP.

## Excel Q4. How do you sum sales for a region and a date range?
**Difficulty:** Medium

**Ideal answer:** SUMIFS(sales, region, "North", date, ">="&start, date, "<="&end). Dates go in with the operator joined by &.

**Simple explanation:** Add the amounts only for rows meeting all conditions.

**Practical example:** =SUMIFS(Data!O:O, Data!D:D, "North", Data!B:B, ">="&DATE(2025,1,1), Data!B:B, "<="&DATE(2025,3,31))

**Follow-up questions:**
- How would you do OR logic?
- How would you do the same in a pivot table?

**Common mistakes:** Using SUMIF with two conditions.

## Excel Q5. What is a pivot table and when do you use it?
**Difficulty:** Medium

**Ideal answer:** A tool that summarises a table by dragging fields into Rows, Columns, Values and Filters. Use it for fast aggregation and exploration; build on an Excel Table and refresh when data changes.

**Simple explanation:** A drag-and-drop summary of big tables.

**Practical example:** Revenue by region x category with a slicer for channel, built in a minute.

**Follow-up questions:**
- How do you add a calculated field?
- How do you group dates by month?

**Common mistakes:** Not refreshing; summing ratios.

## Excel Q6. How do you remove duplicates and how do you find them first?
**Difficulty:** Medium

**Ideal answer:** Find with COUNTIF > 1 or conditional formatting duplicate values; remove with Data > Remove Duplicates on the right key columns, ideally in a copy or Power Query so it is repeatable.

**Simple explanation:** Flag first, delete second, document counts.

**Practical example:** Remove duplicates on order_id + product removed 55 rows from a messy export.

**Follow-up questions:**
- What if names differ only by case or spaces?
- How would you automate it?

**Common mistakes:** Deleting without checking which columns define a duplicate.

## Excel Q7. Explain how you would clean a messy dataset in Excel.
**Difficulty:** Hard

**Ideal answer:** Keep raw; profile; use TRIM/CLEAN/PROPER, Text to Columns, SUBSTITUTE, VALUE, DATEVALUE, Remove Duplicates, data validation; better, record steps in Power Query so they refresh; log counts.

**Simple explanation:** Repeatable steps with a log.

**Practical example:** Text prices 'Rs. 1,299' converted with SUBSTITUTE and VALUE, dates in 3 formats parsed in Power Query.

**Follow-up questions:**
- Why Power Query over formulas?
- How do you validate afterwards?

**Common mistakes:** Editing the raw data directly.

## Excel Q8. How do you build an Excel dashboard?
**Difficulty:** Hard

**Ideal answer:** Define KPIs/questions; clean data into a Table; build pivot tables or SUMIFS summary tables; KPI cards; charts; slicers/timeline; consistent formatting; test numbers against source; document.

**Simple explanation:** Questions first, then KPIs, then visuals.

**Practical example:** The sales dashboard: 5 KPI cards, monthly line, region bar, category pie, channel bar.

**Follow-up questions:**
- How do you connect slicers to several pivots?
- How do you keep it refreshable?

**Common mistakes:** Too many visuals; hard-coded numbers.

## Excel Q9. What is the difference between IF, IFS and nested IF?
**Difficulty:** Medium

**Ideal answer:** IF handles one condition; nested IF chains IFs (hard to read); IFS lists condition/value pairs and a TRUE default. Order matters from most to least restrictive.

**Simple explanation:** IFS is a tidy version of nested IFs.

**Practical example:** =IFS(J2>=150000,"A",J2>=80000,"B",TRUE,"C")

**Follow-up questions:**
- What if two conditions overlap?
- Alternative with lookup tables?

**Common mistakes:** Overlapping ranges in wrong order.

## Excel Q10. How do you find the top 5 values and their names?
**Difficulty:** Medium

**Ideal answer:** LARGE(range,k) with INDEX/MATCH for names (ties need care); or sort/filter; or dynamic arrays: TAKE(SORTBY(...),5); or a pivot with a Top 10 filter.

**Simple explanation:** Rank them, then fetch the matching label.

**Practical example:** =INDEX(names, MATCH(LARGE(sales,1), sales, 0))

**Follow-up questions:**
- How do you handle ties?
- How would you do it in SQL?

**Common mistakes:** Using MAX repeatedly.

## Excel Q11. What are dynamic arrays? Give examples.
**Difficulty:** Hard

**Ideal answer:** Formulas that return several values spilling into neighbouring cells (Excel 365/2021): UNIQUE, FILTER, SORT, SEQUENCE; reference with #; LET names intermediate values.

**Simple explanation:** One formula, many results.

**Practical example:** =SORT(UNIQUE(Data!D2:D5001)) lists the regions.

**Follow-up questions:**
- What does #SPILL! mean?
- What if the user has Excel 2016?

**Common mistakes:** Typing in the spill range.

## Excel Q12. How do you calculate working days or tenure between dates?
**Difficulty:** Medium

**Ideal answer:** NETWORKDAYS(start,end,holidays) for working days; DATEDIF(start,end,"Y") for whole years; YEARFRAC for fractional years; use a fixed as-of date instead of TODAY for reproducible reports.

**Simple explanation:** Count only weekdays or complete years.

**Practical example:** =DATEDIF(hire_date, DATE(2025,12,31), "Y")

**Follow-up questions:**
- Why avoid TODAY() in a report?
- How to exclude holidays?

**Common mistakes:** Subtracting dates and misformatting the result.

## Excel Q13. What is data validation and conditional formatting used for?
**Difficulty:** Medium

**Ideal answer:** Data validation restricts entries (drop-down lists, ranges); conditional formatting highlights values by rule (duplicates, thresholds, data bars).

**Simple explanation:** Prevent bad input; make patterns visible.

**Practical example:** A status column limited to Active/Left; red fill when attrition > 20%.

**Follow-up questions:**
- How do you make a dependent drop-down?
- How do you apply a formula rule?

**Common mistakes:** Applying rules to entire columns slowing the file.

## Excel Q14. A VLOOKUP returns #N/A for values that look identical. What do you check?
**Difficulty:** Hard

**Ideal answer:** Hidden spaces (TRIM), text vs number types, non-printing characters (CLEAN), case does not matter, approximate match, wrong column, table range not locked.

**Simple explanation:** The two keys are not truly equal.

**Practical example:** ID '101 ' (with a space) vs 101; fix with =VALUE(TRIM(A2)).

**Follow-up questions:**
- How do you detect type mismatch?
- Use ISNUMBER/ISTEXT.

**Common mistakes:** Assuming the data is clean.

## Excel Q15. How do you make a monthly report refresh automatically?
**Difficulty:** Medium

**Ideal answer:** Load data with Power Query from the file/folder/database; build pivots/charts on the query output; Refresh All; optionally schedule with Power Automate or Office Scripts.

**Simple explanation:** Record cleaning steps once, then click refresh.

**Practical example:** A query appends each month's CSV from a folder.

**Follow-up questions:**
- Difference between merge and append?
- What if column names change?

**Common mistakes:** Manual copy-paste each month.
