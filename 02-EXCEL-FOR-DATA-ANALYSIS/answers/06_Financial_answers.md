# Financial (monthly P&L) dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. Total revenue 2023-2025?**

- Formula: `=SUM(Data!$C$2:$C$145)`
- Expected result: **618400285**
- Why it works: SUM.
- Common mistake: -

**Q2. Total COGS?**

- Formula: `=SUM(Data!$D$2:$D$145)`
- Expected result: **410688820**
- Why it works: SUM.
- Common mistake: -

**Q3. Total gross profit?**

- Formula: `=SUM(Data!$J$2:$J$145)`
- Expected result: **207711465**
- Why it works: SUM of the gross_profit column.
- Common mistake: -

**Q4. Total operating profit?**

- Formula: `=SUM(Data!$K$2:$K$145)`
- Expected result: **67015288**
- Why it works: SUM.
- Common mistake: -

**Q5. Total marketing spend?**

- Formula: `=SUM(Data!$E$2:$E$145)`
- Expected result: **43201447**
- Why it works: SUM.
- Common mistake: -

**Q6. Overall gross margin %?**

- Formula: `=SUM(Data!$J$2:$J$145)/SUM(Data!$C$2:$C$145)`
- Expected result: **0.3359**
- Why it works: Ratio of totals.
- Common mistake: -

**Q7. Overall operating margin %?**

- Formula: `=SUM(Data!$K$2:$K$145)/SUM(Data!$C$2:$C$145)`
- Expected result: **0.1084**
- Why it works: Ratio of totals.
- Common mistake: -

**Q8. Total revenue of E-commerce?**

- Formula: `=SUMIF(Data!$B$2:$B$145,"E-commerce",Data!$C$2:$C$145)`
- Expected result: **206499532**
- Why it works: SUMIF.
- Common mistake: -

**Q9. How many rows (months x units)?**

- Formula: `=COUNTA(Data!$B$2:$B$145)`
- Expected result: **144**
- Why it works: COUNTA.
- Common mistake: -

**Q10. Total budgeted revenue?**

- Formula: `=SUM(Data!$I$2:$I$145)`
- Expected result: **630810557**
- Why it works: SUM.
- Common mistake: -

**Q21. Total salaries cost?**

- Formula: `=SUM(Data!$F$2:$F$145)`
- Expected result: **55507320**
- Why it works: SUM.
- Common mistake: -

**Q22. Total rent cost?**

- Formula: `=SUM(Data!$G$2:$G$145)`
- Expected result: **23580000**
- Why it works: SUM.
- Common mistake: -


## Intermediate

**Q11. Revenue in 2025?**

- Formula: `=SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$C$2:$C$145)`
- Expected result: **239254721**
- Why it works: YEAR in SUMPRODUCT.
- Common mistake: -

**Q12. Revenue growth 2025 vs 2024 (%)?**

- Formula: `=SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$C$2:$C$145)/SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2024)*Data!$C$2:$C$145)-1`
- Expected result: **0.1703**
- Why it works: (New / old) - 1.
- Common mistake: Dividing by new instead of old.

**Q13. Budget variance (actual - budget) in revenue?**

- Formula: `=SUM(Data!$C$2:$C$145)-SUM(Data!$I$2:$I$145)`
- Expected result: **-12410272**
- Why it works: Positive = beat the budget.
- Common mistake: -

**Q14. Budget attainment % (actual / budget)?**

- Formula: `=SUM(Data!$C$2:$C$145)/SUM(Data!$I$2:$I$145)`
- Expected result: **0.9803**
- Why it works: Ratio.
- Common mistake: -

**Q15. Operating margin % of B2B Sales?**

- Formula: `=SUMIF(Data!$B$2:$B$145,"B2B Sales",Data!$K$2:$K$145)/SUMIF(Data!$B$2:$B$145,"B2B Sales",Data!$C$2:$C$145)`
- Expected result: **0.0829**
- Why it works: SUMIF ratio.
- Common mistake: -

**Q16. Gross margin % of Marketplace?**

- Formula: `=SUMIF(Data!$B$2:$B$145,"Marketplace",Data!$J$2:$J$145)/SUMIF(Data!$B$2:$B$145,"Marketplace",Data!$C$2:$C$145)`
- Expected result: **0.2589**
- Why it works: -
- Common mistake: -

**Q17. Marketing spend as % of revenue?**

- Formula: `=SUM(Data!$E$2:$E$145)/SUM(Data!$C$2:$C$145)`
- Expected result: **0.0699**
- Why it works: Ratio.
- Common mistake: -

**Q18. Total opex (marketing + salaries + rent + other)?**

- Formula: `=SUM(Data!$E$2:$E$145)+SUM(Data!$F$2:$F$145)+SUM(Data!$G$2:$G$145)+SUM(Data!$H$2:$H$145)`
- Expected result: **140696177**
- Why it works: Add four cost columns.
- Common mistake: -

**Q19. Revenue in December 2025 (all units)?**

- Formula: `=SUMIFS(Data!$C$2:$C$145,Data!$A$2:$A$145,DATE(2025,12,1))`
- Expected result: **25251473**
- Why it works: Months are stored as first-of-month dates.
- Common mistake: -

**Q20. How many unit-months missed the revenue budget?**

- Formula: `=SUMPRODUCT((Data!$C$2:$C$145<Data!$I$2:$I$145)*1)`
- Expected result: **106**
- Why it works: (...)*1 turns TRUE/FALSE into 1/0 (double minus -- also works in Excel).
- Common mistake: -


## Advanced

**Q23. Which business unit has the highest operating margin? (array with Lists)**

- Formula: `=INDEX(Lists!$A$2:$A$5,MATCH(MAX(SUMIF(Data!$B$2:$B$145,Lists!$A$2:$A$5,Data!$K$2:$K$145)/SUMIF(Data!$B$2:$B$145,Lists!$A$2:$A$5,Data!$C$2:$C$145)),SUMIF(Data!$B$2:$B$145,Lists!$A$2:$A$5,Data!$K$2:$K$145)/SUMIF(Data!$B$2:$B$145,Lists!$A$2:$A$5,Data!$C$2:$C$145),0))`
- Expected result: **Retail Stores**
- Why it works: Ratios for all four units, then max.
- Common mistake: -

**Q24. Best month (date) by total revenue (array with helper Lists months)?**

- Formula: `=INDEX(Lists!$C$2:$C$37,MATCH(MAX(SUMIF(Data!$A$2:$A$145,Lists!$C$2:$C$37,Data!$C$2:$C$145)),SUMIF(Data!$A$2:$A$145,Lists!$C$2:$C$37,Data!$C$2:$C$145),0))`
- Expected result: **2025-11-01**
- Why it works: Lists!C2:C37 holds the 36 month-start dates.
- Common mistake: Format the result cell as a date.

**Q25. CAGR of revenue from 2023 to 2025 (2 years)?**

- Formula: `=(SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$C$2:$C$145)/SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2023)*Data!$C$2:$C$145))^(1/2)-1`
- Expected result: **0.1702**
- Why it works: CAGR = (End/Start)^(1/years) - 1.
- Common mistake: Using 3 for 2023-2025 (that is 3 calendar years but 2 growth periods).

**Q26. Rent as % of revenue for Retail Stores?**

- Formula: `=SUMIF(Data!$B$2:$B$145,"Retail Stores",Data!$G$2:$G$145)/SUMIF(Data!$B$2:$B$145,"Retail Stores",Data!$C$2:$C$145)`
- Expected result: **0.0422**
- Why it works: Fixed-cost intensity.
- Common mistake: -

**Q27. Break-even revenue for 2025 given total 2025 fixed costs (salaries+rent) and 2025 gross margin %?**

- Formula: `=(SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$F$2:$F$145)+SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$G$2:$G$145))/(SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$J$2:$J$145)/SUMPRODUCT((YEAR(Data!$A$2:$A$145)=2025)*Data!$C$2:$C$145))`
- Expected result: **81,122,466.2595**
- Why it works: Break-even revenue = fixed costs / gross margin %.
- Common mistake: Forgetting that marketing and other opex are semi-variable.

**Q28. Standard deviation of monthly revenue for Retail Stores?**

- Formula: `=STDEV.S(IF(Data!$B$2:$B$145="Retail Stores",Data!$C$2:$C$145))`
- Expected result: **1,137,835.8211**
- Why it works: Array formula.
- Common mistake: -

**Q29. Correlation between marketing spend and revenue?**

- Formula: `=CORREL(Data!$E$2:$E$145,Data!$C$2:$C$145)`
- Expected result: **0.9181**
- Why it works: Both grow with revenue, so correlation is high but not causal.
- Common mistake: -

**Q30. Q4 2025 operating profit?**

- Formula: `=SUMIFS(Data!$K$2:$K$145,Data!$A$2:$A$145,">="&DATE(2025,10,1),Data!$A$2:$A$145,"<="&DATE(2025,12,1))`
- Expected result: **10982636**
- Why it works: Months are 1st-of-month dates, so <= DATE(2025,12,1) includes December.
- Common mistake: Using DATE(2025,12,31) works too.

**Q31. Average monthly gross margin % across all rows (simple average of ratios)?**

- Formula: `=SUMPRODUCT(Data!$J$2:$J$145/Data!$C$2:$C$145)/COUNTA(Data!$C$2:$C$145)`
- Expected result: **0.3211**
- Why it works: Row-by-row ratio then average (differs slightly from ratio of totals).
- Common mistake: Know which one the business uses.
