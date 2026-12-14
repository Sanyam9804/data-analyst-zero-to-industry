"""Compare your cleaned files with reference *summary figures* (not code)."""
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
REF = {"my_clean_sales.csv": dict(rows=(1449, 1500), unique_regions=5, no_dups=True),
       "my_clean_customers.csv": dict(rows=(900, 900), unique_cities_max=17),
       "my_clean_hr.csv": dict(rows=(1000, 1000), departments=6)}
for fn, rule in REF.items():
    p = HERE / fn
    if not p.exists(): print(f"[skip] {fn} not found"); continue
    d = pd.read_csv(p); ok = []
    lo, hi = rule["rows"]; ok.append(("row count in expected range %d-%d (got %d)" % (lo, hi, len(d)), lo <= len(d) <= hi))
    if "region" in d: ok.append(("5 distinct regions (got %d)" % d.region.nunique(), d.region.nunique() == 5))
    if "city" in d: ok.append(("no old city names", not d.city.isin(["Bangalore", "Bombay", "Calcutta", "Madras"]).any()))
    if "department" in d: ok.append(("6 distinct departments (got %d)" % d.department.nunique(), d.department.nunique() == 6))
    if "monthly_income" in d: ok.append(("monthly_income numeric", pd.api.types.is_numeric_dtype(d.monthly_income)))
    if "unit_price" in d: ok.append(("unit_price numeric", pd.api.types.is_numeric_dtype(d.unit_price)))
    print(fn); [print("  ", "PASS" if v else "FAIL", t) for t, v in ok]
