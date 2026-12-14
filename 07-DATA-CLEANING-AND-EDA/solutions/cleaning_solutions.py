"""Reference solutions for the three messy datasets.  Run:  python cleaning_solutions.py
Writes cleaned CSVs to ../answers/ and prints a cleaning log (counts per rule).
Try the assignments yourself BEFORE reading this file."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
D = HERE.parents[1] / "15-PRACTICE-LAB" / "datasets"
OUT = HERE.parent / "answers"


def clean_sales():
    raw = pd.read_csv(D / "messy_sales.csv"); log = {"rows_raw": len(raw)}
    df = raw.drop_duplicates().copy(); log["exact_duplicates_removed"] = len(raw) - len(df)
    df["region"] = df.region.str.strip().str.title()
    df["category"] = df.category.str.strip().replace({"Home and Kitchen": "Home & Kitchen", "Books&Stationery": "Books & Stationery", "Electronic": "Electronics"})
    df["unit_price"] = pd.to_numeric(df.unit_price.astype(str).str.replace(r"[^0-9.]", "", regex=True))
    df["discount_pct"] = pd.to_numeric(df.discount_pct, errors="coerce")
    log["discount_na_text"] = int(df.discount_pct.isna().sum())
    d = [pd.to_datetime(df.order_date, format=f, errors="coerce") for f in ("%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y")]
    df["order_date"] = d[0].fillna(d[1]).fillna(d[2]); log["unparsed_dates"] = int(df.order_date.isna().sum())
    df["quantity_status"] = np.select([df.quantity.isna(), df.quantity <= 0, df.quantity > 50], ["missing", "non_positive", "outlier"], "ok")
    log["quantity_issues"] = df.quantity_status.value_counts().to_dict()
    df["discount_pct"] = df.discount_pct.fillna(0)  # documented assumption: unknown discount treated as 0
    ok = df[df.quantity_status == "ok"].copy(); ok["quantity"] = ok.quantity.astype(int)
    ok["revenue_recalc"] = (ok.quantity * ok.unit_price * (1 - ok.discount_pct / 100)).round(2)
    log["rows_clean"] = len(ok); log["revenue_clean_total"] = round(float(ok.revenue_recalc.sum()), 2)
    ok.to_csv(OUT / "clean_sales.csv", index=False); return log


def clean_customers():
    raw = pd.read_csv(D / "messy_customers.csv"); log = {"rows_raw": len(raw)}
    df = raw.copy()
    df["first_name"] = df.first_name.str.strip().str.title(); df["last_name"] = df.last_name.str.strip().str.title()
    df = df.drop_duplicates(subset="customer_id", keep="first"); log["duplicate_ids_removed"] = len(raw) - len(df)
    df["gender"] = df.gender.str.strip().str.lower().map({"m": "Male", "male": "Male", "f": "Female", "female": "Female"}).fillna("Unknown")
    log["gender"] = df.gender.value_counts().to_dict()
    df["email_valid"] = df.email.fillna("").str.contains(r"^[^@\s]+@[^@\s]+\.[^@\s]+$"); log["invalid_or_missing_email"] = int((~df.email_valid).sum())
    df["birth_date"] = pd.to_datetime(df.birth_date, errors="coerce")
    bad = (df.birth_date < "1925-01-01") | (df.birth_date > "2010-12-31"); log["impossible_birth_dates"] = int(bad.sum() + 0)
    df.loc[bad, "birth_date"] = pd.NaT
    df["city"] = df.city.replace({"Bangalore": "Bengaluru", "Bombay": "Mumbai", "Calcutta": "Kolkata", "Madras": "Chennai"})
    log["rows_clean"] = len(df); df.to_csv(OUT / "clean_customers.csv", index=False); return log


def clean_hr():
    raw = pd.read_csv(D / "messy_hr.csv"); log = {"rows_raw": len(raw)}; df = raw.copy()
    df["monthly_income"] = pd.to_numeric(df.monthly_income.astype(str).str.replace(r"[^0-9.]", "", regex=True))
    bad_age = (df.age < 18) | (df.age > 70); log["impossible_ages"] = int(bad_age.sum()); df.loc[bad_age, "age"] = np.nan
    df["overtime"] = df.overtime.astype(str).str.strip().str.lower().map({"yes": "Yes", "y": "Yes", "true": "Yes", "no": "No", "n": "No"})
    log["overtime_unmapped"] = int(df.overtime.isna().sum())
    log["missing_job_satisfaction"] = int(df.job_satisfaction.isna().sum()); df["job_satisfaction_missing"] = df.job_satisfaction.isna()
    df["job_satisfaction"] = df.job_satisfaction.fillna(df.job_satisfaction.median())
    df["department"] = df.department.replace({"R&D": "Research & Development", "HR": "Human Resources"})
    log["departments"] = sorted(df.department.unique()); log["rows_clean"] = len(df)
    df.to_csv(OUT / "clean_hr.csv", index=False); return log


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    res = {"sales": clean_sales(), "customers": clean_customers(), "hr": clean_hr()}
    (OUT / "cleaning_log.json").write_text(json.dumps(res, indent=2, default=str))
    print(json.dumps(res, indent=2, default=str))
