# Level 2 - Excel for Data Analysis

Excel from absolute beginner to advanced analyst. 12 lessons, 7 practice workbooks (216 exercises with separate answer workbooks), 3 dashboards.

## Lessons (follow in order)
1. [Lesson 1: Excel Fundamentals (Workbooks, Cells, References, Formatting)](lessons/01-excel-fundamentals.md)
2. [Lesson 2: Basic Formulas (SUM, AVERAGE, COUNT, ROUND and friends)](lessons/02-basic-formulas.md)
3. [Lesson 3: Logical Formulas (IF, IFS, AND, OR, NOT, IFERROR, IFNA)](lessons/03-logical-formulas.md)
4. [Lesson 4: Conditional Aggregation (SUMIF, SUMIFS, COUNTIF, COUNTIFS, AVERAGEIF(S))](lessons/04-conditional-aggregation.md)
5. [Lesson 5: Lookup Functions (VLOOKUP, HLOOKUP, XLOOKUP, INDEX/MATCH, XMATCH, CHOOSE)](lessons/05-lookup-functions.md)
6. [Lesson 6: Text Functions (LEFT, MID, TRIM, TEXTJOIN, SUBSTITUTE and more)](lessons/06-text-functions.md)
7. [Lesson 7: Date and Time Functions](lessons/07-date-time-functions.md)
8. [Lesson 8: Pivot Tables, Pivot Charts and Slicers](lessons/08-pivot-tables-charts-slicers.md)
9. [Lesson 9: Power Query and Data Cleaning in Excel](lessons/09-power-query-and-cleaning-in-excel.md)
10. [Lesson 10: Dynamic Arrays (FILTER, SORT, UNIQUE, SEQUENCE, LET)](lessons/10-dynamic-arrays-and-let.md)
11. [Lesson 11: Formula Auditing and What-If Analysis](lessons/11-formula-auditing-and-what-if.md)
12. [Lesson 12: Building Excel Dashboards (KPI cards, charts, interactivity)](lessons/12-excel-dashboards.md)

## Practice files
| Dataset | Practice workbook | Answer workbook | Questions | Answer key (markdown) |
|---|---|---|---|---|
| Employee | [workbook](workbooks/01_Employee_Practice.xlsx) | [workbook](workbooks/01_Employee_Answers.xlsx) | [list](exercises/01_Employee_questions.md) | [key](answers/01_Employee_answers.md) |
| Sales | [workbook](workbooks/02_Sales_Practice.xlsx) | [workbook](workbooks/02_Sales_Answers.xlsx) | [list](exercises/02_Sales_questions.md) | [key](answers/02_Sales_answers.md) |
| Customer | [workbook](workbooks/03_Customer_Practice.xlsx) | [workbook](workbooks/03_Customer_Answers.xlsx) | [list](exercises/03_Customer_questions.md) | [key](answers/03_Customer_answers.md) |
| Retail | [workbook](workbooks/04_Retail_Practice.xlsx) | [workbook](workbooks/04_Retail_Answers.xlsx) | [list](exercises/04_Retail_questions.md) | [key](answers/04_Retail_answers.md) |
| HR | [workbook](workbooks/05_HR_Practice.xlsx) | [workbook](workbooks/05_HR_Answers.xlsx) | [list](exercises/05_HR_questions.md) | [key](answers/05_HR_answers.md) |
| Financial | [workbook](workbooks/06_Financial_Practice.xlsx) | [workbook](workbooks/06_Financial_Answers.xlsx) | [list](exercises/06_Financial_questions.md) | [key](answers/06_Financial_answers.md) |
| Ecommerce | [workbook](workbooks/07_Ecommerce_Practice.xlsx) | [workbook](workbooks/07_Ecommerce_Answers.xlsx) | [list](exercises/07_Ecommerce_questions.md) | [key](answers/07_Ecommerce_answers.md) |

## Dashboard projects
1. [Dashboard_1_Sales.xlsx](dashboards/Dashboard_1_Sales.xlsx)  2. [Dashboard_2_HR.xlsx](dashboards/Dashboard_2_HR.xlsx)  3. [Dashboard_3_Financial.xlsx](dashboards/Dashboard_3_Financial.xlsx)

## Validation status
- All {TOTAL} exercise formulas were evaluated with a spreadsheet engine on a 300-row sample of each dataset and matched pandas results exactly (build_excel.py).
- Dashboard KPIs were recalculated by the same engine with zero errors and matched pandas.
- Not validated in desktop Excel: pivot/slicer steps (instructions only), dynamic-array (365) lessons, chart appearance.
- The Answers workbooks contain live formulas plus a `Match?` column that turns OK/CHECK when you open them in Excel.

