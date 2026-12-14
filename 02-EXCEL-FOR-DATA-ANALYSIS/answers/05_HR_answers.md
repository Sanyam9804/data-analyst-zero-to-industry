# HR attrition dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. How many employees are in the dataset?**

- Formula: `=COUNTA(Data!$A$2:$A$1501)`
- Expected result: **1500**
- Why it works: COUNTA.
- Common mistake: -

**Q2. How many employees left (attrition = Yes)?**

- Formula: `=COUNTIF(Data!$O$2:$O$1501,"Yes")`
- Expected result: **297**
- Why it works: COUNTIF.
- Common mistake: -

**Q3. Attrition rate?**

- Formula: `=COUNTIF(Data!$O$2:$O$1501,"Yes")/COUNTA(Data!$O$2:$O$1501)`
- Expected result: **0.198**
- Why it works: Left / total.
- Common mistake: -

**Q4. Average monthly income?**

- Formula: `=AVERAGE(Data!$J$2:$J$1501)`
- Expected result: **40,415.3333**
- Why it works: AVERAGE.
- Common mistake: -

**Q5. Average age?**

- Formula: `=AVERAGE(Data!$B$2:$B$1501)`
- Expected result: **36.3167**
- Why it works: AVERAGE.
- Common mistake: -

**Q6. Maximum years at company?**

- Formula: `=MAX(Data!$I$2:$I$1501)`
- Expected result: **27.2**
- Why it works: MAX.
- Common mistake: -

**Q7. How many employees work overtime?**

- Formula: `=COUNTIF(Data!$K$2:$K$1501,"Yes")`
- Expected result: **425**
- Why it works: COUNTIF.
- Common mistake: -

**Q8. Female employees?**

- Formula: `=COUNTIF(Data!$C$2:$C$1501,"Female")`
- Expected result: **656**
- Why it works: COUNTIF.
- Common mistake: -

**Q9. Employees in the Sales department?**

- Formula: `=COUNTIF(Data!$F$2:$F$1501,"Sales")`
- Expected result: **398**
- Why it works: COUNTIF.
- Common mistake: -

**Q10. Median monthly income?**

- Formula: `=MEDIAN(Data!$J$2:$J$1501)`
- Expected result: **35,550**
- Why it works: MEDIAN.
- Common mistake: -


## Intermediate

**Q11. Attrition rate among overtime workers?**

- Formula: `=COUNTIFS(Data!$K$2:$K$1501,"Yes",Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$K$2:$K$1501,"Yes")`
- Expected result: **0.3176**
- Why it works: Leavers within the overtime group / group size.
- Common mistake: Dividing by total employees.

**Q12. Attrition rate among NON-overtime workers?**

- Formula: `=COUNTIFS(Data!$K$2:$K$1501,"No",Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$K$2:$K$1501,"No")`
- Expected result: **0.1507**
- Why it works: Compare with the previous answer: overtime is a risk indicator.
- Common mistake: Concluding overtime *causes* attrition without further analysis.

**Q13. Attrition rate in the Sales department?**

- Formula: `=COUNTIFS(Data!$F$2:$F$1501,"Sales",Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$F$2:$F$1501,"Sales")`
- Expected result: **0.1382**
- Why it works: Department-level rate.
- Common mistake: -

**Q14. Average income of employees who left?**

- Formula: `=AVERAGEIF(Data!$O$2:$O$1501,"Yes",Data!$J$2:$J$1501)`
- Expected result: **31,780.8081**
- Why it works: AVERAGEIF.
- Common mistake: -

**Q15. Average income of employees who stayed?**

- Formula: `=AVERAGEIF(Data!$O$2:$O$1501,"No",Data!$J$2:$J$1501)`
- Expected result: **42,547.049**
- Why it works: AVERAGEIF.
- Common mistake: -

**Q16. Average tenure of leavers?**

- Formula: `=AVERAGEIF(Data!$O$2:$O$1501,"Yes",Data!$I$2:$I$1501)`
- Expected result: **3.264**
- Why it works: AVERAGEIF.
- Common mistake: -

**Q17. Employees with job satisfaction 1 (lowest)?**

- Formula: `=COUNTIF(Data!$L$2:$L$1501,1)`
- Expected result: **307**
- Why it works: COUNTIF.
- Common mistake: -

**Q18. Attrition rate among satisfaction-1 employees?**

- Formula: `=COUNTIFS(Data!$L$2:$L$1501,1,Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$L$2:$L$1501,1)`
- Expected result: **0.2964**
- Why it works: Rate within a group.
- Common mistake: -

**Q19. Employees under 30?**

- Formula: `=COUNTIF(Data!$B$2:$B$1501,"<30")`
- Expected result: **308**
- Why it works: COUNTIF.
- Common mistake: -

**Q20. Attrition rate for employees aged under 30?**

- Formula: `=COUNTIFS(Data!$B$2:$B$1501,"<30",Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$B$2:$B$1501,"<30")`
- Expected result: **0.3019**
- Why it works: COUNTIFS / COUNTIF.
- Common mistake: -

**Q21. Share of female employees (%)?**

- Formula: `=COUNTIF(Data!$C$2:$C$1501,"Female")/COUNTA(Data!$C$2:$C$1501)`
- Expected result: **0.4373**
- Why it works: Part/whole.
- Common mistake: -


## Advanced

**Q22. Which department has the highest attrition rate? (array with Lists)**

- Formula: `=INDEX(Lists!$A$2:$A$7,MATCH(MAX(COUNTIFS(Data!$F$2:$F$1501,Lists!$A$2:$A$7,Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$F$2:$F$1501,Lists!$A$2:$A$7)),COUNTIFS(Data!$F$2:$F$1501,Lists!$A$2:$A$7,Data!$O$2:$O$1501,"Yes")/COUNTIF(Data!$F$2:$F$1501,Lists!$A$2:$A$7),0))`
- Expected result: **Operations**
- Why it works: Compute all six department rates at once and find the max.
- Common mistake: Picking the department with the most leavers instead of the highest *rate*.

**Q23. Income quartile 1 (25th percentile)?**

- Formula: `=QUARTILE.INC(Data!$J$2:$J$1501,1)`
- Expected result: **23,575**
- Why it works: QUARTILE.INC.
- Common mistake: -

**Q24. Interquartile range of income?**

- Formula: `=QUARTILE.INC(Data!$J$2:$J$1501,3)-QUARTILE.INC(Data!$J$2:$J$1501,1)`
- Expected result: **31,950**
- Why it works: Q3-Q1; used for outlier fences.
- Common mistake: -

**Q25. Upper outlier fence for income (Q3 + 1.5 IQR)?**

- Formula: `=QUARTILE.INC(Data!$J$2:$J$1501,3)+1.5*(QUARTILE.INC(Data!$J$2:$J$1501,3)-QUARTILE.INC(Data!$J$2:$J$1501,1))`
- Expected result: **103,450**
- Why it works: Tukey fence.
- Common mistake: -

**Q26. How many income outliers are above that fence?**

- Formula: `=COUNTIF(Data!$J$2:$J$1501,">"&(QUARTILE.INC(Data!$J$2:$J$1501,3)+1.5*(QUARTILE.INC(Data!$J$2:$J$1501,3)-QUARTILE.INC(Data!$J$2:$J$1501,1))))`
- Expected result: **5**
- Why it works: Combine fence and COUNTIF.
- Common mistake: -

**Q27. Correlation between income and years at company?**

- Formula: `=CORREL(Data!$J$2:$J$1501,Data!$I$2:$I$1501)`
- Expected result: **0.5252**
- Why it works: Expect strongly positive.
- Common mistake: -

**Q28. Average income gap Male minus Female?**

- Formula: `=AVERAGEIF(Data!$C$2:$C$1501,"Male",Data!$J$2:$J$1501)-AVERAGEIF(Data!$C$2:$C$1501,"Female",Data!$J$2:$J$1501)`
- Expected result: **1,638.4269**
- Why it works: Raw gap, not controlled for role/tenure.
- Common mistake: -

**Q29. Attrition rate for employees with overtime AND satisfaction <= 2?**

- Formula: `=COUNTIFS(Data!$K$2:$K$1501,"Yes",Data!$L$2:$L$1501,"<=2",Data!$O$2:$O$1501,"Yes")/COUNTIFS(Data!$K$2:$K$1501,"Yes",Data!$L$2:$L$1501,"<=2")`
- Expected result: **0.4064**
- Why it works: High-risk segment.
- Common mistake: -

**Q30. Hiring in 2020 (count)?**

- Formula: `=COUNTIFS(Data!$H$2:$H$1501,">="&DATE(2020,1,1),Data!$H$2:$H$1501,"<="&DATE(2020,12,31))`
- Expected result: **112**
- Why it works: Date range COUNTIFS.
- Common mistake: -
