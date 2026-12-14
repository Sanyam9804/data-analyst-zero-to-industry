# E-commerce sessions dataset: answer key

Formulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.


## Beginner

**Q1. How many sessions are in the data?**

- Formula: `=COUNTA(Data!$A$2:$A$5001)`
- Expected result: **5000**
- Why it works: COUNTA.
- Common mistake: -

**Q2. How many sessions ended in a purchase?**

- Formula: `=SUM(Data!$I$2:$I$5001)`
- Expected result: **370**
- Why it works: purchased is 1/0, so SUM counts purchases.
- Common mistake: -

**Q3. Overall conversion rate?**

- Formula: `=SUM(Data!$I$2:$I$5001)/COUNTA(Data!$A$2:$A$5001)`
- Expected result: **0.074**
- Why it works: Purchases / sessions.
- Common mistake: -

**Q4. Total revenue?**

- Formula: `=SUM(Data!$J$2:$J$5001)`
- Expected result: **607,956**
- Why it works: order_value is 0 for non-buyers.
- Common mistake: -

**Q5. Average order value (buyers only)?**

- Formula: `=SUM(Data!$J$2:$J$5001)/SUM(Data!$I$2:$I$5001)`
- Expected result: **1,643.1243**
- Why it works: Divide by the number of purchases, not sessions.
- Common mistake: AVERAGE(order_value) includes zeros and understates AOV.

**Q6. Sessions from Mobile?**

- Formula: `=COUNTIF(Data!$D$2:$D$5001,"Mobile")`
- Expected result: **3304**
- Why it works: COUNTIF.
- Common mistake: -

**Q7. Sessions from new visitors?**

- Formula: `=SUM(Data!$K$2:$K$5001)`
- Expected result: **2815**
- Why it works: 1/0 flag summed.
- Common mistake: -

**Q8. Sessions that added to cart?**

- Formula: `=SUM(Data!$G$2:$G$5001)`
- Expected result: **862**
- Why it works: SUM of flag.
- Common mistake: -

**Q9. Sessions that started checkout?**

- Formula: `=SUM(Data!$H$2:$H$5001)`
- Expected result: **494**
- Why it works: SUM of flag.
- Common mistake: -

**Q10. Sessions from Email?**

- Formula: `=COUNTIF(Data!$C$2:$C$5001,"Email")`
- Expected result: **491**
- Why it works: COUNTIF.
- Common mistake: -


## Intermediate

**Q11. Add-to-cart rate (cart sessions / product-view sessions)?**

- Formula: `=SUM(Data!$G$2:$G$5001)/SUM(Data!$F$2:$F$5001)`
- Expected result: **0.2481**
- Why it works: Funnel step rate uses the previous step as the base.
- Common mistake: Dividing by all sessions mixes steps.

**Q12. Checkout start rate (checkout / cart)?**

- Formula: `=SUM(Data!$H$2:$H$5001)/SUM(Data!$G$2:$G$5001)`
- Expected result: **0.5731**
- Why it works: Next funnel step.
- Common mistake: -

**Q13. Purchase rate at the end of the funnel (purchase / checkout)?**

- Formula: `=SUM(Data!$I$2:$I$5001)/SUM(Data!$H$2:$H$5001)`
- Expected result: **0.749**
- Why it works: Last step.
- Common mistake: -

**Q14. Mobile conversion rate?**

- Formula: `=SUMIF(Data!$D$2:$D$5001,"Mobile",Data!$I$2:$I$5001)/COUNTIF(Data!$D$2:$D$5001,"Mobile")`
- Expected result: **0.0575**
- Why it works: Purchases within device / sessions within device.
- Common mistake: -

**Q15. Desktop conversion rate?**

- Formula: `=SUMIF(Data!$D$2:$D$5001,"Desktop",Data!$I$2:$I$5001)/COUNTIF(Data!$D$2:$D$5001,"Desktop")`
- Expected result: **0.1143**
- Why it works: -
- Common mistake: -

**Q16. Email-channel conversion rate?**

- Formula: `=SUMIF(Data!$C$2:$C$5001,"Email",Data!$I$2:$I$5001)/COUNTIF(Data!$C$2:$C$5001,"Email")`
- Expected result: **0.1039**
- Why it works: -
- Common mistake: -

**Q17. Revenue from Organic Search?**

- Formula: `=SUMIF(Data!$C$2:$C$5001,"Organic Search",Data!$J$2:$J$5001)`
- Expected result: **186,192**
- Why it works: SUMIF.
- Common mistake: -

**Q18. Average pages viewed per session?**

- Formula: `=AVERAGE(Data!$E$2:$E$5001)`
- Expected result: **5.496**
- Why it works: AVERAGE.
- Common mistake: -

**Q19. Bounce-like sessions (1 page viewed)?**

- Formula: `=COUNTIF(Data!$E$2:$E$5001,1)`
- Expected result: **1525**
- Why it works: COUNTIF.
- Common mistake: -

**Q20. Bounce-like rate?**

- Formula: `=COUNTIF(Data!$E$2:$E$5001,1)/COUNTA(Data!$E$2:$E$5001)`
- Expected result: **0.305**
- Why it works: -
- Common mistake: -

**Q21. Revenue in January 2025?**

- Formula: `=SUMIFS(Data!$J$2:$J$5001,Data!$B$2:$B$5001,">="&DATE(2025,1,1),Data!$B$2:$B$5001,"<="&EOMONTH(DATE(2025,1,1),0))`
- Expected result: **46,207**
- Why it works: -
- Common mistake: -


## Advanced

**Q22. Which channel has the highest conversion rate? (array with Lists)**

- Formula: `=INDEX(Lists!$A$2:$A$7,MATCH(MAX(SUMIF(Data!$C$2:$C$5001,Lists!$A$2:$A$7,Data!$I$2:$I$5001)/COUNTIF(Data!$C$2:$C$5001,Lists!$A$2:$A$7)),SUMIF(Data!$C$2:$C$5001,Lists!$A$2:$A$7,Data!$I$2:$I$5001)/COUNTIF(Data!$C$2:$C$5001,Lists!$A$2:$A$7),0))`
- Expected result: **Email**
- Why it works: -
- Common mistake: Using total purchases instead of the rate.

**Q23. Revenue per session (RPS)?**

- Formula: `=SUM(Data!$J$2:$J$5001)/COUNTA(Data!$A$2:$A$5001)`
- Expected result: **121.5912**
- Why it works: Revenue / sessions.
- Common mistake: -

**Q24. Cart abandonment rate (1 - purchases / cart sessions)?**

- Formula: `=1-SUM(Data!$I$2:$I$5001)/SUM(Data!$G$2:$G$5001)`
- Expected result: **0.5708**
- Why it works: -
- Common mistake: -

**Q25. Conversion rate of new vs returning: new visitors?**

- Formula: `=SUMIFS(Data!$I$2:$I$5001,Data!$K$2:$K$5001,1)/COUNTIF(Data!$K$2:$K$5001,1)`
- Expected result: **0.0757**
- Why it works: -
- Common mistake: -

**Q26. Conversion rate of returning visitors?**

- Formula: `=SUMIFS(Data!$I$2:$I$5001,Data!$K$2:$K$5001,0)/COUNTIF(Data!$K$2:$K$5001,0)`
- Expected result: **0.0719**
- Why it works: -
- Common mistake: -

**Q27. Median order value among buyers (array)?**

- Formula: `=MEDIAN(IF(Data!$I$2:$I$5001=1,Data!$J$2:$J$5001))`
- Expected result: **1,256.5**
- Why it works: -
- Common mistake: -

**Q28. Funnel leak: biggest percentage drop step? Return the drop from view to cart as % of viewers.**

- Formula: `=1-SUM(Data!$G$2:$G$5001)/SUM(Data!$F$2:$F$5001)`
- Expected result: **0.7519**
- Why it works: Shows where users are lost.
- Common mistake: -

**Q29. Average order value on Mobile?**

- Formula: `=SUMIF(Data!$D$2:$D$5001,"Mobile",Data!$J$2:$J$5001)/SUMIF(Data!$D$2:$D$5001,"Mobile",Data!$I$2:$I$5001)`
- Expected result: **1,641.9579**
- Why it works: -
- Common mistake: -

**Q30. Share of total revenue from Social Media?**

- Formula: `=SUMIF(Data!$C$2:$C$5001,"Social Media",Data!$J$2:$J$5001)/SUM(Data!$J$2:$J$5001)`
- Expected result: **0.1528**
- Why it works: -
- Common mistake: -

**Q31. Correlation between pages_viewed and purchased?**

- Formula: `=CORREL(Data!$E$2:$E$5001,Data!$I$2:$I$5001)`
- Expected result: **0.1441**
- Why it works: Point-biserial correlation (CORREL works on 0/1).
- Common mistake: -
