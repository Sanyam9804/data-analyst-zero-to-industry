# Customer dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. How many customers are in the file?**

- Formula: `=COUNTA(Data!$A$2:$A$2001)`
- Expected result: **2000**
- Why it works: COUNTA of IDs.
- Common mistake: -

**Q2. Total spend of all customers?**

- Formula: `=SUM(Data!$M$2:$M$2001)`
- Expected result: **51,584,298.55**
- Why it works: SUM.
- Common mistake: -

**Q3. Average spend per customer?**

- Formula: `=AVERAGE(Data!$M$2:$M$2001)`
- Expected result: **25,792.1493**
- Why it works: Includes customers with zero orders.
- Common mistake: Not realising zero-spend customers pull the average down.

**Q4. Highest spend by a single customer?**

- Formula: `=MAX(Data!$M$2:$M$2001)`
- Expected result: **653,198.95**
- Why it works: MAX.
- Common mistake: -

**Q5. How many Premium customers?**

- Formula: `=COUNTIF(Data!$J$2:$J$2001,"Premium")`
- Expected result: **435**
- Why it works: COUNTIF.
- Common mistake: -

**Q6. How many customers are in the South region?**

- Formula: `=COUNTIF(Data!$H$2:$H$2001,"South")`
- Expected result: **653**
- Why it works: COUNTIF.
- Common mistake: -

**Q7. How many customers have never ordered?**

- Formula: `=COUNTIF(Data!$L$2:$L$2001,0)`
- Expected result: **545**
- Why it works: Count rows where total_orders = 0.
- Common mistake: -

**Q8. Total orders placed by all customers?**

- Formula: `=SUM(Data!$L$2:$L$2001)`
- Expected result: **11401**
- Why it works: SUM.
- Common mistake: -

**Q9. Total loyalty points issued?**

- Formula: `=SUM(Data!$P$2:$P$2001)`
- Expected result: **515107**
- Why it works: SUM.
- Common mistake: -

**Q10. Oldest customer's age?**

- Formula: `=MAX(Data!$Q$2:$Q$2001)`
- Expected result: **61**
- Why it works: MAX.
- Common mistake: Blank birth dates give blank age; they are ignored by MAX.


## Intermediate

**Q11. Total spend of Premium customers?**

- Formula: `=SUMIF(Data!$J$2:$J$2001,"Premium",Data!$M$2:$M$2001)`
- Expected result: **20,897,218.9**
- Why it works: SUMIF.
- Common mistake: -

**Q12. Average spend of customers who ordered at least once?**

- Formula: `=AVERAGEIF(Data!$L$2:$L$2001,">0",Data!$M$2:$M$2001)`
- Expected result: **35,453.1262**
- Why it works: AVERAGEIF with >0.
- Common mistake: Averaging all customers mixes in non-buyers.

**Q13. Repeat customers (2+ orders)?**

- Formula: `=COUNTIF(Data!$L$2:$L$2001,">=2")`
- Expected result: **1142**
- Why it works: COUNTIF >=2.
- Common mistake: Counting orders instead of customers.

**Q14. Repeat-customer rate among buyers?**

- Formula: `=COUNTIF(Data!$L$2:$L$2001,">=2")/COUNTIF(Data!$L$2:$L$2001,">=1")`
- Expected result: **0.7849**
- Why it works: Repeat / buyers.
- Common mistake: Dividing by all customers (including non-buyers).

**Q15. Female customers from Mumbai?**

- Formula: `=COUNTIFS(Data!$D$2:$D$2001,"Female",Data!$F$2:$F$2001,"Mumbai")`
- Expected result: **129**
- Why it works: COUNTIFS.
- Common mistake: -

**Q16. Total spend of customers acquired via Referral?**

- Formula: `=SUMIF(Data!$K$2:$K$2001,"Referral",Data!$M$2:$M$2001)`
- Expected result: **7,097,401.9**
- Why it works: SUMIF.
- Common mistake: -

**Q17. Average age of customers (ignoring blanks)?**

- Formula: `=AVERAGE(Data!$Q$2:$Q$2001)`
- Expected result: **41.2135**
- Why it works: AVERAGE ignores blank cells.
- Common mistake: Replacing blanks with 0 would drag the average down.

**Q18. How many customers joined in 2024?**

- Formula: `=COUNTIFS(Data!$I$2:$I$2001,">="&DATE(2024,1,1),Data!$I$2:$I$2001,"<="&DATE(2024,12,31))`
- Expected result: **629**
- Why it works: Date range COUNTIFS.
- Common mistake: -

**Q19. How many customers have missing birth_date?**

- Formula: `=COUNTBLANK(Data!$E$2:$E$2001)`
- Expected result: **89**
- Why it works: COUNTBLANK.
- Common mistake: -

**Q20. Customers with spend above 10,000?**

- Formula: `=COUNTIF(Data!$M$2:$M$2001,">10000")`
- Expected result: **896**
- Why it works: COUNTIF.
- Common mistake: -


## Advanced

**Q21. Spend share of the top 10% of customers (by spend)?**

- Formula: `=SUMIF(Data!$M$2:$M$2001,">="&PERCENTILE.INC(Data!$M$2:$M$2001,0.9))/SUM(Data!$M$2:$M$2001)`
- Expected result: **0.5418**
- Why it works: Find the 90th percentile spend, sum everyone at/above it, divide by total.
- Common mistake: Sorting and eyeballing the top 200 instead of using a threshold.

**Q22. Average days between first and last order for repeat customers (use array)?**

- Formula: `=SUMPRODUCT((Data!$L$2:$L$2001>=2)*(Data!$O$2:$O$2001-Data!$N$2:$N$2001))/COUNTIF(Data!$L$2:$L$2001,">=2")`
- Expected result: **560.176**
- Why it works: Multiply the date difference by a 1/0 flag for repeat customers.
- Common mistake: Rows with blank dates need the flag to avoid errors; here blanks only occur for non-buyers.

**Q23. Which segment has the highest average spend? (array)**

- Formula: `=INDEX(Lists!$A$2:$A$4,MATCH(MAX(AVERAGEIF(Data!$J$2:$J$2001,Lists!$A$2:$A$4,Data!$M$2:$M$2001)),AVERAGEIF(Data!$J$2:$J$2001,Lists!$A$2:$A$4,Data!$M$2:$M$2001),0))`
- Expected result: **Premium**
- Why it works: Lists!A2:A4 holds the three segment names; AVERAGEIF returns one average per segment.
- Common mistake: Missing the Lists sheet reference.

**Q24. Coefficient of variation of spend (std / mean)?**

- Formula: `=STDEV.S(Data!$M$2:$M$2001)/AVERAGE(Data!$M$2:$M$2001)`
- Expected result: **1.9001**
- Why it works: Relative spread; > 1 means very skewed spend.
- Common mistake: -

**Q25. Correlation between total_orders and total_spend?**

- Formula: `=CORREL(Data!$L$2:$L$2001,Data!$M$2:$M$2001)`
- Expected result: **0.9392**
- Why it works: Strong positive expected.
- Common mistake: -

**Q26. Customers aged 30-39 (inclusive)?**

- Formula: `=COUNTIFS(Data!$Q$2:$Q$2001,">=30",Data!$Q$2:$Q$2001,"<=39")`
- Expected result: **474**
- Why it works: Two conditions on one column.
- Common mistake: -

**Q27. Total spend of North + South customers (two SUMIFs added)?**

- Formula: `=SUMIF(Data!$H$2:$H$2001,"North",Data!$M$2:$M$2001)+SUMIF(Data!$H$2:$H$2001,"South",Data!$M$2:$M$2001)`
- Expected result: **29,138,255.4**
- Why it works: OR logic = add SUMIFs.
- Common mistake: Using a single SUMIFS with both criteria returns 0 (a row cannot be both).

**Q28. Median spend among buyers only (array)?**

- Formula: `=MEDIAN(IF(Data!$L$2:$L$2001>0,Data!$M$2:$M$2001))`
- Expected result: **17,579.95**
- Why it works: IF filters buyers; MEDIAN ignores FALSE.
- Common mistake: -

**Q29. Customers who signed up but whose last_order is before 2025-07-01 (lapsed buyers)?**

- Formula: `=COUNTIFS(Data!$L$2:$L$2001,">0",Data!$O$2:$O$2001,"<"&DATE(2025,7,1))`
- Expected result: **474**
- Why it works: Buyers whose last purchase is old.
- Common mistake: Counting non-buyers (blank last_order).

**Q30. Average loyalty points per Premium customer?**

- Formula: `=AVERAGEIF(Data!$J$2:$J$2001,"Premium",Data!$P$2:$P$2001)`
- Expected result: **479.9793**
- Why it works: AVERAGEIF.
- Common mistake: -

**Q31. Total spend share of the Premium segment (%)?**

- Formula: `=SUMIF(Data!$J$2:$J$2001,"Premium",Data!$M$2:$M$2001)/SUM(Data!$M$2:$M$2001)`
- Expected result: **0.4051**
- Why it works: Part/whole.
- Common mistake: -
