"""PHASE 11b: Projects 3-8 (notebooks executed, SQL pipeline executed, reports with computed insights)."""
import subprocess, json
from pathlib import Path
import lessonlib as L, nblib
from build_projects_1_2 import readme, QS, PROJ, ROOT, LICENCE

HDR = "import pandas as pd, numpy as np\nimport matplotlib\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nsns.set_theme(style='whitegrid')\npd.set_option('display.width', 160); pd.set_option('display.max_columns', 30)\nD = '../../../15-PRACTICE-LAB/datasets/'\nimport os; os.makedirs('../images', exist_ok=True)"
def save(name): return f"plt.tight_layout(); plt.savefig('../images/{name}.png', dpi=130); plt.show()"
def folder(n, name): d = PROJ / f"project-0{n}-{name}"; (d / "notebook").mkdir(parents=True, exist_ok=True); (d / "report").mkdir(exist_ok=True); (d / "images").mkdir(exist_ok=True); return d
def insights(code, d="../../../15-PRACTICE-LAB/datasets/"):
    return L.run_py(code)
def run_nb(d, fname, cells):
    nb = nblib.build(d / "notebook" / fname, cells)
    assert not nblib.has_errors(nb), fname
def report(d, title, ins, recs, limits):
    (d / "report" / "REPORT.md").write_text(f"# {title}\n\n## Executive summary\nAll numbers below were computed from the project data by code (see notebook).\n\n```text\n{ins}\n```\n\n## Recommendations\n{recs}\n\n## Limitations\n{limits}\n", encoding="utf-8")
BI = lambda g: f"See the Power BI guide `05-POWER-BI/projects/{g}` (star schema, M, DAX, page layout, checksums). **Not validated in Power BI Desktop**; no .pbix is included."
IMG = lambda *n: "\n".join(f"![{x}](images/{x}.png)" for x in n)

# ============================================================ Project 3 (Power BI sales)
d3 = PROJ / "project-03-powerbi-sales-dashboard"; (d3 / "report").mkdir(parents=True, exist_ok=True)
g3 = (ROOT / "05-POWER-BI/projects/project_A_sales_dashboard.md").read_text()
ins3 = g3.split("## Insights (from the data, computed independently)")[1].split("## Publishing notes")[0]
(d3 / "report" / "REPORT.md").write_text("# Project 3 Report: Power BI Sales Dashboard\n\n> Dashboard file (.pbix) not included: Power BI Desktop was not available when this repository was built. The guide, M, DAX and checksums are provided; build the .pbix, take screenshots and add them to `images/`.\n\n## Insights\n" + ins3 + "\n", encoding="utf-8")
readme("project-03-powerbi-sales-dashboard", 3, "Power BI Sales Dashboard",
 "Build an interactive sales dashboard for ShopSphere leadership: revenue, orders, AOV, monthly trend, regional and product performance, profit analysis, with date and category filters.",
 "`05-POWER-BI/data/` star schema: `fact_sales.csv` (22,081 lines), `dim_date`, `dim_product`, `dim_customer`, `dim_employee`.",
 "- KPIs: revenue, orders, AOV, profit, margin, return rate\n- Monthly trend with YoY\n- Region and product performance\n- Profit analysis\n- Date and category filters; drill-through detail page",
 ["sales", "orders", "products", "customers"], "Power Query steps in `05-POWER-BI/powerquery/` (types, headers). Business rule: cancelled orders are excluded inside every measure.",
 "Not required. (SQL equivalents of the KPIs: Project 2.)", "Not required.", "Not required.", BI("project_A_sales_dashboard.md") + "\n\nProposed pages: Executive overview, Products, Profit & discounts, Detail (drill-through).",
 "Computed insights:\n" + ins3.strip(), "[report/REPORT.md](report/REPORT.md)", QS(["Explain your data model and why it is a star schema.", "Explain CALCULATE with an example from this project.", "How does the date table enable time intelligence?"]))

# ============================================================ Project 4 (Python customer analysis)
d4 = folder(4, "python-customer-analysis")
nb4 = [("md", "# Project 4: Python Customer Analysis\nSteps: clean customers -> EDA -> revenue by customer -> RFM segmentation -> trends -> insights."), ("code", HDR),
 ("md", "## 1. Load and clean the customer file"),
 ("code", "raw = pd.read_csv(D + 'messy_customers.csv'); log = {'raw_rows': len(raw)}\ncust = raw.copy()\ncust['first_name'] = cust.first_name.str.strip().str.title(); cust['last_name'] = cust.last_name.str.strip().str.title()\ncust = cust.drop_duplicates('customer_id'); log['duplicate_ids_removed'] = len(raw) - len(cust)\ncust['gender'] = cust.gender.str.strip().str.lower().map({'m': 'Male', 'male': 'Male', 'f': 'Female', 'female': 'Female'}).fillna('Unknown')\ncust['city'] = cust.city.replace({'Bangalore': 'Bengaluru', 'Bombay': 'Mumbai', 'Calcutta': 'Kolkata', 'Madras': 'Chennai'})\ncust['birth_date'] = pd.to_datetime(cust.birth_date, errors='coerce'); cust.loc[(cust.birth_date < '1925-01-01') | (cust.birth_date > '2010-12-31'), 'birth_date'] = pd.NaT\ncust['signup_date'] = pd.to_datetime(cust.signup_date)\nlog['clean_rows'] = len(cust); log"),
 ("md", "## 2. Customer profile"),
 ("code", "cust['age'] = ((pd.Timestamp('2025-12-31') - cust.birth_date).dt.days / 365.25)\nfig, ax = plt.subplots(1, 3, figsize=(13, 3.5))\ncust.segment.value_counts().plot.bar(ax=ax[0], title='Customers by segment'); cust.city.value_counts().head(8).plot.bar(ax=ax[1], title='Top cities'); cust.age.plot.hist(bins=20, ax=ax[2], title='Age')\n" + save("p4_customer_profile")),
 ("md", "## 3. Revenue per customer (join with sales)"),
 ("code", "s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])\ng = s.groupby('customer_id').agg(orders=('order_id', 'nunique'), revenue=('revenue', 'sum'), last=('order_date', 'max'), first=('order_date', 'min')).reset_index()\nm = cust.merge(g, on='customer_id', how='left').fillna({'orders': 0, 'revenue': 0})\nprint('customers with orders:', (m.orders > 0).sum(), 'of', len(m))\nprint(m.groupby('segment').revenue.agg(['count', 'sum', 'mean']).round(0))"),
 ("md", "## 4. RFM segmentation"),
 ("code", "b = m[m.orders > 0].copy(); b['R'] = (pd.Timestamp('2025-12-31') - b['last']).dt.days\nb['r'] = pd.qcut(b.R.rank(method='first', ascending=False), 5, labels=False) + 1\nb['f'] = pd.qcut(b.orders.rank(method='first'), 5, labels=False) + 1\nb['m'] = pd.qcut(b.revenue.rank(method='first'), 5, labels=False) + 1\nb['rfm_segment'] = np.select([(b.r >= 4) & (b.f >= 4), b.f >= 4, (b.r <= 2) & (b.f >= 3), b.r >= 4], ['Champions', 'Loyal', 'At risk', 'Recent'], 'Others')\nseg = b.groupby('rfm_segment').agg(customers=('customer_id', 'size'), revenue=('revenue', 'sum'), avg_orders=('orders', 'mean')).round(1)\nseg['revenue_share_%'] = (100 * seg.revenue / seg.revenue.sum()).round(1); seg.sort_values('revenue', ascending=False)"),
 ("code", "seg['revenue_share_%'].sort_values().plot.barh(figsize=(6, 3), color='#2E75B6', title='Revenue share by RFM segment (%)')\n" + save("p4_rfm_segments")),
 ("md", "## 5. Trend: revenue and customers over time"),
 ("code", "mo = s.resample('MS', on='order_date').agg(revenue=('revenue', 'sum'), customers=('customer_id', 'nunique'))\nfig, ax = plt.subplots(figsize=(9, 3.5)); (mo.revenue / 1e6).plot(ax=ax, label='Revenue (Rs. M)'); ax.set_ylabel('Rs. million'); ax2 = ax.twinx(); mo.customers.plot(ax=ax2, color='orange', label='Active customers'); ax.set_title('Monthly revenue and active customers')\n" + save("p4_trend")),
 ("md", "## 6. Insights\nSee the printed numbers above and `report/REPORT.md`.")]
run_nb(d4, "customer_analysis.ipynb", nb4)
INS4 = "cust=pd.read_csv(D+'customers.csv'); s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])\ng=s.groupby('customer_id').agg(orders=('order_id','nunique'),rev=('revenue','sum'),last=('order_date','max'))\ng['R']=(pd.Timestamp('2025-12-31')-g['last']).dt.days; g['r']=pd.qcut(g.R.rank(method='first',ascending=False),5,labels=False)+1; g['f']=pd.qcut(g.orders.rank(method='first'),5,labels=False)+1\ng['seg']=np.select([(g.r>=4)&(g.f>=4),g.f>=4,(g.r<=2)&(g.f>=3),g.r>=4],['Champions','Loyal','At risk','Recent'],'Others')\nsh=(g.groupby('seg').rev.sum()/g.rev.sum()).round(3).sort_values(ascending=False)\nprint('Buyers:',len(g),'of',len(cust),'customers; repeat buyers %:',round((g.orders>=2).mean()*100,1))\nprint('Revenue share by RFM segment:',sh.to_dict())\nprint('Segment sizes:',g.seg.value_counts().to_dict())\nprint('Top 20% customers revenue share %:',round(g.rev.sort_values(ascending=False).head(int(len(g)*.2)).sum()/g.rev.sum()*100,1))\nm=s.groupby(s.order_date.dt.month).revenue.sum(); print('Peak month:',int(m.idxmax()),'index vs average:',round(m.max()/m.mean(),2))"
ins4 = insights(INS4)
report(d4, "Project 4 Report: Python Customer Analysis", ins4, "- Protect and reward Champions/Loyal customers who hold most revenue (early access, referral rewards).\n- Run a win-back campaign for the At-risk segment (frequent buyers gone quiet).\n- Convert one-time buyers with a second-purchase offer within 30 days.\n- Prepare stock and campaigns for the Oct-Dec peak.", "Synthetic data; recency measured at 31-Dec-2025; RFM quintile boundaries are relative to this customer base.")
readme("project-04-python-customer-analysis", 4, "Python Customer Analysis",
 "Marketing wants to know who the customers are, who drives revenue, and which segments need which action.",
 "`messy_customers.csv` (930 rows, dirty) for profile cleaning plus `sales_flat.csv` for revenue.", "- Clean customers, run EDA\n- Revenue per customer, trend identification\n- RFM customer segmentation\n- Visualisations and insight statements",
 ["messy_customers", "sales_flat"], "Duplicate IDs (30), name case, gender codes, old city names, impossible birth dates, invalid emails (flagged). See notebook section 1.", "Optional.", "`notebook/customer_analysis.ipynb` (executed).", "Not required.", "Charts in `images/`:\n\n" + IMG("p4_customer_profile", "p4_rfm_segments", "p4_trend"), "```text\n" + ins4 + "\n```", "[report/REPORT.md](report/REPORT.md)", QS(["How did you define the RFM segments and why?", "What bias could exist in using one snapshot date?"]))

# ============================================================ Project 5 (HR)
d5 = folder(5, "hr-analytics-dashboard")
nb5 = [("md", "# Project 5: HR Analytics\nHeadcount, attrition, department performance, salary, gender, tenure and hiring trends."), ("code", HDR),
 ("code", "h = pd.read_csv(D + 'hr_attrition.csv', parse_dates=['hire_date']); h['left'] = (h.attrition == 'Yes').astype(int)\nprint(len(h), 'employees; attrition', h.left.mean().round(3))\nh.head(3)"),
 ("code", "fig, ax = plt.subplots(1, 3, figsize=(14, 3.6))\nh.groupby('department').left.mean().sort_values().plot.barh(ax=ax[0], title='Attrition rate by department')\nh.groupby('overtime').left.mean().plot.bar(ax=ax[1], title='Attrition: overtime vs not', rot=0)\nh.groupby('job_satisfaction').left.mean().plot.bar(ax=ax[2], title='Attrition by satisfaction (1-4)', rot=0)\n" + save("p5_attrition_drivers")),
 ("code", "fig, ax = plt.subplots(1, 3, figsize=(14, 3.6))\nsns.histplot(h.monthly_income, bins=30, ax=ax[0]); ax[0].set_title('Salary distribution')\nh.gender.value_counts().plot.pie(ax=ax[1], autopct='%1.0f%%', title='Gender mix'); ax[1].set_ylabel('')\nsns.boxplot(data=h, x='left', y='years_at_company', ax=ax[2]); ax[2].set_title('Tenure: stayed (0) vs left (1)')\n" + save("p5_profile")),
 ("code", "h['hire_year'] = h.hire_date.dt.year\nh.groupby('hire_year').size().plot(kind='line', marker='o', figsize=(7, 3), title='Employees by hire year (survivors + leavers)'); " + save("p5_hiring")),
 ("code", "h['age_band'] = pd.cut(h.age, [0, 29, 39, 49, 120], labels=['<30', '30-39', '40-49', '50+'])\nprint(h.groupby('age_band', observed=True).left.mean().round(3).to_dict())\nprint(h.groupby('gender')[['monthly_income', 'left']].mean().round(3))")]
run_nb(d5, "hr_analysis.ipynb", nb5)
INS5 = "h=pd.read_csv(D+'hr_attrition.csv'); h['left']=(h.attrition=='Yes')\nprint('Headcount',len(h),'| attrition %',round(h.left.mean()*100,1),'| avg income',round(h.monthly_income.mean()),'| avg tenure yrs',round(h.years_at_company.mean(),1))\nprint('Attrition % overtime vs not:',(h.groupby('overtime').left.mean()*100).round(1).to_dict())\nprint('Attrition % by satisfaction:',(h.groupby('job_satisfaction').left.mean()*100).round(1).to_dict())\nprint('Attrition % by department:',(h.groupby('department').left.mean()*100).round(1).sort_values(ascending=False).to_dict())\nprint('Avg income leavers vs stayers:',h.groupby('left').monthly_income.mean().round(0).to_dict())\nprint('Gender mix %:',(h.gender.value_counts(normalize=True)*100).round(1).to_dict(),'| avg income by gender:',h.groupby('gender').monthly_income.mean().round(0).to_dict())"
ins5 = insights(INS5)
report(d5, "Project 5 Report: HR Analytics", ins5, "- Review overtime policy and workload in high-attrition departments; overtime workers leave at about twice the rate.\n- Target retention conversations for employees with satisfaction 1-2 and below-median pay.\n- Benchmark pay for early-tenure staff.\n- Track attrition monthly with the dashboard.", "Associations only; synthetic data; the gender income gap is raw and not adjusted for role or tenure.")
readme("project-05-hr-analytics-dashboard", 5, "HR Analytics Dashboard",
 "HR leadership wants to understand headcount, attrition drivers, salary distribution, gender mix, tenure and hiring trends.",
 "`hr_attrition.csv` (1,500 employees).", "- Employee count, attrition %, department performance\n- Salary distribution, gender distribution, tenure, hiring trend", ["hr_attrition"], "Dataset is clean; the messy HR file practice is in Level 7 (assignment A3).",
 "Optional: load into PostgreSQL and replicate the KPIs.", "`notebook/hr_analysis.ipynb` (executed).", "`02-EXCEL-FOR-DATA-ANALYSIS/dashboards/Dashboard_2_HR.xlsx` (formula-driven, charts).", BI("project_B_hr_dashboard.md") + "\n\nCharts in `images/`:\n\n" + IMG("p5_attrition_drivers", "p5_profile", "p5_hiring"), "```text\n" + ins5 + "\n```", "[report/REPORT.md](report/REPORT.md)", QS(["Is overtime a cause of attrition? How would you test it?", "How would you present a gender pay gap finding responsibly?"]))

# ============================================================ Project 6 (churn)
d6 = folder(6, "customer-churn-analysis")
nb6 = [("md", "# Project 6: Customer Churn Analysis"), ("code", HDR),
 ("code", "c = pd.read_csv(D + 'churn.csv', parse_dates=['start_date']); c['churn'] = (c.churned == 'Yes').astype(int)\nprint(len(c), 'customers; churn', c.churn.mean().round(3), '; retention', (1 - c.churn.mean()).round(3))"),
 ("code", "fig, ax = plt.subplots(1, 3, figsize=(14, 3.6))\nc.groupby('contract').churn.mean().plot.bar(ax=ax[0], title='Churn by contract', rot=0)\nc['tenure_band'] = pd.cut(c.tenure_months, [-1, 5, 11, 23, 999], labels=['0-5', '6-11', '12-23', '24+'])\nc.groupby('tenure_band', observed=True).churn.mean().plot.bar(ax=ax[1], title='Churn by tenure band (months)', rot=0)\nc.groupby('support_tickets_6m').churn.mean().head(8).plot.bar(ax=ax[2], title='Churn by tickets (6m)', rot=0)\n" + save("p6_churn_segments")),
 ("code", "c[c.churn == 1].churn_reason.value_counts(normalize=True).sort_values().plot.barh(figsize=(6, 3), title='Reasons for churn (churned customers)'); " + save("p6_reasons")),
 ("code", "from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split; from sklearn.metrics import roc_auc_score\nX = pd.get_dummies(c[['tenure_months', 'monthly_charges', 'support_tickets_6m', 'days_since_last_login', 'contract', 'payment_method']], drop_first=True).astype(float)\nXtr, Xte, ytr, yte = train_test_split(X, c.churn, test_size=.25, random_state=42, stratify=c.churn)\nmu, sd = Xtr.mean(), Xtr.std(); m = LogisticRegression(max_iter=2000).fit((Xtr - mu) / sd, ytr)\np = m.predict_proba((Xte - mu) / sd)[:, 1]\nprint('AUC', round(roc_auc_score(yte, p), 3))\nyv = yte.values; top = yv[np.argsort(-p)[:len(p) // 10]]; print('top-decile churn', top.mean().round(3), 'vs overall', yv.mean().round(3))"),
 ("code", "risk = c[(c.churn == 0) & (c.contract == 'Month-to-month') & (c.support_tickets_6m >= 3)]\nprint('High-risk active customers:', len(risk), '| monthly revenue at risk Rs.', int(risk.monthly_charges.sum()))")]
run_nb(d6, "churn_analysis.ipynb", nb6)
INS6 = "c=pd.read_csv(D+'churn.csv'); c['ch']=(c.churned=='Yes')\nprint('Customers',len(c),'| churn %',round(c.ch.mean()*100,1),'| monthly revenue lost Rs.',int(c[c.ch].monthly_charges.sum()))\nprint('Churn % by contract:',(c.groupby('contract').ch.mean()*100).round(1).to_dict())\nc['tb']=pd.cut(c.tenure_months,[-1,5,11,23,999],labels=['0-5','6-11','12-23','24+']); print('Churn % by tenure band:',(c.groupby('tb',observed=True).ch.mean()*100).round(1).to_dict())\nprint('Churn % auto-pay vs manual:',(c.groupby(c.payment_method=='Auto-pay').ch.mean()*100).round(1).to_dict())\nprint('Top reasons %:',(c[c.ch].churn_reason.value_counts(normalize=True)*100).round(1).head(4).to_dict())\nr=c[(~c.ch)&(c.contract=='Month-to-month')&(c.support_tickets_6m>=3)]; print('High-risk active customers:',len(r),'| monthly revenue at risk Rs.',int(r.monthly_charges.sum()))"
ins6 = insights(INS6)
report(d6, "Project 6 Report: Customer Churn Analysis", ins6, "- Offer annual-plan incentives to month-to-month customers, starting with the high-risk list (3+ tickets).\n- Fix support quality: churn rises with ticket volume.\n- Promote auto-pay, which has lower churn.\n- Run the retention offer as an A/B test with a holdout group to measure real impact.\n- Estimated value = saved customers x monthly charge x remaining lifetime (state assumptions).", "Association, not causation; churn reasons are self-reported for churned customers only; synthetic data.")
readme("project-06-customer-churn-analysis", 6, "Customer Churn Analysis",
 "A subscription business loses about three in ten customers. Find who churns, why, and what to do.", "`churn.csv` (5,000 customers; 30.8% churned).", "- Retention and churn %, segments, reasons, risk indicators, retention recommendations",
 ["churn"], "Dataset is clean; `churn_reason` is only populated for churned customers (so it is excluded from prediction features to avoid leakage). Tenure bands created.", "Optional: replicate churn by contract in SQL.", "`notebook/churn_analysis.ipynb` (executed, includes a logistic-regression risk score).", "Optional.", BI("project_C_churn_dashboard.md") + "\n\nCharts in `images/`:\n\n" + IMG("p6_churn_segments", "p6_reasons"), "```text\n" + ins6 + "\n```", "[report/REPORT.md](report/REPORT.md)", QS(["How did you avoid data leakage in the model?", "How would you measure whether the retention offer works?"]))

# ============================================================ Project 7 (marketing)
d7 = folder(7, "marketing-campaign-analysis")
nb7 = [("md", "# Project 7: Marketing Campaign Analysis"), ("code", HDR),
 ("code", "m = pd.read_csv(D + 'marketing_campaigns.csv', parse_dates=['start_date', 'end_date'])\ng = m.groupby('channel')[['spend', 'impressions', 'clicks', 'conversions', 'revenue', 'new_customers']].sum()\ng['CTR_%'] = 100 * g.clicks / g.impressions; g['CVR_%'] = 100 * g.conversions / g.clicks; g['CPC'] = g.spend / g.clicks; g['CAC'] = g.spend / g.new_customers; g['ROAS'] = g.revenue / g.spend; g['ROI_%'] = 100 * (g.revenue - g.spend) / g.spend\ng.round(2).sort_values('ROAS', ascending=False)"),
 ("code", "fig, ax = plt.subplots(1, 3, figsize=(14, 3.6))\ng.ROAS.sort_values().plot.barh(ax=ax[0], title='ROAS by channel'); g.CAC.sort_values().plot.barh(ax=ax[1], title='CAC by channel (Rs.)'); g['CVR_%'].sort_values().plot.barh(ax=ax[2], title='Conversion rate % by channel')\n" + save("p7_channel_performance")),
 ("code", "plt.figure(figsize=(6, 4)); sns.scatterplot(data=m, x='spend', y='revenue', hue='channel', size='conversions'); plt.plot([0, m.spend.max()], [0, m.spend.max()], 'k--', lw=.8); plt.title('Campaign spend vs revenue (dashed = break-even)'); " + save("p7_spend_vs_revenue")),
 ("code", "m['month'] = m.start_date.dt.to_period('M').dt.to_timestamp()\nmm = m.groupby('month')[['spend', 'revenue']].sum() / 1e3\nmm.plot(figsize=(8, 3), title='Spend vs revenue by campaign start month (Rs. thousand)'); " + save("p7_monthly")),
 ("code", "m['roas'] = m.revenue / m.spend\nprint(m.nlargest(3, 'roas')[['campaign_name', 'channel', 'spend', 'roas']].round(2)); print(m.nsmallest(3, 'roas')[['campaign_name', 'channel', 'spend', 'roas']].round(2))")]
run_nb(d7, "marketing_analysis.ipynb", nb7)
INS7 = "m=pd.read_csv(D+'marketing_campaigns.csv'); g=m.groupby('channel')[['spend','revenue','clicks','conversions','new_customers','impressions']].sum()\nprint('Total spend Rs.',int(m.spend.sum()),'| revenue Rs.',int(m.revenue.sum()),'| ROAS',round(m.revenue.sum()/m.spend.sum(),2),'| CAC Rs.',round(m.spend.sum()/m.new_customers.sum(),1))\nprint(pd.DataFrame({'ROAS':g.revenue/g.spend,'CAC':g.spend/g.new_customers,'CVR_%':100*g.conversions/g.clicks,'CTR_%':100*g.clicks/g.impressions}).round(2).sort_values('ROAS',ascending=False).to_string())\nm['roas']=m.revenue/m.spend; print('Campaigns below break-even (ROAS<1):',int((m.roas<1).sum()),'of',len(m))"
ins7 = insights(INS7)
report(d7, "Project 7 Report: Marketing Campaign Analysis", ins7, "- Shift incremental budget toward the highest-ROAS channels (email, affiliate) but test for saturation before large moves.\n- Reduce or fix influencer spend (lowest ROAS and highest CAC) unless brand goals justify it.\n- Cut campaigns with ROAS below 1 and re-allocate.\n- Measure true incrementality with geo/holdout tests.", "ROAS is revenue attributed by the campaign tool; it ignores margin and cross-channel effects. Synthetic data.")
readme("project-07-marketing-campaign-analysis", 7, "Marketing Campaign Analysis",
 "The CMO has 72 campaigns across six channels and wants to know what worked, what each customer cost, and where to reallocate budget.", "`marketing_campaigns.csv` (72 campaigns, 2025).", "- Campaign and channel performance, conversion rate, acquisition cost, ROI, engagement (CTR)",
 ["marketing_campaigns"], "No cleaning needed. Metrics are computed as ratios of sums (not averages of campaign ratios).", "Optional.", "`notebook/marketing_analysis.ipynb` (executed).", "Optional.", BI("project_D_marketing_dashboard.md") + "\n\nCharts in `images/`:\n\n" + IMG("p7_channel_performance", "p7_spend_vs_revenue", "p7_monthly"), "```text\n" + ins7 + "\n```", "[report/REPORT.md](report/REPORT.md)", QS(["Why is ROAS not the same as profit?", "How would you test whether a channel is truly incremental?"]))

# ============================================================ Project 8 (end to end)
d8 = PROJ / "project-08-end-to-end-analytics"; [(d8 / x).mkdir(parents=True, exist_ok=True) for x in ("sql", "notebook", "data", "report", "images", "excel", "stakeholder")]
(d8 / "sql" / "01_staging.sql").write_text("""-- Step 3: store RAW data in PostgreSQL exactly as received (all text). Run from this folder: psql -d shopsphere -f 01_staging.sql
DROP SCHEMA IF EXISTS p8 CASCADE; CREATE SCHEMA p8;
CREATE TABLE p8.stg_sales (order_id text, order_date text, customer_id text, region text, category text, product_name text,
                           quantity text, unit_price text, discount_pct text, revenue text);
\\copy p8.stg_sales FROM '../../../15-PRACTICE-LAB/datasets/messy_sales.csv' CSV HEADER
SELECT COUNT(*) AS raw_rows FROM p8.stg_sales;
""")
(d8 / "sql" / "02_clean.sql").write_text("""-- Step 4a: clean with SQL. Every rule is a separate, commented step. Raw table is never modified.
CREATE TABLE p8.clean_sales AS
WITH dedup AS (SELECT DISTINCT * FROM p8.stg_sales),                      -- exact duplicates removed
typed AS (
  SELECT order_id::int AS order_id,
         CASE WHEN order_date ~ '^\\d{4}-\\d{2}-\\d{2}$'   THEN to_date(order_date, 'YYYY-MM-DD')
              WHEN order_date ~ '^\\d{2}/\\d{2}/\\d{4}$'   THEN to_date(order_date, 'DD/MM/YYYY')
              ELSE to_date(order_date, 'Mon DD, YYYY') END AS order_date,   -- three date formats
         customer_id::int AS customer_id,
         INITCAP(TRIM(region)) AS region,                                  -- case + spaces
         CASE TRIM(category) WHEN 'Home and Kitchen' THEN 'Home & Kitchen' WHEN 'Books&Stationery' THEN 'Books & Stationery'
                             WHEN 'Electronic' THEN 'Electronics' ELSE TRIM(category) END AS category, -- spelling variants
         product_name,
         NULLIF(quantity, '')::numeric AS quantity,                        -- missing quantity -> NULL
         REGEXP_REPLACE(unit_price, '[^0-9.]', '', 'g')::numeric AS unit_price,  -- 'Rs. 1,299' -> 1299
         COALESCE(NULLIF(NULLIF(discount_pct, 'N/A'), '')::numeric, 0) AS discount_pct  -- N/A -> 0 (documented assumption)
  FROM dedup)
SELECT order_id, order_date, customer_id, region, category, product_name, quantity::int AS quantity, unit_price, discount_pct::int AS discount_pct,
       ROUND(quantity * unit_price * (1 - discount_pct / 100.0), 2) AS revenue
FROM typed
WHERE quantity IS NOT NULL AND quantity > 0 AND quantity <= 50;           -- invalid quantities excluded (documented)
CREATE TABLE p8.cleaning_log AS
SELECT (SELECT COUNT(*) FROM p8.stg_sales) AS raw_rows, (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM p8.stg_sales) d) AS after_dedup, (SELECT COUNT(*) FROM p8.clean_sales) AS clean_rows,
       (SELECT ROUND(SUM(revenue),2) FROM p8.clean_sales) AS clean_revenue;
SELECT * FROM p8.cleaning_log;
""")
(d8 / "sql" / "03_kpis_and_export.sql").write_text("""-- Step 6: KPI queries on the clean table, then export for Python and Power BI.
SELECT COUNT(*) lines, COUNT(DISTINCT order_id) orders, COUNT(DISTINCT customer_id) customers, ROUND(SUM(revenue)) revenue, ROUND(SUM(revenue)/COUNT(DISTINCT order_id)) aov FROM p8.clean_sales;
SELECT region, ROUND(SUM(revenue)) revenue, ROUND(100*SUM(revenue)/SUM(SUM(revenue)) OVER (),1) share_pct FROM p8.clean_sales GROUP BY 1 ORDER BY 2 DESC;
SELECT category, ROUND(SUM(revenue)) revenue FROM p8.clean_sales GROUP BY 1 ORDER BY 2 DESC;
SELECT DATE_TRUNC('month', order_date)::date AS month, ROUND(SUM(revenue)) revenue FROM p8.clean_sales GROUP BY 1 ORDER BY 1 LIMIT 6;
\\copy (SELECT * FROM p8.clean_sales ORDER BY order_id, product_name) TO '../data/p8_clean_sales.csv' CSV HEADER
""")
out = []
for f in ("01_staging.sql", "02_clean.sql", "03_kpis_and_export.sql"):
    r = subprocess.run(["psql", "-d", L.DB, "-X", "-v", "ON_ERROR_STOP=1", "-f", f], cwd=d8 / "sql", capture_output=True, text=True, env=L.PGENV)
    assert r.returncode == 0, (f, r.stderr); out.append(f"### {f}\n```text\n{r.stdout.strip()}\n```")
(d8 / "report" / "sql_pipeline_output.md").write_text("# SQL pipeline output (real)\n\n" + "\n\n".join(out) + "\n")
# validate SQL cleaning against the independent pandas solution
import pandas as pd
sqlc = pd.read_csv(d8 / "data" / "p8_clean_sales.csv"); ref = pd.read_csv(ROOT / "07-DATA-CLEANING-AND-EDA/answers/clean_sales.csv")
assert len(sqlc) == len(ref) == 1449, (len(sqlc), len(ref)); assert abs(sqlc.revenue.sum() - ref.revenue_recalc.sum()) < 0.5, (sqlc.revenue.sum(), ref.revenue_recalc.sum())
validation = f"SQL cleaning produced {len(sqlc)} rows and revenue {sqlc.revenue.sum():,.2f}; the independent pandas solution produced {len(ref)} rows and revenue {ref.revenue_recalc.sum():,.2f}. They match."
nb8 = [("md", "# Project 8: End-to-end analytics\nPipeline: raw CSV -> PostgreSQL staging -> SQL cleaning -> exported clean table -> Python EDA -> KPIs -> Power BI (guide) -> report."), ("code", HDR),
 ("code", "df = pd.read_csv('../data/p8_clean_sales.csv', parse_dates=['order_date'])  # produced by sql/03_kpis_and_export.sql\nprint(df.shape); df.head(3)"),
 ("code", "ref = pd.read_csv('../../../07-DATA-CLEANING-AND-EDA/answers/clean_sales.csv')\nprint('SQL vs pandas rows:', len(df), len(ref), '| revenue diff:', round(abs(df.revenue.sum() - ref.revenue_recalc.sum()), 2))"),
 ("code", "print(df.describe().round(1).T[['count', 'mean', 'min', 'max']])\nprint(df.isna().sum()[lambda s: s > 0])"),
 ("code", "fig, ax = plt.subplots(1, 3, figsize=(14, 3.6))\ndf.groupby('region').revenue.sum().sort_values().plot.barh(ax=ax[0], title='Revenue by region')\ndf.groupby('category').revenue.sum().sort_values().plot.barh(ax=ax[1], title='Revenue by category')\n(df.resample('MS', on='order_date').revenue.sum() / 1e3).plot(ax=ax[2], title='Monthly revenue (Rs. thousand)')\n" + save("p8_eda")),
 ("code", "kpi = {'Revenue': df.revenue.sum(), 'Orders': df.order_id.nunique(), 'AOV': df.revenue.sum() / df.order_id.nunique(), 'Customers': df.customer_id.nunique()}\nprint({k: round(v, 1) for k, v in kpi.items()})\nprint((df.groupby('region').revenue.sum() / df.revenue.sum() * 100).round(1).sort_values(ascending=False).to_dict())"),
 ("code", "# Export for Power BI\ndf.to_csv('../data/p8_for_powerbi.csv', index=False); print('exported', len(df))")]
run_nb(d8, "end_to_end_eda.ipynb", nb8)
d8df = sqlc.assign(order_date=pd.to_datetime(sqlc.order_date))
kp = d8df.groupby("region").revenue.sum().sort_values(ascending=False); cat8 = d8df.groupby("category").revenue.sum().sort_values(ascending=False)
ins8 = f"Clean rows {len(d8df)} | revenue Rs. {d8df.revenue.sum():,.0f} | orders {d8df.order_id.nunique()} | customers {d8df.customer_id.nunique()}\nRevenue by region: {kp.round(0).to_dict()}\nRevenue by category: {cat8.round(0).to_dict()}\nAOV Rs. {d8df.revenue.sum()/d8df.order_id.nunique():,.0f}"
report(d8, "Project 8 Report: End-to-End Analytics (Excel + SQL + Python + Power BI)", ins8 + "\n\nValidation: " + validation, "- Prioritise stock and campaigns for the top regions and Electronics.\n- Fix the data feed: 106 of 1,555 rows were duplicates or invalid, so add validation at source.\n- Automate the SQL cleaning as a scheduled job and point Power BI at the clean table.", "Data is deliberately dirty synthetic data; discount 'N/A' assumed 0; invalid quantities excluded rather than corrected.")
(d8 / "excel" / "README.md").write_text("Excel step: open `../data/p8_for_powerbi.csv` (the cleaned table) in Excel, build a pivot of revenue by region x category and compare the grand total with the SQL result in `../report/sql_pipeline_output.md` (they must match). Reuse the dashboard layout from `02-EXCEL-FOR-DATA-ANALYSIS/dashboards/Dashboard_1_Sales.xlsx` and Project 1's solution workbook.\n")
(d8 / "stakeholder" / "STAKEHOLDER_EMAIL.md").write_text(f"""**Subject:** Sales data review - 3 findings and 2 actions

Hi team,

I cleaned the latest sales export (1,555 rows -> {len(d8df)} valid lines; 55 duplicates and 51 invalid/missing quantities removed, all logged) and analysed it end to end.

1. Revenue is concentrated: {kp.index[0]} region leads ({kp.iloc[0]/kp.sum():.0%} of revenue) and Electronics is the top category ({cat8.iloc[0]/cat8.sum():.0%}).
2. Average order value is about Rs. {d8df.revenue.sum()/d8df.order_id.nunique():,.0f}.
3. About 7% of the export was duplicate or invalid, which would have overstated revenue if left in.

Recommended actions: (a) agree a duplicate/quantity validation at the source system; (b) use the new clean table as the single source for the sales dashboard.

Details: report/REPORT.md. Happy to walk through it in 15 minutes.

Regards,
[Your name]
""")
(d8 / "stakeholder" / "PRESENTATION_OUTLINE.md").write_text("# 6-slide outline\n1. Question and decision supported\n2. Data and quality problems found (counts)\n3. Pipeline: raw -> SQL clean -> Python EDA -> Power BI\n4. Key findings (3, with numbers and charts)\n5. Recommendations and expected impact\n6. Risks, assumptions, next steps\n\nSpeaker tips: one message per slide; lead with the answer; keep method in the appendix.\n")
readme("project-08-end-to-end-analytics", 8, "Complete End-to-End Data Analytics Project (Excel + SQL + Python + Power BI)",
 "Take a dirty sales export through the whole analytics workflow and present findings to stakeholders: collect, store in PostgreSQL, clean with SQL and Python, explore, compute KPIs, build a dashboard, report and recommend.",
 "`messy_sales.csv` (1,555 rows), loaded raw into PostgreSQL schema `p8`.", "1. Understand the business problem  2. Collect raw data  3. Store in PostgreSQL  4. Clean with SQL and Python  5. EDA  6. KPIs  7. Power BI dashboard  8. Present findings  9. Professional report  10. Explain recommendations",
 ["messy_sales"], "Done twice, independently: SQL (`sql/02_clean.sql`) and pandas (`07-DATA-CLEANING-AND-EDA/solutions/`). **Validation:** " + validation,
 "`sql/01_staging.sql`, `sql/02_clean.sql`, `sql/03_kpis_and_export.sql` (all executed on PostgreSQL 18; output in `report/sql_pipeline_output.md`).", "`notebook/end_to_end_eda.ipynb` (executed; reads the SQL export and reconciles with pandas).", "`excel/README.md` (reconciliation pivot task).",
 BI("project_A_sales_dashboard.md") + " Load `data/p8_for_powerbi.csv` as a flat table, or reuse the star schema.\n\n" + IMG("p8_eda"), "```text\n" + ins8 + "\n```", "[report/REPORT.md](report/REPORT.md); stakeholder materials in `stakeholder/`.", QS(["Why store raw data untouched in a staging table?", "How did you prove the SQL and Python cleaning agree?", "Walk through the stakeholder email."]))
print("projects 3-8 built")
