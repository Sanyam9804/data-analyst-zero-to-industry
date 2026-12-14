# Cleaning Assignments (do these BEFORE opening `../solutions/`)

Three deliberately dirty files are in `15-PRACTICE-LAB/datasets/`. Clean each one yourself (Excel Power Query, SQL or pandas), save the result as a new file, and write a cleaning log (rule -> rows affected).

| # | File | Business question after cleaning | Hint list |
|---|---|---|---|
| A1 | `messy_sales.csv` (1,555 rows) | Total revenue by region and category | duplicates, text prices, 3 date formats, missing/invalid quantity, 'N/A' discounts, spelling variants |
| A2 | `messy_customers.csv` (930 rows) | Valid-email customers by city and gender | duplicate IDs, case, gender codes, invalid emails, impossible birth dates, old city names |
| A3 | `messy_hr.csv` (1,000 rows) | Attrition-free headcount and average income by department | text income, impossible ages, overtime coding, missing satisfaction, department aliases |

## Acceptance checks (compare with your result)
Run the checker after saving your cleaned files as `my_clean_sales.csv`, `my_clean_customers.csv`, `my_clean_hr.csv` in this folder:
```bash
python check_cleaning.py
```
The checker compares key figures with the reference solution but does not reveal the code. Rows may differ if you made a *different documented decision* (for example filling missing quantity instead of dropping it): explain such differences in your log.

## Reflection questions
1. Which issues could change a business decision if ignored? 2. Which rules needed an assumption, and who would you ask? 3. How would you automate this for next month's file?
