# Employee dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. What is the total monthly salary bill?**

- Formula: `=SUM(Data!$J$2:$J$301)`
- Expected result: **17469500**
- Why it works: Add all salaries.
- Common mistake: Including employees who have left when the question is about current cost.

**Q2. How many employees are in the data?**

- Formula: `=COUNTA(Data!$A$2:$A$301)`
- Expected result: **300**
- Why it works: Count non-empty employee IDs.
- Common mistake: Counting names with COUNT (numbers only).

**Q3. What is the average salary?**

- Formula: `=AVERAGE(Data!$J$2:$J$301)`
- Expected result: **58,231.6667**
- Why it works: Mean of salary.
- Common mistake: Applying AVERAGE on a column containing text like 'N/A'.

**Q4. Highest salary?**

- Formula: `=MAX(Data!$J$2:$J$301)`
- Expected result: **186000**
- Why it works: MAX.
- Common mistake: -

**Q5. Lowest salary?**

- Formula: `=MIN(Data!$J$2:$J$301)`
- Expected result: **20000**
- Why it works: MIN.
- Common mistake: -

**Q6. How many employees are Active?**

- Formula: `=COUNTIF(Data!$K$2:$K$301,"Active")`
- Expected result: **271**
- Why it works: COUNTIF on status.
- Common mistake: Counting 'Active' with a typo such as 'Actve'.

**Q7. How many female employees?**

- Formula: `=COUNTIF(Data!$D$2:$D$301,"Female")`
- Expected result: **124**
- Why it works: COUNTIF on gender.
- Common mistake: -

**Q8. How many employees work in Sales?**

- Formula: `=COUNTIF(Data!$E$2:$E$301,"Sales")`
- Expected result: **60**
- Why it works: COUNTIF on department.
- Common mistake: -

**Q9. Total salary of the Engineering department?**

- Formula: `=SUMIF(Data!$E$2:$E$301,"Engineering",Data!$J$2:$J$301)`
- Expected result: **6421000**
- Why it works: SUMIF by department.
- Common mistake: -

**Q10. How many employees have NO termination date (blank)?**

- Formula: `=COUNTBLANK(Data!$L$2:$L$301)`
- Expected result: **271**
- Why it works: COUNTBLANK counts empty cells; equals the Active headcount.
- Common mistake: Cells containing a space look blank but are not counted.

**Q29. What is the median salary of all employees?**

- Formula: `=MEDIAN(Data!$J$2:$J$301)`
- Expected result: **47,500**
- Why it works: MEDIAN returns the middle value.
- Common mistake: Using AVERAGE for skewed salaries.

**Q30. How many employees have a performance rating of 5?**

- Formula: `=COUNTIF(Data!$M$2:$M$301,5)`
- Expected result: **37**
- Why it works: COUNTIF on a number.
- Common mistake: -


## Intermediate

**Q11. Average salary in Data & Analytics?**

- Formula: `=AVERAGEIF(Data!$E$2:$E$301,"Data & Analytics",Data!$J$2:$J$301)`
- Expected result: **81,535.7143**
- Why it works: AVERAGEIF.
- Common mistake: -

**Q12. Active female employees in Engineering?**

- Formula: `=COUNTIFS(Data!$K$2:$K$301,"Active",Data!$D$2:$D$301,"Female",Data!$E$2:$E$301,"Engineering")`
- Expected result: **28**
- Why it works: COUNTIFS needs all conditions true.
- Common mistake: Using COUNTIF with several conditions.

**Q13. Use VLOOKUP to get the salary of employee 150.**

- Formula: `=VLOOKUP(150,Data!$A$2:$N$301,10,FALSE)`
- Expected result: **105,000**
- Why it works: Lookup value, table (first column must be the ID), column number 10, FALSE = exact match.
- Common mistake: Omitting FALSE: approximate match can return another employee's salary.

**Q14. First name of the highest-paid employee (INDEX+MATCH)?**

- Formula: `=INDEX(Data!$B$2:$B$301,MATCH(MAX(Data!$J$2:$J$301),Data!$J$2:$J$301,0))`
- Expected result: **Varun**
- Why it works: MATCH finds the row of the maximum; INDEX returns that row's first name.
- Common mistake: Using VLOOKUP, which cannot look left of the lookup column.

**Q15. How many employees were hired in 2022?**

- Formula: `=COUNTIFS(Data!$I$2:$I$301,">="&DATE(2022,1,1),Data!$I$2:$I$301,"<="&DATE(2022,12,31))`
- Expected result: **28**
- Why it works: A date range needs two conditions on the same column.
- Common mistake: Using YEAR() directly in COUNTIFS (not allowed).

**Q16. How many employees earn more than 100,000?**

- Formula: `=COUNTIF(Data!$J$2:$J$301,">100000")`
- Expected result: **32**
- Why it works: Operator in quotes.
- Common mistake: -

**Q17. Total salary of employees with performance rating 4 or 5?**

- Formula: `=SUMIFS(Data!$J$2:$J$301,Data!$M$2:$M$301,">=4")`
- Expected result: **6996000**
- Why it works: SUMIFS with >= operator.
- Common mistake: -

**Q18. How many job titles start with 'Senior'?**

- Formula: `=COUNTIF(Data!$G$2:$G$301,"Senior*")`
- Expected result: **66**
- Why it works: Wildcard at the end.
- Common mistake: -

**Q19. Average salary gap: Male minus Female?**

- Formula: `=AVERAGEIF(Data!$D$2:$D$301,"Male",Data!$J$2:$J$301)-AVERAGEIF(Data!$D$2:$D$301,"Female",Data!$J$2:$J$301)`
- Expected result: **-732.313**
- Why it works: Subtract two conditional averages. A raw gap does not control for role or seniority.
- Common mistake: Concluding discrimination from an uncontrolled average gap.

**Q20. Attrition rate (Left / total)?**

- Formula: `=COUNTIF(Data!$K$2:$K$301,"Left")/COUNTA(Data!$A$2:$A$301)`
- Expected result: **0.0967**
- Why it works: Part / whole.
- Common mistake: Dividing by Active instead of total.


## Advanced

**Q21. Average tenure in years of ACTIVE employees as of 31-Dec-2025?**

- Formula: `=SUMPRODUCT((Data!$K$2:$K$301="Active")*(DATE(2025,12,31)-Data!$I$2:$I$301))/365.25/COUNTIF(Data!$K$2:$K$301,"Active")`
- Expected result: **5.0642**
- Why it works: Days since hire for Active rows, summed, divided by 365.25 and by the headcount.
- Common mistake: Using TODAY() makes the answer change every day; fix the as-of date.

**Q22. Median salary in Sales (array formula)?**

- Formula: `=MEDIAN(IF(Data!$E$2:$E$301="Sales",Data!$J$2:$J$301))`
- Expected result: **41,750**
- Why it works: IF returns salaries only for Sales; MEDIAN ignores FALSE. Array-enter (Ctrl+Shift+Enter) in older Excel.
- Common mistake: Forgetting array entry.

**Q23. Number of direct reports of employee 1?**

- Formula: `=COUNTIF(Data!$H$2:$H$301,1)`
- Expected result: **66**
- Why it works: Count how many rows list employee 1 as manager.
- Common mistake: -

**Q24. 75th percentile salary?**

- Formula: `=PERCENTILE.INC(Data!$J$2:$J$301,0.75)`
- Expected result: **76,500**
- Why it works: Third quartile.
- Common mistake: -

**Q25. Sum of the three highest salaries?**

- Formula: `=SUMPRODUCT(LARGE(Data!$J$2:$J$301,{1,2,3}))`
- Expected result: **532500**
- Why it works: LARGE with array constant.
- Common mistake: -

**Q26. How many employees were hired in the 24 months before 31-Dec-2025 (use EDATE)?**

- Formula: `=COUNTIF(Data!$I$2:$I$301,">="&EDATE(DATE(2025,12,31),-24))`
- Expected result: **59**
- Why it works: EDATE(date,-24) moves back exactly 24 months.
- Common mistake: Subtracting 730 days (ignores leap years/month lengths).

**Q27. Average tenure (years) of employees who LEFT?**

- Formula: `=SUMPRODUCT((Data!$K$2:$K$301="Left")*(Data!$L$2:$L$301-Data!$I$2:$I$301))/365.25/COUNTIF(Data!$K$2:$K$301,"Left")`
- Expected result: **2.2279**
- Why it works: Termination minus hire for Left rows only.
- Common mistake: Blank termination dates are treated as 0 for Active rows, so multiply by the Left flag.

**Q28. What is the salary rank (1 = highest) of employee 150?**

- Formula: `=RANK(VLOOKUP(150,Data!$A$2:$N$301,10,FALSE),Data!$J$2:$J$301,0)`
- Expected result: **29**
- Why it works: RANK of a value within the column; 0 = descending.
- Common mistake: Duplicate salaries share a rank.

**Q31. Number of employees paid above the average AND rated 5?**

- Formula: `=COUNTIFS(Data!$J$2:$J$301,">"&AVERAGE(Data!$J$2:$J$301),Data!$M$2:$M$301,5)`
- Expected result: **20**
- Why it works: Mix of calculated and fixed criteria.
- Common mistake: -
