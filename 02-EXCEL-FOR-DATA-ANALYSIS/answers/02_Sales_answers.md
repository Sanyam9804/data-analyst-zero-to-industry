# Sales dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. What is the total revenue?**

- Formula: `=SUM(Data!$O$2:$O$5001)`
- Expected result: **12,320,730**
- Why it works: SUM adds every number in the revenue column.
- Common mistake: Selecting the header cell too, or including a total row so numbers are counted twice.

**Q2. How many sales lines (rows) are there?**

- Formula: `=COUNTA(Data!$A$2:$A$5001)`
- Expected result: **5000**
- Why it works: COUNTA counts non-empty cells; the range starts at row 2 so the header is excluded.
- Common mistake: Using COUNT on a text column returns 0 because COUNT only counts numbers.

**Q3. What is the average revenue per sales line?**

- Formula: `=AVERAGE(Data!$O$2:$O$5001)`
- Expected result: **2,464.146**
- Why it works: AVERAGE = SUM / COUNT of numeric cells.
- Common mistake: Confusing 'per line' with 'per order' (one order has several lines).

**Q4. What is the largest single-line revenue?**

- Formula: `=MAX(Data!$O$2:$O$5001)`
- Expected result: **43,059**
- Why it works: MAX returns the largest number.
- Common mistake: Reading the answer off a sorted column but forgetting to un-sort afterwards.

**Q5. What is the smallest quantity sold on any line?**

- Formula: `=MIN(Data!$L$2:$L$5001)`
- Expected result: **1**
- Why it works: MIN returns the smallest number.
- Common mistake: None - but check the result is plausible (quantity should be >= 1).

**Q6. What is the total profit?**

- Formula: `=SUM(Data!$Q$2:$Q$5001)`
- Expected result: **2,820,562**
- Why it works: SUM of the profit column (profit = revenue - cost, already in the data).
- Common mistake: Recalculating profit from revenue minus total cost and double counting returns.

**Q7. How much revenue came from the North region?**

- Formula: `=SUMIF(Data!$D$2:$D$5001,"North",Data!$O$2:$O$5001)`
- Expected result: **3,151,191.4**
- Why it works: SUMIF(range, criteria, sum_range) adds revenue only where region = North.
- Common mistake: Mixing up the argument order (criteria range first, sum range last).

**Q8. How many sales lines are in the Electronics category?**

- Formula: `=COUNTIF(Data!$I$2:$I$5001,"Electronics")`
- Expected result: **1155**
- Why it works: COUNTIF counts the rows that match a condition.
- Common mistake: Typing 'electronics ' with a trailing space; text criteria are not case sensitive but spaces matter.

**Q9. How many total units were sold?**

- Formula: `=SUM(Data!$L$2:$L$5001)`
- Expected result: **6026**
- Why it works: Units = sum of quantity, not the number of rows.
- Common mistake: Using COUNT (which gives rows) instead of SUM.

**Q10. What is the overall profit margin (profit / revenue)?**

- Formula: `=SUM(Data!$Q$2:$Q$5001)/SUM(Data!$O$2:$O$5001)`
- Expected result: **0.2289**
- Why it works: Margin is a ratio of totals. Format the cell as %.
- Common mistake: Averaging row-level margins, which gives a different (wrong) number because rows have different sizes.


## Intermediate

**Q11. Revenue from West-region Electronics lines?**

- Formula: `=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,"West",Data!$I$2:$I$5001,"Electronics")`
- Expected result: **1,899,843.3**
- Why it works: SUMIFS puts the sum range first, then pairs of (range, criteria) that must ALL be true.
- Common mistake: Using SUMIF with two conditions - it only supports one.

**Q12. How many lines have a discount of 15% or more?**

- Formula: `=COUNTIF(Data!$N$2:$N$5001,">=15")`
- Expected result: **1209**
- Why it works: Operators go inside quotes: ">=15".
- Common mistake: Writing >=15 without quotes causes an error.

**Q13. Average revenue of Website-channel lines?**

- Formula: `=AVERAGEIF(Data!$G$2:$G$5001,"Website",Data!$O$2:$O$5001)`
- Expected result: **2,560.866**
- Why it works: AVERAGEIF averages only matching rows.
- Common mistake: Using AVERAGE on a filtered range - AVERAGE ignores filters; use SUBTOTAL if you filter.

**Q14. Total revenue in calendar year 2025?**

- Formula: `=SUMPRODUCT((YEAR(Data!$B$2:$B$5001)=2025)*Data!$O$2:$O$5001)`
- Expected result: **5,017,872.15**
- Why it works: YEAR() turns each date into its year; the TRUE/FALSE test becomes 1/0 and multiplies revenue.
- Common mistake: SUMIF cannot apply YEAR() to a range; use SUMPRODUCT or helper column.

**Q15. Revenue in Q4 2025 (1 Oct - 31 Dec 2025)?**

- Formula: `=SUMIFS(Data!$O$2:$O$5001,Data!$B$2:$B$5001,">="&DATE(2025,10,1),Data!$B$2:$B$5001,"<"&DATE(2026,1,1))`
- Expected result: **1,535,292.45**
- Why it works: Join the operator and the DATE() with &. Use < next-day to include the whole last day.
- Common mistake: Typing dates as text like "10/1/2025", which depends on regional settings.

**Q16. How many lines made a loss (profit < 0)?**

- Formula: `=COUNTIF(Data!$Q$2:$Q$5001,"<0")`
- Expected result: **134**
- Why it works: Loss-making lines are those with negative profit.
- Common mistake: Quoting only the number: COUNTIF(range, <0) errors.

**Q17. Electronics share of total revenue (%)?**

- Formula: `=SUMIF(Data!$I$2:$I$5001,"Electronics",Data!$O$2:$O$5001)/SUM(Data!$O$2:$O$5001)`
- Expected result: **0.5752**
- Why it works: Part divided by whole.
- Common mistake: Forgetting to format as % so 0.62 looks like 0.

**Q18. How many lines mention 'Shirt' in the product name?**

- Formula: `=COUNTIF(Data!$K$2:$K$5001,"*Shirt*")`
- Expected result: **384**
- Why it works: * is a wildcard for any characters.
- Common mistake: Using exact match without wildcards returns 0.

**Q19. Revenue handled by lines with 'Online (no rep)' as sales rep?**

- Formula: `=SUMIF(Data!$H$2:$H$5001,"Online (no rep)",Data!$O$2:$O$5001)`
- Expected result: **9,629,147.5**
- Why it works: Parentheses are fine inside quoted text criteria.
- Common mistake: Treating ( ) as wildcards - only * ? ~ are special.

**Q20. Revenue-weighted average discount %?**

- Formula: `=SUMPRODUCT(Data!$N$2:$N$5001,Data!$O$2:$O$5001)/SUM(Data!$O$2:$O$5001)`
- Expected result: **6.6242**
- Why it works: Weights each discount by how much revenue it applies to.
- Common mistake: A simple AVERAGE of discount_pct treats a Rs.100 line the same as a Rs.40,000 line.

**Q21. What is the 3rd largest line revenue?**

- Formula: `=LARGE(Data!$O$2:$O$5001,3)`
- Expected result: **43,059**
- Why it works: LARGE(range, k) returns the k-th largest.
- Common mistake: Using MAX and assuming no ties.


## Advanced

**Q22. Total revenue of the 5 biggest lines?**

- Formula: `=SUMPRODUCT(LARGE(Data!$O$2:$O$5001,{1,2,3,4,5}))`
- Expected result: **215,295**
- Why it works: The array constant {1,2,3,4,5} asks LARGE for five values at once; SUMPRODUCT adds them.
- Common mistake: Typing {1;2;3;4;5} (semicolons) works too, but mixing separators for your region may error.

**Q23. Median line revenue?**

- Formula: `=MEDIAN(Data!$O$2:$O$5001)`
- Expected result: **939**
- Why it works: Median is the middle value; robust to very large lines.
- Common mistake: Reporting the mean for skewed data like revenue.

**Q24. Sample standard deviation of line revenue?**

- Formula: `=STDEV.S(Data!$O$2:$O$5001)`
- Expected result: **4,535.8213**
- Why it works: STDEV.S for a sample (n-1); STDEV.P for a whole population.
- Common mistake: Using STDEV.P by accident.

**Q25. How many distinct categories exist?**

- Formula: `=SUMPRODUCT(1/COUNTIF(Data!$I$2:$I$5001,Data!$I$2:$I$5001))`
- Expected result: **6**
- Why it works: Each value contributes 1/(its frequency); together they sum to the number of distinct values.
- Common mistake: Blank cells in the range cause #DIV/0!; also this is slow on very large data (use UNIQUE in 365).

**Q26. How many distinct orders are there?**

- Formula: `=SUMPRODUCT(1/COUNTIF(Data!$A$2:$A$5001,Data!$A$2:$A$5001))`
- Expected result: **4217**
- Why it works: An order has several lines, so count unique order_id.
- Common mistake: COUNTA of order_id counts lines, not orders.

**Q27. Revenue in December 2025 using EOMONTH?**

- Formula: `=SUMIFS(Data!$O$2:$O$5001,Data!$B$2:$B$5001,">="&DATE(2025,12,1),Data!$B$2:$B$5001,"<="&EOMONTH(DATE(2025,12,1),0))`
- Expected result: **462,963.2**
- Why it works: EOMONTH(date,0) gives the last day of that month.
- Common mistake: Hard-coding 30 or 31 days.

**Q28. How many lines have revenue above the overall average?**

- Formula: `=COUNTIF(Data!$O$2:$O$5001,">"&AVERAGE(Data!$O$2:$O$5001))`
- Expected result: **1251**
- Why it works: Concatenate the operator with a calculated value.
- Common mistake: Writing ">AVERAGE(range)" inside quotes; it is read as text.

**Q29. 90th percentile of line revenue?**

- Formula: `=PERCENTILE.INC(Data!$O$2:$O$5001,0.9)`
- Expected result: **5,479**
- Why it works: 90% of lines are at or below this value.
- Common mistake: Typing 90 instead of 0.9.

**Q30. Correlation between unit price and revenue?**

- Formula: `=CORREL(Data!$M$2:$M$5001,Data!$O$2:$O$5001)`
- Expected result: **0.981**
- Why it works: Between -1 and +1; positive means they rise together.
- Common mistake: Interpreting correlation as causation.

**Q31. Using INDEX+MATCH, what is the revenue of the first line of order 1016?**

- Formula: `=INDEX(Data!$O$2:$O$5001,MATCH(1016,Data!$A$2:$A$5001,0))`
- Expected result: **2,326.55**
- Why it works: MATCH finds the position of the first match (0 = exact); INDEX returns the value at that position.
- Common mistake: Leaving out the 0 so MATCH assumes sorted data and may give wrong results.

**Q32. Which region has the highest total revenue? (array formula)**

- Formula: `=INDEX(Data!$D$2:$D$5001,MATCH(MAX(SUMIF(Data!$D$2:$D$5001,Data!$D$2:$D$5001,Data!$O$2:$O$5001)),SUMIF(Data!$D$2:$D$5001,Data!$D$2:$D$5001,Data!$O$2:$O$5001),0))`
- Expected result: **South**
- Why it works: SUMIF with a range as criteria returns one total per row; MAX finds the biggest; MATCH locates it. Press Ctrl+Shift+Enter in Excel 2019 or older.
- Common mistake: Forgetting to array-enter in older Excel gives the wrong region.
