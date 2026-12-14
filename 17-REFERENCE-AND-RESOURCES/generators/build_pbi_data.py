"""PHASE 6a: export a star schema + helper files for the Power BI projects."""
import pandas as pd, numpy as np
from lessonlib import ROOT, DATASETS
OUT = ROOT / "05-POWER-BI" / "data"; OUT.mkdir(parents=True, exist_ok=True)
o = pd.read_csv(DATASETS/"orders.csv", parse_dates=["order_date","ship_date"]); s = pd.read_csv(DATASETS/"sales.csv")
p = pd.read_csv(DATASETS/"products.csv", parse_dates=["launch_date"]); c = pd.read_csv(DATASETS/"customers.csv", parse_dates=["birth_date","signup_date"])
e = pd.read_csv(DATASETS/"employees.csv"); d = pd.read_csv(DATASETS/"departments.csv")
f = s.merge(o, on="order_id").merge(p[["product_id","unit_cost"]], on="product_id")
f["gross_revenue"] = (f.quantity*f.unit_price).round(2); f["discount_amount"] = (f.gross_revenue*f.discount_pct/100).round(2)
f["net_revenue"] = (f.gross_revenue - f.discount_amount).round(2); f["cost"] = (f.quantity*f.unit_cost).round(2); f["profit"] = (f.net_revenue - f.cost).round(2)
f = f[["sale_id","order_id","order_date","customer_id","product_id","employee_id","channel","status","quantity","unit_price","discount_pct","gross_revenue","discount_amount","net_revenue","cost","profit"]]
f["employee_id"] = f.employee_id.astype("Int64")
f.to_csv(OUT/"fact_sales.csv", index=False)
dates = pd.date_range("2023-01-01","2025-12-31"); dd = pd.DataFrame({"date": dates})
dd["year"]=dd.date.dt.year; dd["quarter"]="Q"+dd.date.dt.quarter.astype(str); dd["month_num"]=dd.date.dt.month; dd["month_name"]=dd.date.dt.strftime("%b")
dd["year_month"]=dd.date.dt.strftime("%Y-%m"); dd["week_of_year"]=dd.date.dt.isocalendar().week.astype(int); dd["weekday"]=dd.date.dt.day_name(); dd["is_weekend"]=dd.date.dt.weekday>=5
dd.to_csv(OUT/"dim_date.csv", index=False)
c.drop(columns=["email"]).to_csv(OUT/"dim_customer.csv", index=False); p.to_csv(OUT/"dim_product.csv", index=False)
e.merge(d, on="department_id")[["employee_id","first_name","last_name","department_name","job_title"]].to_csv(OUT/"dim_employee.csv", index=False)
for n in ["hr_attrition","churn","marketing_campaigns","financial_monthly"]:
    pd.read_csv(DATASETS/f"{n}.csv").to_csv(OUT/f"{n}.csv", index=False)
print(len(f), "fact rows; dim_date", len(dd))
