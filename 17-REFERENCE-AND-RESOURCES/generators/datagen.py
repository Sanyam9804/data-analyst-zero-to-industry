"""Reproducible synthetic dataset generator for the Data Analyst academy.

Everything is generated from numpy seed 42, so every learner gets identical files.
Company story: "ShopSphere", a fictional Indian omnichannel retailer (2023-2025 data).
All people, emails and numbers are fictional. Licence: CC0.

Run:  python datagen.py            (writes CSVs to 15-PRACTICE-LAB/datasets)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "15-PRACTICE-LAB" / "datasets"
SEED = 42

FIRST = ["Aarav", "Vihaan", "Aditya", "Arjun", "Rohan", "Kabir", "Ishaan", "Rahul", "Karan", "Siddharth",
         "Ananya", "Diya", "Isha", "Kavya", "Meera", "Neha", "Priya", "Riya", "Saanvi", "Tanvi",
         "Amit", "Vikram", "Manish", "Suresh", "Deepak", "Pooja", "Sneha", "Anjali", "Nikhil", "Varun",
         "Shreya", "Aisha", "Farhan", "Imran", "Zoya", "Harpreet", "Gurpreet", "Jaspreet", "Lakshmi", "Venkat"]
LAST = ["Sharma", "Verma", "Gupta", "Singh", "Patel", "Mehta", "Shah", "Reddy", "Nair", "Iyer",
        "Menon", "Das", "Banerjee", "Chatterjee", "Kulkarni", "Joshi", "Desai", "Khan", "Ansari", "Kapoor",
        "Malhotra", "Bhatia", "Chauhan", "Yadav", "Mishra", "Pandey", "Rao", "Pillai", "Gill", "Sandhu"]
CITIES = {  # city: (state, region)
    "Delhi": ("Delhi", "North"), "Chandigarh": ("Chandigarh", "North"), "Jaipur": ("Rajasthan", "North"),
    "Lucknow": ("Uttar Pradesh", "North"), "Mumbai": ("Maharashtra", "West"), "Pune": ("Maharashtra", "West"),
    "Ahmedabad": ("Gujarat", "West"), "Surat": ("Gujarat", "West"), "Bengaluru": ("Karnataka", "South"),
    "Chennai": ("Tamil Nadu", "South"), "Hyderabad": ("Telangana", "South"), "Kochi": ("Kerala", "South"),
    "Kolkata": ("West Bengal", "East"), "Bhubaneswar": ("Odisha", "East"), "Patna": ("Bihar", "East"),
    "Indore": ("Madhya Pradesh", "Central"), "Nagpur": ("Maharashtra", "Central"),
}
CITY_W = np.array([10, 3, 4, 4, 11, 6, 6, 3, 12, 8, 8, 3, 7, 2, 2, 3, 2], dtype=float)
CITY_W /= CITY_W.sum()

CATS = {  # category: (subcategories, brands, price_lo, price_hi, margin_lo, margin_hi)
    "Electronics": (["Mobiles", "Audio", "Wearables", "Accessories"], ["Zenix", "Pulsar", "Voltix", "Nexa"], 800, 45000, 0.10, 0.25),
    "Home & Kitchen": (["Cookware", "Appliances", "Storage", "Decor"], ["HomeNest", "CookPro", "Casa", "Urbano"], 250, 12000, 0.25, 0.45),
    "Fashion": (["Men", "Women", "Kids", "Footwear"], ["Threadly", "Urbane", "Stride", "Loomwear"], 300, 6000, 0.35, 0.60),
    "Beauty": (["Skincare", "Haircare", "Makeup", "Fragrance"], ["Glowy", "Herbal Roots", "Aura", "Petal"], 150, 3500, 0.40, 0.65),
    "Sports": (["Fitness", "Outdoor", "Team Sports", "Yoga"], ["FitCore", "Peak", "Rally", "Zenfit"], 300, 15000, 0.20, 0.40),
    "Books & Stationery": (["Books", "Notebooks", "Office", "Art"], ["PageTurn", "Inkwell", "Scribe", "Doodle"], 80, 2500, 0.25, 0.45),
}
CAT_W = {"Electronics": 0.30, "Home & Kitchen": 0.20, "Fashion": 0.22, "Beauty": 0.10, "Sports": 0.10, "Books & Stationery": 0.08}
ITEMS = {
    "Mobiles": ["Smartphone 5G", "Smartphone Lite", "Feature Phone"], "Audio": ["Wireless Earbuds", "Bluetooth Speaker", "Headphones"],
    "Wearables": ["Smart Watch", "Fitness Band"], "Accessories": ["Power Bank", "USB-C Cable", "Phone Case", "Charger"],
    "Cookware": ["Non-stick Pan", "Pressure Cooker", "Kadai Set"], "Appliances": ["Mixer Grinder", "Air Fryer", "Electric Kettle"],
    "Storage": ["Container Set", "Water Bottle", "Lunch Box"], "Decor": ["Wall Clock", "Table Lamp", "Photo Frame"],
    "Men": ["Cotton Shirt", "Denim Jeans", "Polo T-Shirt"], "Women": ["Kurta", "Saree", "Palazzo Set"], "Kids": ["Kids T-Shirt", "Kids Shorts"],
    "Footwear": ["Running Shoes", "Sandals", "Sneakers"], "Skincare": ["Face Wash", "Sunscreen", "Moisturiser"],
    "Haircare": ["Shampoo", "Hair Oil", "Conditioner"], "Makeup": ["Lipstick", "Compact", "Kajal"], "Fragrance": ["Perfume", "Body Mist"],
    "Fitness": ["Dumbbell Set", "Resistance Bands", "Skipping Rope"], "Outdoor": ["Backpack", "Camping Tent", "Trekking Pole"],
    "Team Sports": ["Cricket Bat", "Football", "Badminton Racket"], "Yoga": ["Yoga Mat", "Yoga Block"],
    "Books": ["Fiction Novel", "Self-help Book", "Exam Guide"], "Notebooks": ["Ruled Notebook", "Planner"],
    "Office": ["Gel Pen Pack", "Desk Organiser", "Stapler"], "Art": ["Colour Pencils", "Sketch Pad"],
}
MONTH_SEASON = np.array([0.90, 0.85, 0.92, 0.95, 0.97, 0.93, 0.95, 1.05, 1.08, 1.25, 1.30, 1.22])
SEGMENTS = ["Regular", "Premium", "Budget"]
CHANNELS_ACQ = ["Organic Search", "Paid Search", "Social Media", "Referral", "Email", "Offline Store"]
DEPTS = [("Sales", "Mumbai"), ("Marketing", "Bengaluru"), ("Engineering", "Bengaluru"), ("Human Resources", "Pune"),
         ("Finance", "Mumbai"), ("Operations", "Hyderabad"), ("Customer Support", "Chennai"), ("Data & Analytics", "Bengaluru")]
DEPT_TITLES = {
    "Sales": (["Sales Executive", "Senior Sales Executive", "Sales Manager", "Account Manager"], (25000, 85000)),
    "Marketing": (["Marketing Executive", "Content Specialist", "Performance Marketer", "Marketing Manager"], (28000, 95000)),
    "Engineering": (["Software Engineer", "Senior Software Engineer", "QA Engineer", "Engineering Manager"], (45000, 190000)),
    "Human Resources": (["HR Executive", "Recruiter", "HR Business Partner", "HR Manager"], (28000, 90000)),
    "Finance": (["Accountant", "Financial Analyst", "Senior Accountant", "Finance Manager"], (32000, 120000)),
    "Operations": (["Operations Executive", "Warehouse Supervisor", "Logistics Analyst", "Operations Manager"], (24000, 95000)),
    "Customer Support": (["Support Associate", "Senior Support Associate", "Team Lead", "Support Manager"], (20000, 70000)),
    "Data & Analytics": (["Data Analyst", "Senior Data Analyst", "BI Developer", "Analytics Manager"], (40000, 150000)),
}


def _names(rng, n):
    return rng.choice(FIRST, n), rng.choice(LAST, n)


def build_departments_employees(rng):
    dept = pd.DataFrame({"department_id": range(1, 9), "department_name": [d[0] for d in DEPTS], "location": [d[1] for d in DEPTS]})
    counts = [60, 30, 70, 14, 22, 50, 40, 14]  # 300
    rows, eid = [], 1
    heads = {}
    for did, (dname, _), cnt in zip(dept.department_id, DEPTS, counts):
        titles, (slo, shi) = DEPT_TITLES[dname]
        for k in range(cnt):
            tier = 3 if k == 0 else int(rng.choice([0, 1, 2, 3], p=[0.45, 0.30, 0.18, 0.07]))
            f, l = rng.choice(FIRST), rng.choice(LAST)
            hire = pd.Timestamp("2016-01-01") + pd.Timedelta(days=int(rng.integers(0, 365 * 9 + 200)))
            base = slo + (shi - slo) * (tier / 3) * rng.uniform(0.6, 1.0) + rng.uniform(0, 0.08) * (shi - slo)
            salary = int(round(base / 500) * 500)
            left = rng.random() < 0.16 and k != 0
            term = hire + pd.Timedelta(days=int(rng.integers(200, 1800))) if left else pd.NaT
            if left and term > pd.Timestamp("2025-12-31"):
                left, term = False, pd.NaT
            if k == 0:
                heads[did] = eid
            rows.append(dict(employee_id=eid, first_name=f, last_name=l, gender=rng.choice(["Male", "Female"], p=[0.56, 0.44]),
                             department_id=did, manager_id=None if k == 0 else heads[did], job_title=titles[tier],
                             hire_date=hire.date(), salary=salary, status="Left" if left else "Active",
                             termination_date=term.date() if left else None,
                             performance_rating=int(rng.choice([1, 2, 3, 4, 5], p=[0.04, 0.12, 0.45, 0.28, 0.11])),
                             email=f"{f.lower()}.{l.lower()}{eid}@shopsphere.example"))
            eid += 1
    emp = pd.DataFrame(rows)
    # make department heads report to the CEO-like first head (Sales head id 1)
    emp.loc[(emp.employee_id.isin(heads.values())) & (emp.employee_id != 1), "manager_id"] = 1
    emp["manager_id"] = emp.manager_id.astype("Int64")
    return dept, emp


def build_products(rng):
    rows, pid = [], 1
    n_per = {"Electronics": 28, "Home & Kitchen": 22, "Fashion": 24, "Beauty": 16, "Sports": 16, "Books & Stationery": 14}
    for cat, n in n_per.items():
        subs, brands, plo, phi, mlo, mhi = CATS[cat]
        for i in range(n):
            sub = subs[i % len(subs)]
            item = rng.choice(ITEMS[sub])
            brand = rng.choice(brands)
            price = float(np.exp(rng.uniform(np.log(plo), np.log(phi))))
            price = round(price / 10) * 10 - 1 if price > 200 else round(price)
            cost = round(price * (1 - rng.uniform(mlo, mhi)), 2)
            launch = pd.Timestamp("2021-01-01") + pd.Timedelta(days=int(rng.integers(0, 1200)))
            rows.append(dict(product_id=pid, product_name=f"{brand} {item} {pid:03d}", category=cat, subcategory=sub, brand=brand,
                             unit_cost=cost, unit_price=float(price), launch_date=launch.date(), is_active=bool(rng.random() > 0.05)))
            pid += 1
    return pd.DataFrame(rows)


def build_customers(rng, n=2000):
    cities = rng.choice(list(CITIES), n, p=CITY_W)
    f, l = _names(rng, n)
    seg = rng.choice(SEGMENTS, n, p=[0.55, 0.2, 0.25])
    signup = pd.to_datetime("2022-07-01") + pd.to_timedelta(rng.beta(1.3, 1.8, n) * 1250, unit="D").round("D")
    birth = pd.to_datetime("1965-01-01") + pd.to_timedelta(rng.integers(0, 365 * 40, n), unit="D")
    df = pd.DataFrame(dict(customer_id=np.arange(1, n + 1), first_name=f, last_name=l, gender=rng.choice(["Male", "Female"], n, p=[0.52, 0.48]),
                           birth_date=birth.date, city=cities, state=[CITIES[c][0] for c in cities], region=[CITIES[c][1] for c in cities],
                           signup_date=signup.date, segment=seg, acquisition_channel=rng.choice(CHANNELS_ACQ, n, p=[0.28, 0.22, 0.2, 0.12, 0.1, 0.08])))
    df["email"] = [f"{a.lower()}.{b.lower()}{i}@mail.example" for a, b, i in zip(df.first_name, df.last_name, df.customer_id)]
    # realistic NULLs for NULL-handling practice
    df.loc[rng.random(n) < 0.06, "email"] = None
    df.loc[rng.random(n) < 0.04, "birth_date"] = None
    df["signup_date"] = pd.to_datetime(df.signup_date).dt.date
    return df


def build_orders(rng, customers, products, employees, n_orders=12000):
    months = pd.period_range("2023-01", "2025-12", freq="M")
    growth = np.array([1.0 + 0.021 * i for i in range(len(months))])
    mw = np.array([MONTH_SEASON[m.month - 1] for m in months]) * growth
    mw = mw / mw.sum()
    mi = rng.choice(len(months), n_orders, p=mw)
    dates = []
    for m in mi:
        p = months[m]
        d = int(rng.integers(1, p.days_in_month + 1))
        dates.append(pd.Timestamp(year=p.year, month=p.month, day=d))
    dates = pd.to_datetime(dates)
    # customer activity: gamma weights -> repeat customers, but only after signup
    act = rng.gamma(0.6, 1.0, len(customers))
    seg_boost = customers.segment.map({"Premium": 2.2, "Regular": 1.0, "Budget": 0.7}).values
    w = act * seg_boost
    cust_ids, order_dates = [], []
    signup = pd.to_datetime(customers.signup_date).values
    for d in dates:
        ok = signup <= np.datetime64(d)
        ww = w * ok
        cid = rng.choice(len(customers), p=ww / ww.sum())
        cust_ids.append(int(customers.customer_id.iloc[cid]))
        order_dates.append(d)
    orders = pd.DataFrame(dict(customer_id=cust_ids, order_date=order_dates)).sort_values("order_date").reset_index(drop=True)
    orders.insert(0, "order_id", np.arange(1001, 1001 + len(orders)))
    ch = rng.choice(["Website", "Mobile App", "Marketplace", "Store"], len(orders), p=[0.30, 0.34, 0.20, 0.16])
    orders["channel"] = ch
    sales_reps = employees[(employees.department_id == 1) & (employees.status == "Active")].employee_id.values
    orders["employee_id"] = [int(rng.choice(sales_reps)) if c == "Store" or (c == "Marketplace" and rng.random() < 0.3) else None for c in ch]
    orders["employee_id"] = orders.employee_id.astype("Int64")
    ship_days = rng.integers(1, 8, len(orders))
    orders["ship_date"] = orders.order_date + pd.to_timedelta(ship_days, unit="D")
    status = rng.choice(["Delivered", "Cancelled", "Returned"], len(orders), p=[0.90, 0.05, 0.05])
    recent = orders.order_date >= "2025-12-20"
    status = np.where(recent, np.where(rng.random(len(orders)) < 0.6, "Shipped", "Delivered"), status)
    orders["status"] = status
    orders.loc[orders.status == "Cancelled", "ship_date"] = pd.NaT
    orders["shipping_cost"] = np.where(rng.random(len(orders)) < 0.45, 0, rng.choice([49, 79, 99, 149], len(orders)))
    orders["order_date"] = orders.order_date.dt.date
    orders["ship_date"] = orders.ship_date.dt.date
    return orders


def build_sales_lines(rng, orders, products):
    cat_p = np.array([CAT_W[c] for c in products.category])
    pw = cat_p / cat_p.sum()
    # cheaper products sell more often
    pw = pw * (1 / np.sqrt(products.unit_price.values))
    pw /= pw.sum()
    rows, sid = [], 1
    for o in orders.itertuples():
        k = int(rng.choice([1, 2, 3, 4, 5], p=[0.50, 0.28, 0.13, 0.06, 0.03]))
        pids = rng.choice(products.product_id.values, k, replace=False, p=pw)
        month = pd.Timestamp(o.order_date).month
        disc_p = [0.45, 0.2, 0.18, 0.12, 0.05] if month not in (10, 11, 12) else [0.2, 0.15, 0.25, 0.2, 0.2]
        for pid in pids:
            price = products.set_index("product_id").loc[pid, "unit_price"]
            qty = int(rng.choice([1, 2, 3], p=[0.82, 0.14, 0.04])) if price < 5000 else 1
            rows.append(dict(sale_id=sid, order_id=o.order_id, product_id=int(pid), quantity=qty, unit_price=float(price),
                             discount_pct=int(rng.choice([0, 5, 10, 15, 20], p=disc_p))))
            sid += 1
    return pd.DataFrame(rows)


def build_payments(rng, orders, sales):
    sales = sales.copy()
    sales["line_total"] = sales.quantity * sales.unit_price * (1 - sales.discount_pct / 100)
    totals = sales.groupby("order_id").line_total.sum().round(2)
    rows, pid = [], 1
    for o in orders.itertuples():
        amt = round(float(totals[o.order_id]) + float(o.shipping_cost), 2)
        method = rng.choice(["UPI", "Credit Card", "Debit Card", "Net Banking", "COD", "Wallet"], p=[0.38, 0.2, 0.15, 0.08, 0.13, 0.06])
        pdate = pd.Timestamp(o.order_date) + pd.Timedelta(days=int(rng.integers(0, 2)))
        if o.status == "Cancelled":
            if rng.random() < 0.35:
                rows.append(dict(payment_id=pid, order_id=o.order_id, payment_date=pdate.date(), method=method, amount=amt, status="Failed"))
                pid += 1
            continue
        st = "Refunded" if o.status == "Returned" else "Success"
        rows.append(dict(payment_id=pid, order_id=o.order_id, payment_date=pdate.date(), method=method, amount=amt, status=st))
        pid += 1
    return pd.DataFrame(rows)


def build_inventory(rng, products):
    rows, iid = [], 1
    for p in products.itertuples():
        for wh in rng.choice(["Mumbai WH", "Delhi WH", "Bengaluru WH", "Kolkata WH"], int(rng.integers(1, 4)), replace=False):
            reorder = int(rng.choice([20, 30, 50, 80]))
            qty = int(max(0, rng.normal(reorder * 2.2, reorder * 1.1)))
            rows.append(dict(inventory_id=iid, product_id=p.product_id, warehouse=wh, stock_qty=qty, reorder_level=reorder,
                             last_restock_date=(pd.Timestamp("2025-12-31") - pd.Timedelta(days=int(rng.integers(1, 120)))).date()))
            iid += 1
    return pd.DataFrame(rows)


# ----------------------------------------------------------------- flat datasets
def flat_sales(orders, sales, customers, products, employees):
    d = (sales.merge(orders, on="order_id").merge(customers[["customer_id", "city", "state", "region", "segment"]], on="customer_id")
         .merge(products[["product_id", "product_name", "category", "subcategory", "unit_cost"]], on="product_id"))
    d = d[d.status != "Cancelled"].copy()
    d["revenue"] = (d.quantity * d.unit_price * (1 - d.discount_pct / 100)).round(2)
    d["cost"] = (d.quantity * d.unit_cost).round(2)
    d["profit"] = (d.revenue - d.cost).round(2)
    rep = employees.set_index("employee_id")
    d["sales_rep"] = d.employee_id.map(lambda x: f"{rep.loc[int(x), 'first_name']} {rep.loc[int(x), 'last_name']}" if pd.notna(x) else "Online (no rep)")
    out = d[["order_id", "order_date", "customer_id", "region", "state", "city", "channel", "sales_rep", "category", "subcategory", "product_name",
             "quantity", "unit_price", "discount_pct", "revenue", "cost", "profit", "status"]].sort_values(["order_date", "order_id"])
    return out.rename(columns=lambda c: c)


def hr_attrition(rng, n=1500):
    dept = rng.choice(["Sales", "Research & Development", "Human Resources", "Operations", "Finance", "Analytics"], n, p=[0.28, 0.30, 0.06, 0.18, 0.08, 0.10])
    role_map = {"Sales": ["Sales Executive", "Sales Manager", "Account Manager"], "Research & Development": ["Engineer", "Senior Engineer", "Research Scientist"],
                "Human Resources": ["HR Executive", "HR Manager"], "Operations": ["Operations Executive", "Operations Manager", "Logistics Analyst"],
                "Finance": ["Accountant", "Financial Analyst"], "Analytics": ["Data Analyst", "BI Developer", "Analytics Manager"]}
    role = [rng.choice(role_map[d]) for d in dept]
    age = np.clip(rng.normal(37, 8, n), 20, 60).astype(int)
    tenure = np.clip((age - 21) * rng.beta(1.5, 3.2, n), 0, 30).round(1)
    income = np.clip(18000 + tenure * 2500 + rng.normal(0, 9000, n) + np.array([35000 if "Manager" in r else 0 for r in role]), 15000, 200000).round(-2)
    overtime = rng.random(n) < 0.28
    sat = rng.choice([1, 2, 3, 4], n, p=[0.19, 0.2, 0.31, 0.30])
    dist = rng.integers(1, 40, n)
    perf = rng.choice([1, 2, 3, 4], n, p=[0.03, 0.12, 0.65, 0.20])
    logit = -1.9 + 1.1 * overtime - 0.45 * (sat - 2.5) - 0.00002 * (income - 50000) - 0.07 * tenure + 0.015 * (dist - 20) + 0.4 * (age < 28)
    attr = rng.random(n) < 1 / (1 + np.exp(-logit))
    hire = pd.Timestamp("2025-12-31") - pd.to_timedelta((tenure * 365).astype(int), unit="D")
    f, l = _names(rng, n)
    df = pd.DataFrame(dict(employee_id=np.arange(5001, 5001 + n), age=age, gender=rng.choice(["Male", "Female"], n, p=[0.58, 0.42]),
                           marital_status=rng.choice(["Single", "Married", "Divorced"], n, p=[0.32, 0.5, 0.18]),
                           education=rng.choice(["High School", "Bachelor", "Master", "PhD"], n, p=[0.12, 0.55, 0.28, 0.05]),
                           department=dept, job_role=role, hire_date=hire.date, years_at_company=tenure, monthly_income=income,
                           overtime=np.where(overtime, "Yes", "No"), job_satisfaction=sat, performance_rating=perf,
                           distance_from_home_km=dist, attrition=np.where(attr, "Yes", "No")))
    return df


def churn_data(rng, n=5000):
    contract = rng.choice(["Month-to-month", "One year", "Two year"], n, p=[0.55, 0.25, 0.20])
    plan = rng.choice(["Basic", "Standard", "Premium"], n, p=[0.35, 0.40, 0.25])
    base = pd.Series(plan).map({"Basic": 499, "Standard": 799, "Premium": 1199}).values
    monthly = (base + rng.choice([0, 100, 200], n, p=[0.6, 0.25, 0.15])).astype(float)
    tenure = np.where(contract == "Month-to-month", rng.integers(1, 40, n), rng.integers(6, 72, n))
    tickets = rng.poisson(np.where(contract == "Month-to-month", 1.6, 0.8))
    login = np.clip(rng.exponential(12, n), 0, 90).astype(int)
    autopay = rng.random(n) < 0.45
    logit = (-1.0 + 1.3 * (contract == "Month-to-month") - 0.9 * (contract == "Two year") - 0.035 * tenure + 0.22 * tickets
             + 0.02 * login + 0.0006 * (monthly - 800) - 0.6 * autopay)
    ch = rng.random(n) < 1 / (1 + np.exp(-logit))
    reasons = np.array(["Price too high", "Poor customer support", "Found a competitor", "Low usage", "Technical issues", "Moved / no longer needed"])
    rp = np.array([0.25, 0.20, 0.22, 0.15, 0.10, 0.08])
    reason = [rng.choice(reasons, p=rp) if c else None for c in ch]
    sd = pd.Timestamp("2025-12-31") - pd.to_timedelta(tenure * 30, unit="D")
    return pd.DataFrame(dict(customer_id=[f"C{100000 + i}" for i in range(n)], gender=rng.choice(["Male", "Female"], n), senior_citizen=rng.random(n) < 0.14,
                             city=rng.choice(list(CITIES), n, p=CITY_W), start_date=sd.date, tenure_months=tenure, contract=contract, plan=plan,
                             payment_method=np.where(autopay, "Auto-pay", rng.choice(["Manual UPI", "Card", "Net Banking"], n)),
                             monthly_charges=monthly, total_charges=(monthly * tenure).round(2), support_tickets_6m=tickets,
                             days_since_last_login=login, churned=np.where(ch, "Yes", "No"), churn_reason=reason))


def retail_store(rng):
    stores = {"S01 Mumbai Andheri": 1.25, "S02 Delhi Saket": 1.15, "S03 Bengaluru Indiranagar": 1.2, "S04 Chennai T Nagar": 0.95,
              "S05 Kolkata Park Street": 0.85, "S06 Pune Koregaon": 0.9, "S07 Hyderabad Banjara": 1.0, "S08 Jaipur MI Road": 0.7}
    cats = {"Grocery": (260, 0.14), "Apparel": (900, 0.38), "Electronics": (3200, 0.12), "Home": (700, 0.30), "Beauty": (450, 0.42)}
    rows = []
    days = pd.date_range("2025-01-01", "2025-12-31")
    for s, sf in stores.items():
        for d in days:
            seas = MONTH_SEASON[d.month - 1] * (1.18 if d.weekday() >= 5 else 1.0)
            foot = int(max(50, rng.normal(420 * sf * seas, 45)))
            for c, (price, mg) in cats.items():
                conv = {"Grocery": 0.34, "Apparel": 0.12, "Electronics": 0.035, "Home": 0.07, "Beauty": 0.10}[c]
                units = int(max(0, rng.normal(foot * conv * 0.9, foot * conv * 0.25)))
                rev = round(units * price * rng.uniform(0.92, 1.08), 2)
                rows.append(dict(date=d.date(), store=s, category=c, footfall=foot, units_sold=units, revenue=rev, cogs=round(rev * (1 - mg), 2)))
    df = pd.DataFrame(rows)
    df["day_of_week"] = pd.to_datetime(df.date).dt.day_name()
    return df


def financial_monthly(rng):
    units = {"Retail Stores": (5.2e6, 0.62), "E-commerce": (4.1e6, 0.66), "Marketplace": (2.2e6, 0.74), "B2B Sales": (1.6e6, 0.70)}
    rows = []
    for m_idx, m in enumerate(pd.period_range("2023-01", "2025-12", freq="M")):
        for u, (base, cogs_pct) in units.items():
            g = (1 + (0.016 if u != "Retail Stores" else 0.008)) ** m_idx
            rev = base * g * MONTH_SEASON[m.month - 1] * rng.uniform(0.95, 1.05)
            cogs = rev * cogs_pct * rng.uniform(0.98, 1.02)
            mk = rev * rng.uniform(0.05, 0.09)
            sal = base * 0.11 * (1 + 0.004 * m_idx)
            rent = base * 0.05
            other = rev * rng.uniform(0.02, 0.04)
            rows.append(dict(month=f"{m.year}-{m.month:02d}-01", business_unit=u, revenue=round(rev), cogs=round(cogs), marketing=round(mk),
                             salaries=round(sal), rent=round(rent), other_opex=round(other),
                             budget_revenue=round(base * g * MONTH_SEASON[m.month - 1] * 1.02)))
    df = pd.DataFrame(rows)
    df["gross_profit"] = df.revenue - df.cogs
    df["operating_profit"] = df.gross_profit - df.marketing - df.salaries - df.rent - df.other_opex
    return df


def ecommerce_sessions(rng, n=20000):
    ch = rng.choice(["Organic Search", "Paid Search", "Social Media", "Email", "Direct", "Referral"], n, p=[0.28, 0.22, 0.18, 0.1, 0.15, 0.07])
    dev = rng.choice(["Mobile", "Desktop", "Tablet"], n, p=[0.66, 0.29, 0.05])
    base_view = pd.Series(ch).map({"Organic Search": .72, "Paid Search": .66, "Social Media": .55, "Email": .8, "Direct": .78, "Referral": .7}).values
    p_view = base_view
    view = rng.random(n) < p_view
    cart = view & (rng.random(n) < np.where(dev == "Desktop", 0.30, 0.22))
    chk = cart & (rng.random(n) < np.where(dev == "Mobile", 0.52, 0.64))
    buy = chk & (rng.random(n) < np.where(dev == "Mobile", 0.68, 0.78))
    dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
    val = np.where(buy, np.round(np.exp(rng.normal(7.2, 0.7, n)), 0), 0)
    return pd.DataFrame(dict(session_id=[f"S{200000 + i}" for i in range(n)], session_date=dates.date, channel=ch, device=dev,
                             pages_viewed=np.where(view, rng.integers(2, 14, n), 1), viewed_product=view.astype(int), added_to_cart=cart.astype(int),
                             started_checkout=chk.astype(int), purchased=buy.astype(int), order_value=val, new_visitor=(rng.random(n) < 0.58).astype(int))).sort_values("session_date")


def marketing(rng, n=72):
    chans = {"Google Search": (40, 0.045, 0.05), "Facebook/Instagram": (22, 0.012, 0.03), "YouTube": (15, 0.006, 0.02), "Email": (10, 0.03, 0.035),
             "Influencer": (35, 0.01, 0.022), "Affiliate": (14, 0.02, 0.05)}
    rows = []
    for i in range(n):
        ch = list(chans)[i % len(chans)]
        cpc, ctr, cvr = chans[ch]
        start = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 330)))
        dur = int(rng.integers(14, 45))
        spend = float(rng.uniform(8000, 45000))
        clicks = int(spend / (cpc * rng.uniform(0.7, 1.4)))
        impr = int(clicks / (ctr * rng.uniform(0.6, 1.5)))
        leads = int(clicks * rng.uniform(0.06, 0.16))
        conv = int(clicks * cvr * rng.uniform(0.5, 1.5))
        aov = rng.uniform(1400, 3200)
        rows.append(dict(campaign_id=f"CMP{1000 + i}", campaign_name=f"{ch.split('/')[0]} {['Festive', 'Summer', 'Launch', 'Retarget', 'Brand', 'Clearance'][i % 6]} {start.strftime('%b%y')}",
                         channel=ch, start_date=start.date(), end_date=(start + pd.Timedelta(days=dur)).date(), spend=round(spend), impressions=impr,
                         clicks=clicks, leads=leads, conversions=conv, revenue=round(conv * aov), new_customers=int(conv * rng.uniform(0.35, 0.85))))
    return pd.DataFrame(rows)


def customers_excel(customers, orders, sales):
    s = sales.copy()
    s["amt"] = s.quantity * s.unit_price * (1 - s.discount_pct / 100)
    o = orders[orders.status != "Cancelled"].merge(s.groupby("order_id").amt.sum().rename("amt"), on="order_id")
    g = o.groupby("customer_id").agg(total_orders=("order_id", "count"), total_spend=("amt", "sum"), first_order=("order_date", "min"), last_order=("order_date", "max")).reset_index()
    d = customers.drop(columns=["email"]).merge(g, on="customer_id", how="left")
    d["total_orders"] = d.total_orders.fillna(0).astype(int)
    d["total_spend"] = d.total_spend.fillna(0).round(2)
    d["loyalty_points"] = (d.total_spend / 100).astype(int)
    d["age"] = ((pd.Timestamp("2025-12-31") - pd.to_datetime(d.birth_date)).dt.days / 365.25).round(0)
    return d


# ----------------------------------------------------------------- messy datasets
def make_messy(rng, flat, customers, hr):
    log = {}
    # --- messy sales
    m = flat.sample(1500, random_state=7).reset_index(drop=True)[["order_id", "order_date", "customer_id", "region", "category", "product_name", "quantity", "unit_price", "discount_pct", "revenue"]].copy()
    m["order_date"] = m.order_date.astype(str)
    idx = rng.choice(len(m), 150, replace=False)
    m.loc[idx[:75], "order_date"] = pd.to_datetime(m.loc[idx[:75], "order_date"]).dt.strftime("%d/%m/%Y")
    m.loc[idx[75:], "order_date"] = pd.to_datetime(m.loc[idx[75:], "order_date"]).dt.strftime("%b %d, %Y")
    log["messy_sales: mixed date formats (dd/mm/yyyy and 'Mon dd, yyyy')"] = 150
    ix = rng.choice(len(m), 120, replace=False)
    m.loc[ix[:60], "region"] = m.loc[ix[:60], "region"].str.lower()
    m.loc[ix[60:], "region"] = " " + m.loc[ix[60:], "region"].str.upper() + "  "
    log["messy_sales: region inconsistent case / extra spaces"] = 120
    ix = rng.choice(len(m), 60, replace=False)
    m.loc[ix, "category"] = m.loc[ix, "category"].replace({"Home & Kitchen": "Home and Kitchen", "Books & Stationery": "Books&Stationery", "Electronics": "Electronic"})
    log["messy_sales: category typos / variants (only rows where a variant mapping exists)"] = int((m.category.isin(["Home and Kitchen", "Books&Stationery", "Electronic"])).sum())
    m["unit_price"] = m.unit_price.astype(object)
    m["discount_pct"] = m.discount_pct.astype(object)
    m["quantity"] = m.quantity.astype(float)
    m["category"] = m.category.astype(object)
    m["region"] = m.region.astype(object)
    ix = rng.choice(len(m), 40, replace=False)
    m.loc[ix, "unit_price"] = ["Rs. " + format(float(v), ",.0f") for v in m.loc[ix, "unit_price"]]
    log["messy_sales: unit_price stored as text like 'Rs. 1,299'"] = 40
    ix = rng.choice(len(m), 45, replace=False)
    m.loc[ix, "quantity"] = np.nan
    log["messy_sales: missing quantity"] = 45
    ix = rng.choice(len(m), 6, replace=False)
    m.loc[ix, "quantity"] = [-1, -2, 0, 99, 150, 250]
    log["messy_sales: impossible/outlier quantity (-1,-2,0,99,150,250)"] = 6
    ix = rng.choice(len(m), 30, replace=False)
    m.loc[ix, "discount_pct"] = "N/A"
    log["messy_sales: discount_pct = 'N/A' text"] = 30
    dup = m.sample(55, random_state=3)
    m = pd.concat([m, dup], ignore_index=True).sample(frac=1, random_state=5).reset_index(drop=True)
    log["messy_sales: exact duplicate rows"] = 55
    # --- messy customers
    c = customers.sample(900, random_state=9).reset_index(drop=True)[["customer_id", "first_name", "last_name", "gender", "birth_date", "city", "email", "signup_date", "segment"]].copy()
    c["birth_date"] = c.birth_date.astype(object)
    ix = rng.choice(len(c), 90, replace=False)
    c.loc[ix[:45], "first_name"] = c.loc[ix[:45], "first_name"].str.upper()
    c.loc[ix[45:], "first_name"] = c.loc[ix[45:], "first_name"].str.lower()
    log["messy_customers: first_name inconsistent case"] = 90
    ix = rng.choice(len(c), 70, replace=False)
    c.loc[ix, "gender"] = rng.choice(["M", "F", "male", "female", "Not specified"], 70)
    log["messy_customers: gender coded inconsistently (M/F/male/female/Not specified)"] = 70
    ix = rng.choice(len(c), 60, replace=False)
    c.loc[ix, "email"] = c.loc[ix, "email"].astype(str).str.replace("@", "", regex=False)
    log["messy_customers: invalid email (missing @)"] = 60
    ix = rng.choice(len(c), 25, replace=False)
    c.loc[ix, "birth_date"] = ["1900-01-01", "2030-05-05", "1899-12-31", "2027-01-01", "0000-00-00"] * 5
    log["messy_customers: impossible birth dates (1900, future, 0000)"] = 25
    ix = rng.choice(len(c), 80, replace=False)
    c.loc[ix, "city"] = c.loc[ix, "city"].replace({"Bengaluru": "Bangalore", "Mumbai": "Bombay", "Kolkata": "Calcutta", "Chennai": "Madras"})
    log["messy_customers: old/alternate city names (only where applicable)"] = int(c.city.isin(["Bangalore", "Bombay", "Calcutta", "Madras"]).sum())
    dup = c.sample(30, random_state=4).copy()
    dup["first_name"] = dup.first_name.str.upper()
    c = pd.concat([c, dup], ignore_index=True).sample(frac=1, random_state=8).reset_index(drop=True)
    log["messy_customers: near-duplicate customers (same customer_id, different case)"] = 30
    # --- messy hr
    h = hr.sample(1000, random_state=11).reset_index(drop=True).copy()
    h["monthly_income"] = h.monthly_income.astype(object)
    h["job_satisfaction"] = h.job_satisfaction.astype(float)
    h["overtime"] = h.overtime.astype(object)
    h["department"] = h.department.astype(object)
    ix = rng.choice(len(h), 50, replace=False)
    h.loc[ix, "monthly_income"] = ["INR " + format(int(v), ",") for v in h.loc[ix, "monthly_income"]]
    log["messy_hr: monthly_income stored as text 'INR 45,000'"] = 50
    ix = rng.choice(len(h), 40, replace=False)
    h.loc[ix, "age"] = rng.choice([-1, 0, 5, 150, 999], 40)
    log["messy_hr: impossible ages (-1,0,5,150,999)"] = 40
    ix = rng.choice(len(h), 60, replace=False)
    h.loc[ix, "overtime"] = rng.choice(["Y", "N", "yes", "no", "TRUE"], 60)
    log["messy_hr: overtime coded inconsistently"] = 60
    ix = rng.choice(len(h), 55, replace=False)
    h.loc[ix, "job_satisfaction"] = np.nan
    log["messy_hr: missing job_satisfaction"] = 55
    ix = rng.choice(len(h), 35, replace=False)
    h.loc[ix, "department"] = h.loc[ix, "department"].replace({"Research & Development": "R&D", "Human Resources": "HR"})
    log["messy_hr: department aliases (R&D, HR) where applicable"] = int(h.department.isin(["R&D", "HR"]).sum())
    return m, c, h, log


def build_all(out: Path = OUT) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    dept, emp = build_departments_employees(rng)
    prod = build_products(rng)
    cust = build_customers(rng)
    orders = build_orders(rng, cust, prod, emp)
    sales = build_sales_lines(rng, orders, prod)
    pay = build_payments(rng, orders, sales)
    inv = build_inventory(rng, prod)
    flat = flat_sales(orders, sales, cust, prod, emp)
    hr = hr_attrition(rng)
    churn = churn_data(rng)
    retail = retail_store(rng)
    fin = financial_monthly(rng)
    eco = ecommerce_sessions(rng)
    mkt = marketing(rng)
    cx = customers_excel(cust, orders, sales)
    messy_s, messy_c, messy_h, log = make_messy(rng, flat, cust, hr)

    files = {
        "departments": dept, "employees": emp, "products": prod, "customers": cust, "orders": orders, "sales": sales, "payments": pay, "inventory": inv,
        "sales_flat": flat, "customers_profile": cx, "hr_attrition": hr, "churn": churn, "retail_store_daily": retail, "financial_monthly": fin,
        "ecommerce_sessions": eco, "marketing_campaigns": mkt, "messy_sales": messy_s, "messy_customers": messy_c, "messy_hr": messy_h,
    }
    for name, df in files.items():
        df.to_csv(out / f"{name}.csv", index=False)
    (out / "messy_issue_log.json").write_text(json.dumps(log, indent=2), encoding="utf-8")
    return {k: len(v) for k, v in files.items()}


if __name__ == "__main__":
    for k, v in build_all().items():
        print(f"{k:22s}{v:>8,d} rows")
