# Retail store dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. Total revenue across all stores and categories?**

- Formula: `=SUM(Data!$F$2:$F$7301)`
- Expected result: **268,082,893.08**
- Why it works: SUM.
- Common mistake: -

**Q2. Total units sold?**

- Formula: `=SUM(Data!$E$2:$E$7301)`
- Expected result: **446209**
- Why it works: SUM.
- Common mistake: -

**Q3. Total cost of goods sold?**

- Formula: `=SUM(Data!$G$2:$G$7301)`
- Expected result: **200,935,329.78**
- Why it works: SUM.
- Common mistake: -

**Q4. Total gross profit (revenue - COGS)?**

- Formula: `=SUM(Data!$F$2:$F$7301)-SUM(Data!$G$2:$G$7301)`
- Expected result: **67,147,563.3**
- Why it works: Subtract totals.
- Common mistake: -

**Q5. Gross margin %?**

- Formula: `=(SUM(Data!$F$2:$F$7301)-SUM(Data!$G$2:$G$7301))/SUM(Data!$F$2:$F$7301)`
- Expected result: **0.2505**
- Why it works: Gross profit / revenue.
- Common mistake: -

**Q6. How many rows are there?**

- Formula: `=COUNTA(Data!$B$2:$B$7301)`
- Expected result: **7300**
- Why it works: COUNTA.
- Common mistake: -

**Q7. Revenue of the Electronics category?**

- Formula: `=SUMIF(Data!$C$2:$C$7301,"Electronics",Data!$F$2:$F$7301)`
- Expected result: **72,859,700.94**
- Why it works: SUMIF.
- Common mistake: -

**Q8. Revenue of store 'S01 Mumbai Andheri'?**

- Formula: `=SUMIF(Data!$B$2:$B$7301,"S01 Mumbai Andheri",Data!$F$2:$F$7301)`
- Expected result: **74,780,625.72**
- Why it works: SUMIF by store.
- Common mistake: -

**Q9. Highest daily category revenue in any row?**

- Formula: `=MAX(Data!$F$2:$F$7301)`
- Expected result: **129,905.84**
- Why it works: MAX.
- Common mistake: -

**Q10. Revenue on Saturdays?**

- Formula: `=SUMIF(Data!$H$2:$H$7301,"Saturday",Data!$F$2:$F$7301)`
- Expected result: **43,104,644.02**
- Why it works: SUMIF by day name.
- Common mistake: -

**Q21. Revenue of the Beauty category?**

- Formula: `=SUMIF(Data!$C$2:$C$7301,"Beauty",Data!$F$2:$F$7301)`
- Expected result: **29,934,320.83**
- Why it works: SUMIF.
- Common mistake: -

**Q22. Average units sold per row?**

- Formula: `=AVERAGE(Data!$E$2:$E$7301)`
- Expected result: **61.1245**
- Why it works: AVERAGE.
- Common mistake: -


## Intermediate

**Q11. Weekend revenue (Saturday + Sunday)?**

- Formula: `=SUMIF(Data!$H$2:$H$7301,"Saturday",Data!$F$2:$F$7301)+SUMIF(Data!$H$2:$H$7301,"Sunday",Data!$F$2:$F$7301)`
- Expected result: **86,299,623.36**
- Why it works: OR logic by adding SUMIFs.
- Common mistake: -

**Q12. Gross margin % of the Apparel category?**

- Formula: `=(SUMIF(Data!$C$2:$C$7301,"Apparel",Data!$F$2:$F$7301)-SUMIF(Data!$C$2:$C$7301,"Apparel",Data!$G$2:$G$7301))/SUMIF(Data!$C$2:$C$7301,"Apparel",Data!$F$2:$F$7301)`
- Expected result: **0.38**
- Why it works: Margin per category from conditional sums.
- Common mistake: Averaging daily margins.

**Q13. Revenue in March 2025?**

- Formula: `=SUMIFS(Data!$F$2:$F$7301,Data!$A$2:$A$7301,">="&DATE(2025,3,1),Data!$A$2:$A$7301,"<="&EOMONTH(DATE(2025,3,1),0))`
- Expected result: **19,983,945.24**
- Why it works: EOMONTH for month end.
- Common mistake: -

**Q14. Average footfall per store-day (footfall repeats on 5 category rows; use Grocery rows only)?**

- Formula: `=AVERAGEIFS(Data!$D$2:$D$7301,Data!$C$2:$C$7301,"Grocery")`
- Expected result: **518.1938**
- Why it works: Footfall is stored once per category row; filtering one category counts each store-day once.
- Common mistake: Averaging all rows weights nothing wrongly here but SUMming footfall multiplies visitors by 5.

**Q15. Total visitors (footfall counted once per store-day)?**

- Formula: `=SUMIFS(Data!$D$2:$D$7301,Data!$C$2:$C$7301,"Grocery")`
- Expected result: **756563**
- Why it works: Same trick with SUMIFS.
- Common mistake: Plain SUM overstates visitors 5x.

**Q16. Revenue per visitor (all revenue / total visitors)?**

- Formula: `=SUM(Data!$F$2:$F$7301)/SUMIFS(Data!$D$2:$D$7301,Data!$C$2:$C$7301,"Grocery")`
- Expected result: **354.3431**
- Why it works: Ratio of two totals; denominator needs the de-duplicated footfall.
- Common mistake: -

**Q17. Electronics revenue on weekdays only (Mon-Fri)?**

- Formula: `=SUMIFS(Data!$F$2:$F$7301,Data!$C$2:$C$7301,"Electronics",Data!$H$2:$H$7301,"<>Saturday",Data!$H$2:$H$7301,"<>Sunday")`
- Expected result: **49,340,892.98**
- Why it works: <> means not equal.
- Common mistake: -

**Q18. Number of rows with zero units sold?**

- Formula: `=COUNTIF(Data!$E$2:$E$7301,0)`
- Expected result: **4**
- Why it works: COUNTIF.
- Common mistake: -

**Q19. Average units per row for Grocery?**

- Formula: `=AVERAGEIF(Data!$C$2:$C$7301,"Grocery",Data!$E$2:$E$7301)`
- Expected result: **156.9582**
- Why it works: AVERAGEIF.
- Common mistake: -

**Q20. Average revenue per unit (ARPU-like)?**

- Formula: `=SUM(Data!$F$2:$F$7301)/SUM(Data!$E$2:$E$7301)`
- Expected result: **600.8012**
- Why it works: Total revenue / total units.
- Common mistake: -


## Advanced

**Q23. Which store has the highest revenue? (array)**

- Formula: `=INDEX(Data!$B$2:$B$7301,MATCH(MAX(SUMIF(Data!$B$2:$B$7301,Data!$B$2:$B$7301,Data!$F$2:$F$7301)),SUMIF(Data!$B$2:$B$7301,Data!$B$2:$B$7301,Data!$F$2:$F$7301),0))`
- Expected result: **S01 Mumbai Andheri**
- Why it works: Max of per-store totals.
- Common mistake: -

**Q24. Which category has the best gross margin %? (use Lists, array)**

- Formula: `=INDEX(Lists!$A$2:$A$6,MATCH(MAX((SUMIF(Data!$C$2:$C$7301,Lists!$A$2:$A$6,Data!$F$2:$F$7301)-SUMIF(Data!$C$2:$C$7301,Lists!$A$2:$A$6,Data!$G$2:$G$7301))/SUMIF(Data!$C$2:$C$7301,Lists!$A$2:$A$6,Data!$F$2:$F$7301)),(SUMIF(Data!$C$2:$C$7301,Lists!$A$2:$A$6,Data!$F$2:$F$7301)-SUMIF(Data!$C$2:$C$7301,Lists!$A$2:$A$6,Data!$G$2:$G$7301))/SUMIF(Data!$C$2:$C$7301,Lists!$A$2:$A$6,Data!$F$2:$F$7301),0))`
- Expected result: **Beauty**
- Why it works: Lists!A2:A6 has category names; compute margin for all five at once.
- Common mistake: -

**Q25. Weekend uplift: average weekend revenue per row vs weekday (ratio)?**

- Formula: `=(SUMIF(Data!$H$2:$H$7301,"Saturday",Data!$F$2:$F$7301)+SUMIF(Data!$H$2:$H$7301,"Sunday",Data!$F$2:$F$7301))/(COUNTIF(Data!$H$2:$H$7301,"Saturday")+COUNTIF(Data!$H$2:$H$7301,"Sunday"))/((SUM(Data!$F$2:$F$7301)-SUMIF(Data!$H$2:$H$7301,"Saturday",Data!$F$2:$F$7301)-SUMIF(Data!$H$2:$H$7301,"Sunday",Data!$F$2:$F$7301))/(COUNTA(Data!$H$2:$H$7301)-COUNTIF(Data!$H$2:$H$7301,"Saturday")-COUNTIF(Data!$H$2:$H$7301,"Sunday")))`
- Expected result: **1.1914**
- Why it works: Average per row weekend / average per row weekday; >1 means weekends are busier.
- Common mistake: Comparing totals (2 weekend days vs 5 weekdays) instead of per-row averages.

**Q26. Conversion proxy: units sold per visitor for Grocery?**

- Formula: `=SUMIF(Data!$C$2:$C$7301,"Grocery",Data!$E$2:$E$7301)/SUMIFS(Data!$D$2:$D$7301,Data!$C$2:$C$7301,"Grocery")`
- Expected result: **0.3029**
- Why it works: Units / visitors.
- Common mistake: -

**Q27. Standard deviation of daily Grocery revenue?**

- Formula: `=STDEV.S(IF(Data!$C$2:$C$7301="Grocery",Data!$F$2:$F$7301))`
- Expected result: **14,801.9726**
- Why it works: Array formula limited to Grocery.
- Common mistake: -

**Q28. Total COGS as % of revenue for store S01 (starts with 'S01')?**

- Formula: `=SUMIF(Data!$B$2:$B$7301,"S01*",Data!$G$2:$G$7301)/SUMIF(Data!$B$2:$B$7301,"S01*",Data!$F$2:$F$7301)`
- Expected result: **0.7493**
- Why it works: Wildcard to match store code.
- Common mistake: -

**Q29. Highest single-day footfall?**

- Formula: `=MAX(Data!$D$2:$D$7301)`
- Expected result: **904**
- Why it works: MAX.
- Common mistake: -

**Q30. Revenue in the busiest month (array: compare 12 months)?**

- Formula: `=MAX(SUMIF(Data!$I$2:$I$7301,{1,2,3,4,5,6,7,8,9,10,11,12},Data!$F$2:$F$7301))`
- Expected result: **28,248,964.16**
- Why it works: Needs helper column month_num (provided in the workbook: =MONTH(date)).
- Common mistake: -
