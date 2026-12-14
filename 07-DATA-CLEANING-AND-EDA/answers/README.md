# Answer key: what is wrong in each messy file

Injected issues and counts (from the generator; some overlap, so observed counts can differ slightly):

| Issue | Count |
|---|---|
| messy_sales: mixed date formats (dd/mm/yyyy and 'Mon dd, yyyy') | 150 |
| messy_sales: region inconsistent case / extra spaces | 120 |
| messy_sales: category typos / variants (only rows where a variant mapping exists) | 24 |
| messy_sales: unit_price stored as text like 'Rs. 1,299' | 40 |
| messy_sales: missing quantity | 45 |
| messy_sales: impossible/outlier quantity (-1,-2,0,99,150,250) | 6 |
| messy_sales: discount_pct = 'N/A' text | 30 |
| messy_sales: exact duplicate rows | 55 |
| messy_customers: first_name inconsistent case | 90 |
| messy_customers: gender coded inconsistently (M/F/male/female/Not specified) | 70 |
| messy_customers: invalid email (missing @) | 60 |
| messy_customers: impossible birth dates (1900, future, 0000) | 25 |
| messy_customers: old/alternate city names (only where applicable) | 36 |
| messy_customers: near-duplicate customers (same customer_id, different case) | 30 |
| messy_hr: monthly_income stored as text 'INR 45,000' | 50 |
| messy_hr: impossible ages (-1,0,5,150,999) | 40 |
| messy_hr: overtime coded inconsistently | 60 |
| messy_hr: missing job_satisfaction | 55 |
| messy_hr: department aliases (R&D, HR) where applicable | 11 |

## Reference cleaning results
Produced by `../solutions/cleaning_solutions.py` (see `cleaning_log.json`):

- **Sales:** 1,555 raw rows -> 55 duplicates removed -> 1,500 -> quantity problems (45 missing, 3 non-positive, 3 outliers > 50) flagged -> **1,449 clean rows**; unknown discounts ('N/A', 30 rows) treated as 0 (documented assumption); recalculated clean revenue Rs. 3,663,693.96.
- **Customers:** 930 raw -> 30 duplicate IDs removed -> **900 rows**; gender -> Male 435 / Female 447 / Unknown 18; 112 invalid or missing emails flagged; 20 impossible birth dates set to blank.
- **HR:** 1,000 rows kept; 40 impossible ages blanked; 55 missing satisfaction filled with the median and flagged; text incomes converted; overtime recoded; department aliases fixed.

Output files: `clean_sales.csv`, `clean_customers.csv`, `clean_hr.csv`, `cleaning_log.json`.
