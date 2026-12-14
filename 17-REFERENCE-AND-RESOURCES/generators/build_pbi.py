"""PHASE 6b: Power BI lessons, 4 project guides (with python-computed checksums), 52 exercises, DAX/M files."""
import lessonlib as L
from lessons_pbi import LESSONS
ROOT = L.ROOT; OUT = ROOT / "05-POWER-BI"
for d in ("projects", "dax", "powerquery", "exercises", "answers"): (OUT / d).mkdir(exist_ok=True)
made = L.build_module(LESSONS)
F = "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv',parse_dates=['order_date']); v=f[f.status!='Cancelled']; c=pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv'); p=pd.read_csv(D+'../../05-POWER-BI/data/dim_product.csv'); x=v.merge(c[['customer_id','region','segment']],on='customer_id').merge(p[['product_id','category','product_name']],on='product_id')\n"
NV = "> **Validation status:** Not validated in Power BI Desktop (not available when this repo was built). The data files, M and DAX were written carefully, and every *checksum* value below was computed independently in Python from the same CSVs - if your report shows a different number, you have a model/DAX/filter mistake to find.\n"
def py(code): return L.run_py(F + code)

# ------------------------------------------------------------------ DAX files
SALES_DAX = '''// ===== Project 3: Sales dashboard measures (table: _Measures) =====
Net Revenue = CALCULATE(SUM(fact_sales[net_revenue]), fact_sales[status] <> "Cancelled")
Gross Revenue = CALCULATE(SUM(fact_sales[gross_revenue]), fact_sales[status] <> "Cancelled")
Discount Amount = CALCULATE(SUM(fact_sales[discount_amount]), fact_sales[status] <> "Cancelled")
Total Cost = CALCULATE(SUM(fact_sales[cost]), fact_sales[status] <> "Cancelled")
Total Profit = [Net Revenue] - [Total Cost]
Profit Margin % = DIVIDE([Total Profit], [Net Revenue])
Orders = CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> "Cancelled")
Units Sold = CALCULATE(SUM(fact_sales[quantity]), fact_sales[status] <> "Cancelled")
Average Order Value = DIVIDE([Net Revenue], [Orders])
Customers = CALCULATE(DISTINCTCOUNT(fact_sales[customer_id]), fact_sales[status] <> "Cancelled")
Return Rate % =
VAR Valid = CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> "Cancelled")
VAR Returned = CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] = "Returned")
RETURN DIVIDE(Returned, Valid)
Revenue YTD = TOTALYTD([Net Revenue], dim_date[date])
Revenue PY = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))
Revenue YoY % = DIVIDE([Net Revenue] - [Revenue PY], [Revenue PY])
Revenue % of Total = DIVIDE([Net Revenue], CALCULATE([Net Revenue], REMOVEFILTERS(dim_product)))
Category Rank = RANKX(ALL(dim_product[category]), [Net Revenue], , DESC, Dense)
Margin Status = SWITCH(TRUE(), [Profit Margin %] >= 0.30, "Healthy", [Profit Margin %] >= 0.20, "Watch", "Low")
'''
HR_DAX = '''// ===== Project 5: HR analytics measures (table: hr_attrition, no date relationship needed) =====
Headcount = COUNTROWS(hr_attrition)
Leavers = CALCULATE(COUNTROWS(hr_attrition), hr_attrition[attrition] = "Yes")
Attrition % = DIVIDE([Leavers], [Headcount])
Avg Income = AVERAGE(hr_attrition[monthly_income])
Median Income = MEDIAN(hr_attrition[monthly_income])
Avg Tenure (yrs) = AVERAGE(hr_attrition[years_at_company])
Overtime % = DIVIDE(CALCULATE(COUNTROWS(hr_attrition), hr_attrition[overtime] = "Yes"), [Headcount])
Female % = DIVIDE(CALCULATE(COUNTROWS(hr_attrition), hr_attrition[gender] = "Female"), [Headcount])
Attrition % Overtime = CALCULATE([Attrition %], hr_attrition[overtime] = "Yes")
Attrition % No Overtime = CALCULATE([Attrition %], hr_attrition[overtime] = "No")
Hires = COUNTROWS(hr_attrition)  // use with hire_year on the axis
Age Band = SWITCH(TRUE(), hr_attrition[age] < 30, "<30", hr_attrition[age] < 40, "30-39", hr_attrition[age] < 50, "40-49", "50+")  // calculated column
Tenure Band = SWITCH(TRUE(), hr_attrition[years_at_company] < 2, "0-2", hr_attrition[years_at_company] < 5, "2-5", hr_attrition[years_at_company] < 10, "5-10", "10+")  // calculated column
Hire Year = YEAR(hr_attrition[hire_date])  // calculated column
'''
CH_DAX = '''// ===== Project 6: Churn dashboard measures (table: churn) =====
Customers = COUNTROWS(churn)
Churned = CALCULATE(COUNTROWS(churn), churn[churned] = "Yes")
Churn % = DIVIDE([Churned], [Customers])
Retention % = 1 - [Churn %]
Monthly Revenue at Risk = CALCULATE(SUM(churn[monthly_charges]), churn[churned] = "Yes")
Avg Tenure = AVERAGE(churn[tenure_months])
Avg Tickets = AVERAGE(churn[support_tickets_6m])
High Risk Customers = CALCULATE(COUNTROWS(churn), churn[churned] = "No", churn[contract] = "Month-to-month", churn[support_tickets_6m] >= 3)
Churn % Month-to-month = CALCULATE([Churn %], churn[contract] = "Month-to-month")
Tenure Band = SWITCH(TRUE(), churn[tenure_months] < 6, "0-5", churn[tenure_months] < 12, "6-11", churn[tenure_months] < 24, "12-23", "24+")  // calculated column
'''
MK_DAX = '''// ===== Project 7: Marketing campaigns measures (table: marketing_campaigns) =====
Spend = SUM(marketing_campaigns[spend])
Revenue = SUM(marketing_campaigns[revenue])
Clicks = SUM(marketing_campaigns[clicks])
Impressions = SUM(marketing_campaigns[impressions])
Conversions = SUM(marketing_campaigns[conversions])
CTR % = DIVIDE([Clicks], [Impressions])
Conversion Rate % = DIVIDE([Conversions], [Clicks])
CPC = DIVIDE([Spend], [Clicks])
CAC = DIVIDE([Spend], SUM(marketing_campaigns[new_customers]))
ROAS = DIVIDE([Revenue], [Spend])
ROI % = DIVIDE([Revenue] - [Spend], [Spend])
Cost per Conversion = DIVIDE([Spend], [Conversions])
'''
for name, txt in (("sales_measures.dax", SALES_DAX), ("hr_measures.dax", HR_DAX), ("churn_measures.dax", CH_DAX), ("marketing_measures.dax", MK_DAX)):
    (OUT / "dax" / name).write_text(txt, encoding="utf-8")
M_FILES = {
"01_fact_sales.m": '''let
    // Change the folder path to where you cloned the repo
    Source   = Csv.Document(File.Contents("C:\\\\data-analyst-zero-to-industry\\\\05-POWER-BI\\\\data\\\\fact_sales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed    = Table.TransformColumnTypes(Promoted, {{"sale_id", Int64.Type}, {"order_id", Int64.Type}, {"order_date", type date}, {"customer_id", Int64.Type}, {"product_id", Int64.Type}, {"employee_id", Int64.Type}, {"channel", type text}, {"status", type text}, {"quantity", Int64.Type}, {"unit_price", type number}, {"discount_pct", Int64.Type}, {"gross_revenue", type number}, {"discount_amount", type number}, {"net_revenue", type number}, {"cost", type number}, {"profit", type number}})
in
    Typed''',
"02_dim_date.m": '''let
    Source = Csv.Document(File.Contents("C:\\\\data-analyst-zero-to-industry\\\\05-POWER-BI\\\\data\\\\dim_date.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"date", type date}, {"year", Int64.Type}, {"month_num", Int64.Type}, {"week_of_year", Int64.Type}, {"is_weekend", type logical}})
in
    Typed''',
"03_hr_attrition_clean.m": '''let
    Source = Csv.Document(File.Contents("C:\\\\data-analyst-zero-to-industry\\\\05-POWER-BI\\\\data\\\\hr_attrition.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"employee_id", Int64.Type}, {"age", Int64.Type}, {"hire_date", type date}, {"years_at_company", type number}, {"monthly_income", type number}, {"job_satisfaction", Int64.Type}, {"performance_rating", Int64.Type}, {"distance_from_home_km", Int64.Type}}),
    HireYear = Table.AddColumn(Typed, "hire_year", each Date.Year([hire_date]), Int64.Type)
in
    HireYear''',
"04_churn_clean.m": '''let
    Source = Csv.Document(File.Contents("C:\\\\data-analyst-zero-to-industry\\\\05-POWER-BI\\\\data\\\\churn.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"tenure_months", Int64.Type}, {"monthly_charges", type number}, {"total_charges", type number}, {"support_tickets_6m", Int64.Type}, {"days_since_last_login", Int64.Type}, {"start_date", type date}}),
    NoReason = Table.ReplaceValue(Typed, null, "Still active", Replacer.ReplaceValue, {"churn_reason"})
in
    NoReason''',
}
for n, t in M_FILES.items(): (OUT / "powerquery" / n).write_text(t, encoding="utf-8")

# ------------------------------------------------------------------ project guides
def guide(fname, title, problem, reqs, tables, rels, dax_file, dax_desc, pages, checks, insights_code, insights_note, extra=""):
    chk = "\n".join(f"| {n} | `{out}` |" for n, out in ((a, py(b).replace("\n", " / ")) for a, b in checks))
    ins = py(insights_code)
    md = f"""# {title}

{NV}
## Problem statement
{problem}

## Business requirements
{reqs}

## Data (already prepared in `05-POWER-BI/data/`)
{tables}

## Data model
{rels}

## Power Query
M scripts are in `powerquery/`. Load with `Home > Get data > Blank Query > Advanced Editor`, paste, change the folder path, then Close & Apply.

## DAX measures
File: [`dax/{dax_file}`](../dax/{dax_file}). {dax_desc}

## Report pages and visuals
{pages}

## Checksums - what your report must show (computed independently in Python)
| Check | Expected |
|---|---|
{chk}

## Insights (from the data, computed independently)
```text
{ins}
```
{insights_note}

{extra}
## Publishing notes
Publish to a workspace (Home > Publish), set scheduled refresh (needs a gateway if files are local), add RLS if regional managers should see only their data, and export a PDF/PNG of each page for your portfolio README (screenshots cannot be generated without Power BI Desktop - take them yourself).

## Interview discussion questions
1. Why did you model the data as a star schema?  2. Explain one measure line by line.  3. How did you validate your numbers?  4. What would you do if the totals did not match the source?  5. What recommendation would you give the business and why?
"""
    (OUT / "projects" / fname).write_text(md, encoding="utf-8")

guide("project_A_sales_dashboard.md", "Power BI Project A: Sales Performance Dashboard (Industry Project 3)",
 "ShopSphere's leadership wants one interactive report showing revenue, orders, average order value, profit, regional/product performance and date and category filters.",
 "- KPIs: Total revenue, Orders, AOV, Profit, Margin %, Return rate\n- Monthly sales trend with YoY comparison\n- Regional and product performance\n- Profit analysis by category\n- Filters: Year, Month, Category, Channel",
 "`fact_sales.csv` (22,081 lines), `dim_date.csv`, `dim_product.csv`, `dim_customer.csv`, `dim_employee.csv`. Dictionary: `15-PRACTICE-LAB/datasets/DATA_DICTIONARY.md`. Cancelled orders are excluded by the measures.",
 "```\ndim_date[date] 1 -> * fact_sales[order_date]\ndim_product[product_id] 1 -> * fact_sales[product_id]\ndim_customer[customer_id] 1 -> * fact_sales[customer_id]\ndim_employee[employee_id] 1 -> * fact_sales[employee_id]\n```\nAll single-direction. Mark `dim_date` as the date table; sort `month_name` by `month_num`.",
 "sales_measures.dax", "18 measures: base (revenue, orders, AOV, profit), ratios, time intelligence (YTD, PY, YoY), % of total, ranking and a status label. Every measure is explained in Lesson 4-6 of this module.",
 "**Page 1 - Executive overview:** 5 cards (Net Revenue, Orders, AOV, Profit, Margin %), line chart revenue by `dim_date[year_month]` with `[Revenue PY]`, bar chart by customer region, donut by category, slicers Year/Channel.\n**Page 2 - Products:** table (product, revenue, profit, margin, rank) with data bars; scatter revenue vs margin; top-10 bar; drill-through from category.\n**Page 3 - Profit & discounts:** margin by category, discount % vs margin, waterfall gross -> discount -> net -> cost -> profit.\n**Page 4 - Detail:** matrix region x month with conditional formatting (drill-through target).",
 [("Net Revenue (all years)", "print(round(v.net_revenue.sum(),2))"), ("Orders", "print(v.order_id.nunique())"), ("AOV", "print(round(v.net_revenue.sum()/v.order_id.nunique(),2))"), ("Total Profit", "print(round(v.profit.sum(),2))"), ("Margin %", "print(round(v.profit.sum()/v.net_revenue.sum(),4))"), ("Net Revenue 2025", "print(round(v[v.order_date.dt.year==2025].net_revenue.sum(),2))"), ("Return rate %", "print(round(f[f.status!='Cancelled'].query(\"status=='Returned'\").order_id.nunique()/v.order_id.nunique(),4))"), ("Electronics revenue share", "print(round(x[x.category=='Electronics'].net_revenue.sum()/x.net_revenue.sum(),4))")],
 "y=v.groupby(v.order_date.dt.year).net_revenue.sum(); print('Revenue by year:', y.round(0).to_dict())\nprint('YoY 2025:', round(y[2025]/y[2024]-1,3))\nprint('Revenue by region:', x.groupby('region').net_revenue.sum().round(0).sort_values(ascending=False).to_dict())\nprint('Category share:', (x.groupby('category').net_revenue.sum()/x.net_revenue.sum()).round(3).sort_values(ascending=False).to_dict())\nm=x.groupby('category').apply(lambda d: d.profit.sum()/d.net_revenue.sum()); print('Margin by category:', m.round(3).sort_values(ascending=False).to_dict())",
 "**How to turn these into recommendations:** growth is volume-led and concentrated in Electronics, which has the lowest margin, so protect margin by capping electronics discounts; invest in the high-margin Beauty/Fashion categories to improve mix; Central and East regions are small - test targeted acquisition there.")

guide("project_B_hr_dashboard.md", "Power BI Project B: HR Analytics Dashboard (Industry Project 5)",
 "HR needs to understand headcount, attrition drivers and pay across 1,500 employees to prioritise retention actions.",
 "- Headcount, attrition %, average income and tenure\n- Attrition by department, age band, tenure band, satisfaction, overtime\n- Salary distribution and gender mix\n- Hiring trend by year",
 "`hr_attrition.csv` (1,500 rows). Hire date is derived from tenure.", "Single table model (a date table is optional). Create calculated columns Age Band, Tenure Band, Hire Year.", "hr_measures.dax", "Counts, rates and bands. `Attrition %` is a ratio of two measures so it is correct at any grain.",
 "**Page 1 Overview:** cards (Headcount, Attrition %, Avg Income, Avg Tenure, Overtime %); column chart attrition % by department; donut gender; histogram-style column by income band.\n**Page 2 Drivers:** attrition % by overtime, satisfaction, age band, tenure band; scatter income vs tenure coloured by attrition.\n**Page 3 Hiring:** line chart hires by hire_year; table of role vs headcount vs attrition with conditional formatting.",
 [("Headcount", "import pandas as pd; h=pd.read_csv(D+'hr_attrition.csv'); print(len(h))"), ("Attrition %", "h=pd.read_csv(D+'hr_attrition.csv'); print(round((h.attrition=='Yes').mean(),4))"), ("Avg income", "h=pd.read_csv(D+'hr_attrition.csv'); print(round(h.monthly_income.mean(),2))"), ("Attrition % with overtime", "h=pd.read_csv(D+'hr_attrition.csv'); print(round((h[h.overtime=='Yes'].attrition=='Yes').mean(),4))"), ("Female %", "h=pd.read_csv(D+'hr_attrition.csv'); print(round((h.gender=='Female').mean(),4))")],
 "h=pd.read_csv(D+'hr_attrition.csv'); h['left']=(h.attrition=='Yes')\nprint('Attrition by overtime:', h.groupby('overtime').left.mean().round(3).to_dict())\nprint('Attrition by satisfaction:', h.groupby('job_satisfaction').left.mean().round(3).to_dict())\nh['ageb']=pd.cut(h.age,[0,29,39,49,120],labels=['<30','30-39','40-49','50+']); print('Attrition by age band:', h.groupby('ageb',observed=True).left.mean().round(3).to_dict())\nprint('Attrition by department:', h.groupby('department').left.mean().round(3).sort_values(ascending=False).to_dict())\nprint('Income leavers vs stayers:', h.groupby('left').monthly_income.mean().round(0).to_dict())",
 "**Recommendation pattern:** overtime and low satisfaction are the strongest risk indicators, and young/low-paid employees leave more; target retention conversations, workload review and pay benchmarking in the highest-risk departments. Note: these are associations from synthetic data, not proof of causation.")

guide("project_C_churn_dashboard.md", "Power BI Project C: Customer Churn Dashboard (Industry Project 6)",
 "A subscription business loses customers. Retention wants to know who churns, why and who is at risk next.",
 "- Churn %, retention %, revenue at risk\n- Churn by contract, plan, tenure band, payment method\n- Churn reasons\n- High-risk active customer list",
 "`churn.csv` (5,000 customers).", "Single table (optionally a dim_contract lookup). Tenure Band calculated column.", "churn_measures.dax", "Churn rate, revenue at risk and a rule-based risk flag.",
 "**Page 1 Overview:** cards (Customers, Churn %, Retention %, Revenue at Risk); bar churn % by contract; column churn % by tenure band; reasons bar (churned only).\n**Page 2 Segments:** matrix contract x plan with churn % heat-map; payment method comparison; ticket count vs churn.\n**Page 3 Action list:** table of high-risk active customers (month-to-month, 3+ tickets) with monthly charges, drill-through enabled.",
 [("Customers", "c=pd.read_csv(D+'churn.csv'); print(len(c))"), ("Churn %", "c=pd.read_csv(D+'churn.csv'); print(round((c.churned=='Yes').mean(),4))"), ("Revenue at risk (monthly)", "c=pd.read_csv(D+'churn.csv'); print(round(c[c.churned=='Yes'].monthly_charges.sum(),2))"), ("High risk active customers", "c=pd.read_csv(D+'churn.csv'); print(((c.churned=='No')&(c.contract=='Month-to-month')&(c.support_tickets_6m>=3)).sum())")],
 "c=pd.read_csv(D+'churn.csv'); c['ch']=(c.churned=='Yes')\nprint('Churn by contract:', c.groupby('contract').ch.mean().round(3).to_dict())\nprint('Churn by plan:', c.groupby('plan').ch.mean().round(3).to_dict())\nc['tb']=pd.cut(c.tenure_months,[-1,5,11,23,999],labels=['0-5','6-11','12-23','24+']); print('Churn by tenure band:', c.groupby('tb',observed=True).ch.mean().round(3).to_dict())\nprint('Churn by autopay:', c.groupby(c.payment_method=='Auto-pay').ch.mean().round(3).to_dict())\nprint('Top reasons:', c[c.ch].churn_reason.value_counts(normalize=True).round(3).head(3).to_dict())",
 "**Recommendation pattern:** month-to-month customers with several support tickets are the main risk; offer annual-plan discounts, fix support quality and promote auto-pay. Estimate the value: revenue at risk x expected save-rate - cost of the offer.")

guide("project_D_marketing_dashboard.md", "Power BI Project D: Marketing Campaign Dashboard (Industry Project 7)",
 "The CMO wants to know which channels deliver return on spend and where to move budget.",
 "- Spend, revenue, ROAS, ROI, CPC, CAC, CTR, conversion rate\n- Channel ranking and campaign table\n- Monthly spend vs revenue",
 "`marketing_campaigns.csv` (72 campaigns, 6 channels).", "Single fact table plus optional date table from start_date.", "marketing_measures.dax", "Ratios built from base sums so channel totals are right (never average per-campaign ratios).",
 "**Page 1:** cards (Spend, Revenue, ROAS, CAC, Conversion Rate); bar ROAS by channel; scatter spend vs revenue sized by conversions; monthly line spend vs revenue.\n**Page 2:** campaign table with conditional formatting on ROAS (red < 2, amber 2-4, green > 4).",
 [("Spend", "m=pd.read_csv(D+'marketing_campaigns.csv'); print(int(m.spend.sum()))"), ("Revenue", "m=pd.read_csv(D+'marketing_campaigns.csv'); print(int(m.revenue.sum()))"), ("ROAS", "m=pd.read_csv(D+'marketing_campaigns.csv'); print(round(m.revenue.sum()/m.spend.sum(),3))"), ("CAC", "m=pd.read_csv(D+'marketing_campaigns.csv'); print(round(m.spend.sum()/m.new_customers.sum(),2))")],
 "m=pd.read_csv(D+'marketing_campaigns.csv'); g=m.groupby('channel')[['spend','revenue','conversions','clicks','new_customers']].sum(); g['roas']=g.revenue/g.spend; g['cac']=g.spend/g.new_customers; g['cvr']=g.conversions/g.clicks\nprint(g[['spend','revenue','roas','cac','cvr']].round(2).sort_values('roas',ascending=False).to_string())",
 "**Recommendation pattern:** shift budget from low-ROAS channels (influencer, Google search here) to high-ROAS ones (email, affiliate), but check saturation: ROAS usually falls as spend rises. Run a holdout test before reallocating.")

# ------------------------------------------------------------------ exercises (52)
EX = []
def e(topic, task, answer, code=None): EX.append((topic, task, answer, code))
e("Fundamentals", "Name the three Power BI components and what each is for.", "Desktop = author; Service = share/refresh; Mobile = consume.")
e("Fundamentals", "Which connection mode copies data into the model?", "Import.")
e("Fundamentals", "Load fact_sales.csv. How many rows?", "", "print(len(pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv')))")
e("Fundamentals", "How many distinct customers appear in dim_customer?", "", "print(pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv').customer_id.nunique())")
e("Fundamentals", "Why is a gateway needed?", "To refresh on-premises sources from the Service.")
e("Power Query", "Change order_date to Date type. Which step does Power Query record?", "Changed Type (Table.TransformColumnTypes).")
e("Power Query", "Remove cancelled rows from fact_sales. How many rows remain?", "", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); print((f.status!='Cancelled').sum())")
e("Power Query", "Add a conditional column `Size`: net_revenue >= 5000 'Large', >= 1000 'Medium', else 'Small'. How many Large lines (valid orders)?", "", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); v=f[f.status!='Cancelled']; print((v.net_revenue>=5000).sum())")
e("Power Query", "Group by channel and sum net_revenue (valid orders). Which channel is biggest?", "", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); v=f[f.status!='Cancelled']; print(v.groupby('channel').net_revenue.sum().round(0).sort_values(ascending=False))")
e("Power Query", "Merge fact_sales with dim_product on product_id and expand category. Which join kind do you use and why?", "Left outer (keep all sales lines; every line should match a product).")
e("Power Query", "Append two monthly files with identical columns - which command?", "Append Queries.")
e("Power Query", "Unpivot Jan, Feb, Mar columns into Month/Value - which command?", "Select the id columns, Unpivot Other Columns.")
e("Power Query", "Write the M step that keeps only the Website channel.", 'Table.SelectRows(Prev, each [channel] = "Website")')
e("Power Query", "Replace null churn_reason with 'Still active' (M).", 'Table.ReplaceValue(Prev, null, "Still active", Replacer.ReplaceValue, {"churn_reason"})')
e("Modeling", "Which table is the fact table and which are dimensions?", "fact_sales is the fact; dim_date, dim_product, dim_customer, dim_employee are dimensions.")
e("Modeling", "What cardinality and direction for dim_product -> fact_sales?", "One-to-many, single direction (dimension filters fact).")
e("Modeling", "Why must the date table be marked?", "So time-intelligence functions find a valid continuous date column.")
e("Modeling", "What happens if two dimension tables are directly related with bi-directional filters?", "Ambiguous paths, unexpected totals and slower queries.")
e("Modeling", "Why hide fact key columns?", "To force users to slice by dimensions and avoid wrong aggregations.")
e("Modeling", "Star vs snowflake - which for Power BI by default?", "Star.")
e("DAX", "Write [Net Revenue] excluding cancelled orders; what is its total?", "CALCULATE(SUM(fact_sales[net_revenue]), fact_sales[status] <> \"Cancelled\")", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); print(round(f[f.status!='Cancelled'].net_revenue.sum(),2))")
e("DAX", "Write [Orders] and give its value.", "CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> \"Cancelled\")", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); print(f[f.status!='Cancelled'].order_id.nunique())")
e("DAX", "Write [AOV] and give its value.", "DIVIDE([Net Revenue],[Orders])", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); v=f[f.status!='Cancelled']; print(round(v.net_revenue.sum()/v.order_id.nunique(),2))")
e("DAX", "Write [Units Sold] and give its value.", "CALCULATE(SUM(fact_sales[quantity]), fact_sales[status] <> \"Cancelled\")", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); print(f[f.status!='Cancelled'].quantity.sum())")
e("DAX", "Write [Profit Margin %] and give its value.", "DIVIDE([Total Profit],[Net Revenue])", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); v=f[f.status!='Cancelled']; print(round(v.profit.sum()/v.net_revenue.sum(),4))")
e("DAX", "Write [Website Revenue] with CALCULATE; give its value.", "CALCULATE([Net Revenue], fact_sales[channel] = \"Website\")", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); v=f[f.status!='Cancelled']; print(round(v[v.channel=='Website'].net_revenue.sum(),2))")
e("DAX", "Write [Revenue 2025] with a boolean filter on dim_date[year]; give the value.", "CALCULATE([Net Revenue], dim_date[year] = 2025)", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv',parse_dates=['order_date']); v=f[f.status!='Cancelled']; print(round(v[v.order_date.dt.year==2025].net_revenue.sum(),2))")
e("DAX", "Write [Revenue % of Total] so it ignores the product filter.", "DIVIDE([Net Revenue], CALCULATE([Net Revenue], REMOVEFILTERS(dim_product)))")
e("DAX", "Write a rank of categories by revenue.", "RANKX(ALL(dim_product[category]), [Net Revenue], , DESC)")
e("DAX", "Use SUMX to compute revenue as quantity x unit_price x (1 - discount_pct/100).", "SUMX(fact_sales, fact_sales[quantity] * fact_sales[unit_price] * (1 - fact_sales[discount_pct]/100))")
e("DAX", "What is the difference between SUMX and SUM here?", "SUM aggregates one stored column; SUMX evaluates an expression for each row (row context) then sums.")
e("DAX", "Create a calculated column Price Band with SWITCH on unit_price (<500, <2000, else).", 'SWITCH(TRUE(), fact_sales[unit_price] < 500, "Low", fact_sales[unit_price] < 2000, "Mid", "High")')
e("DAX", "What does DIVIDE(1, 0) return?", "BLANK (or the alternate result if supplied).")
e("DAX", "Explain row context vs filter context in two sentences.", "Row context = the current row inside a calculated column or iterator. Filter context = the set of filters (slicers, axes, CALCULATE) applied before a measure is evaluated.")
e("Time intelligence", "Write [Revenue YTD].", "TOTALYTD([Net Revenue], dim_date[date])")
e("Time intelligence", "Write [Revenue PY] and [YoY %].", "CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date])); DIVIDE([Net Revenue]-[Revenue PY],[Revenue PY])")
e("Time intelligence", "What is 2025 vs 2024 YoY %?", "", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv',parse_dates=['order_date']); v=f[f.status!='Cancelled']; a=v[v.order_date.dt.year==2025].net_revenue.sum(); b=v[v.order_date.dt.year==2024].net_revenue.sum(); print(round(a/b-1,4))")
e("Time intelligence", "Write a 3-month moving average measure.", "AVERAGEX(DATESINPERIOD(dim_date[date], MAX(dim_date[date]), -3, MONTH), [Net Revenue])")
e("Time intelligence", "Why does SAMEPERIODLASTYEAR return blank in 2023?", "There is no 2022 data in the date/fact range.")
e("Time intelligence", "How do you sort month names chronologically?", "Select month_name > Column tools > Sort by column > month_num.")
e("Visualisation", "Which visual for revenue trend?", "Line chart.")
e("Visualisation", "Which visual for share of 3 categories?", "Donut/pie (or 100% stacked bar).")
e("Visualisation", "How do you let users jump from a region to its product details?", "Create a detail page with a drill-through field (region) and right-click > Drill through.")
e("Visualisation", "What is a bookmark used for?", "Saving a report state (filters/visibility) for navigation or toggles.")
e("Visualisation", "Name two dashboard design rules.", "KPIs at top-left; limited colours; titles state the insight; no 3D.")
e("Visualisation", "Which region has the highest valid net revenue?", "", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); c=pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv'); v=f[f.status!='Cancelled'].merge(c[['customer_id','region']],on='customer_id'); print(v.groupby('region').net_revenue.sum().round(0).sort_values(ascending=False).head(1))")
e("Visualisation", "Which product category has the highest net revenue?", "", "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv'); p=pd.read_csv(D+'../../05-POWER-BI/data/dim_product.csv'); v=f[f.status!='Cancelled'].merge(p[['product_id','category']],on='product_id'); print(v.groupby('category').net_revenue.sum().round(0).sort_values(ascending=False).head(1))")
e("Advanced", "Write an RLS filter so a manager sees only the North region.", "dim_customer[region] = \"North\"")
e("Advanced", "Write a dynamic RLS filter using the login email.", "dim_employee[email] = USERPRINCIPALNAME() (needs an email column in the table).")
e("Advanced", "Which parameters enable incremental refresh?", "RangeStart and RangeEnd (Date/Time).")
e("Advanced", "Which tool shows slow visuals?", "Performance Analyzer.")
e("Advanced", "Name three ways to speed up a slow report.", "Reduce visuals, remove unused columns/high-cardinality columns, use measures with variables, avoid bi-directional filters, aggregate tables.")
e("Advanced", "What are the typical workspace stages for deployment?", "Development, test, production (deployment pipeline).")
e("Advanced", "HR dashboard: attrition % for overtime workers?", "", "h=pd.read_csv(D+'hr_attrition.csv'); print(round((h[h.overtime=='Yes'].attrition=='Yes').mean(),4))")
e("Advanced", "Churn dashboard: churn % for month-to-month contracts?", "", "c=pd.read_csv(D+'churn.csv'); print(round((c[c.contract=='Month-to-month'].churned=='Yes').mean(),4))")
e("Advanced", "Marketing dashboard: overall ROAS?", "", "m=pd.read_csv(D+'marketing_campaigns.csv'); print(round(m.revenue.sum()/m.spend.sum(),3))")
qs = ["# Power BI Exercises (questions only)\n\nData: `05-POWER-BI/data/`. Answers: `../answers/powerbi_answers.md`.\n"]; an = ["# Power BI Answer Key\n\nNumeric answers were computed independently in Python (Power BI Desktop was not available): your report should match.\n"]
for n, (t, task, ans, code) in enumerate(EX, 1):
    qs.append(f"{n}. [{t}] {task}")
    res = ("\n\nExpected value:\n```text\n" + L.run_py(code) + "\n```") if code else ""
    an.append(f"**{n}. [{t}] {task}**\n\n{ans}{res}\n")
(OUT/"exercises"/"powerbi_exercises.md").write_text("\n".join(qs)+"\n"); (OUT/"answers"/"powerbi_answers.md").write_text("\n".join(an))
L.write_index("05-POWER-BI", "Level 5 - Power BI", f"Power BI from fundamentals to dashboard design, with 8 lessons, {len(EX)} exercises, 4 complete dashboard projects, ready-made star-schema data, Power Query (M) scripts and DAX measure files.\n\n> **Honesty note:** no Power BI Desktop was available while building this repo, so `.pbix` files could not be created and the report steps are **not validated in Power BI Desktop**. All numbers you should see (checksums) were computed independently in Python.", made,
 extra=f"## Projects\n- [A: Sales dashboard](projects/project_A_sales_dashboard.md)\n- [B: HR analytics](projects/project_B_hr_dashboard.md)\n- [C: Churn](projects/project_C_churn_dashboard.md)\n- [D: Marketing](projects/project_D_marketing_dashboard.md)\n\n## Files\n- Data: `data/` (star schema + HR, churn, marketing)\n- Power Query: `powerquery/*.m`\n- DAX: `dax/*.dax`\n- Exercises: [questions](exercises/powerbi_exercises.md) | [answers](answers/powerbi_answers.md)\n")
L.update_tracker("POWERBI_TRACKER.md", "Power BI Tracker", made, extra_rows=f"\n- [ ] Exercises 1-{len(EX)}: ___ / {len(EX)} correct\n- [ ] Project A  - [ ] Project B  - [ ] Project C  - [ ] Project D\n")
print(len(made), "lessons", len(EX), "exercises")
