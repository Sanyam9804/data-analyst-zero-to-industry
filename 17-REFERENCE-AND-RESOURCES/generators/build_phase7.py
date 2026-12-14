import lessonlib as L, nblib
from lessons_python import LESSONS
from py_bank import PB
made = L.build_module(LESSONS)
OUT = L.ROOT / "06-PYTHON-FOR-DATA-ANALYSIS"; (OUT/"exercises").mkdir(exist_ok=True); (OUT/"answers").mkdir(exist_ok=True); NB = OUT / "notebooks"
qs = ["# Python Exercises (questions only)\n\nData files: `15-PRACTICE-LAB/datasets/`. In a notebook start with:\n```python\nimport pandas as pd, numpy as np\nD = '../../15-PRACTICE-LAB/datasets/'\n```\nAnswers: `../answers/python_answers.md`.\n"]
an = ["# Python Answer Key\n\nEvery solution was executed; the printed result is what you should get.\n"]; topic = None
for n, (t, task, code) in enumerate(PB, 1):
    if t != topic: qs.append(f"\n## {t}\n"); an.append(f"\n## {t}\n"); topic = t
    out = L.run_py(code)
    qs.append(f"{n}. {task}")
    an.append(f"**{n}. {task}**\n```python\n{code.strip()}\n```\nOutput:\n```text\n{out}\n```\n")
(OUT/"exercises"/"python_exercises.md").write_text("\n".join(qs)+"\n"); (OUT/"answers"/"python_answers.md").write_text("\n".join(an))
HDR = "import pandas as pd, numpy as np\nimport matplotlib\nimport matplotlib.pyplot as plt\nimport seaborn as sns\npd.set_option('display.width', 160); pd.set_option('display.max_columns', 30)\nD = '../../15-PRACTICE-LAB/datasets/'"
NBS = {
"01_python_fundamentals.ipynb": [("md", "# Python fundamentals for analysts\nRun each cell (Shift+Enter). Edit values and re-run to learn. Exercises: `../exercises/python_exercises.md` (items 1-35)."),
 ("code", "revenue = 1250.5\norders = 25\naov = revenue / orders\nprint(f'AOV = Rs. {aov:,.2f}')\nprint(type(revenue), type(orders), type(aov))"),
 ("md", "## Collections"), ("code", "regions = ['North', 'South', 'North', 'West']\nprint(sorted(set(regions)))\ncounts = {r: regions.count(r) for r in set(regions)}\nprint(counts)"),
 ("md", "## Functions and comprehensions"), ("code", "def margin_pct(revenue, cost):\n    return None if revenue == 0 else round(100 * (revenue - cost) / revenue, 1)\n\n[margin_pct(r, c) for r, c in [(1000, 700), (0, 0), (500, 450)]]"),
 ("md", "## Errors and files"), ("code", "def safe_float(t):\n    try:\n        return float(str(t).replace(',', ''))\n    except ValueError:\n        return None\n[safe_float(x) for x in ['10', '1,200', 'abc']]"),
 ("md", "## Your turn\nWrite `cagr(start, end, years)` and test it with (100, 144, 2). Expected 0.2 (20%).")],
"02_numpy.ipynb": [("md", "# NumPy essentials"), ("code", "import numpy as np\nprice = np.array([100, 250, 400, 80]); qty = np.array([3, 1, 2, 10])\nrev = price * qty\nprint(rev, rev.sum(), rev.mean().round(1))"),
 ("code", "m = np.arange(12).reshape(3, 4)\nprint(m)\nprint('col sums', m.sum(axis=0), 'row sums', m.sum(axis=1))\nprint(m + np.array([100, 200, 300, 400]))  # broadcasting"),
 ("code", "rng = np.random.default_rng(42)\nx = rng.normal(100, 15, 1000)\nprint(x.mean().round(2), x.std().round(2), np.percentile(x, [25, 50, 75]).round(1))\nprint('share above 130:', (x > 130).mean())")],
"03_pandas_basics.ipynb": [("md", "# pandas basics on the sales data"), ("code", HDR), ("code", "s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])\ns.head()"),
 ("code", "print(s.shape)\ns.info()"), ("code", "s.describe().round(1)"), ("code", "s[(s.region == 'West') & (s.category == 'Electronics')].sort_values('revenue', ascending=False).head(5)[['order_id', 'product_name', 'revenue']]"),
 ("code", "s['margin_pct'] = (s.profit / s.revenue * 100).round(1)\ns.groupby('category').agg(revenue=('revenue', 'sum'), margin_pct=('margin_pct', 'mean')).round(1).sort_values('revenue', ascending=False)")],
"04_pandas_cleaning.ipynb": [("md", "# Cleaning the messy sales file\nGoal: apply every cleaning rule, count what changed, and compare with `07-DATA-CLEANING-AND-EDA/answers/`."), ("code", HDR),
 ("code", "raw = pd.read_csv(D + 'messy_sales.csv')\nlog = {}\nlog['rows_raw'] = len(raw)\nraw.isna().sum()[lambda x: x > 0]"),
 ("code", "df = raw.drop_duplicates().copy(); log['duplicates_removed'] = len(raw) - len(df)\ndf['region'] = df.region.str.strip().str.title()\ndf['category'] = df.category.replace({'Home and Kitchen': 'Home & Kitchen', 'Books&Stationery': 'Books & Stationery', 'Electronic': 'Electronics'})\ndf['unit_price'] = pd.to_numeric(df.unit_price.astype(str).str.replace(r'[^0-9.]', '', regex=True))\ndf['discount_pct'] = pd.to_numeric(df.discount_pct, errors='coerce')\nd1 = pd.to_datetime(df.order_date, format='%Y-%m-%d', errors='coerce'); d2 = pd.to_datetime(df.order_date, format='%d/%m/%Y', errors='coerce'); d3 = pd.to_datetime(df.order_date, format='%b %d, %Y', errors='coerce')\ndf['order_date'] = d1.fillna(d2).fillna(d3)\nlog['unparsed_dates'] = int(df.order_date.isna().sum())\nlog['invalid_quantity'] = int(((df.quantity <= 0) | (df.quantity > 50)).sum())\nlog"),
 ("code", "df['quantity_flag'] = np.where(df.quantity.isna(), 'missing', np.where((df.quantity <= 0) | (df.quantity > 50), 'invalid', 'ok'))\ndf.quantity_flag.value_counts()"),
 ("code", "clean = df[df.quantity_flag == 'ok'].copy()\nclean['revenue_check'] = (clean.quantity * clean.unit_price * (1 - clean.discount_pct.fillna(0) / 100)).round(2)\nprint(len(clean), round(clean.revenue_check.sum()))")],
"05_visualization.ipynb": [("md", "# Visualisation with matplotlib and seaborn"), ("code", HDR + "\n%matplotlib inline"),
 ("code", "s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])\nm = s.resample('MS', on='order_date').revenue.sum() / 1e6\nfig, ax = plt.subplots(figsize=(9, 3.5)); ax.plot(m.index, m.values, marker='o'); ax.set_title('Monthly revenue (Rs. million)'); ax.set_ylabel('Rs. million'); plt.tight_layout(); plt.show()"),
 ("code", "cat = s.groupby('category').revenue.sum().sort_values() / 1e6\ncat.plot.barh(figsize=(7, 3), color='#2E75B6', title='Revenue by category (Rs. million)'); plt.tight_layout(); plt.show()"),
 ("code", "plt.figure(figsize=(6, 3)); sns.histplot(s.revenue.clip(upper=s.revenue.quantile(.99)), bins=40); plt.title('Revenue per line (clipped at p99)'); plt.show()"),
 ("code", "plt.figure(figsize=(7, 3.5)); sns.boxplot(data=s, x='category', y='profit'); plt.xticks(rotation=25); plt.title('Profit per line by category'); plt.tight_layout(); plt.show()"),
 ("code", "h = pd.read_csv(D + 'hr_attrition.csv')\nplt.figure(figsize=(5, 4)); sns.heatmap(h[['age', 'monthly_income', 'years_at_company', 'job_satisfaction', 'distance_from_home_km']].corr(), annot=True, cmap='coolwarm', center=0, fmt='.2f'); plt.title('Correlation matrix (HR)'); plt.tight_layout(); plt.show()")],
"06_eda_workflow.ipynb": [("md", "# EDA workflow: churn dataset\nChecklist: shape -> types -> missing -> distributions -> segments -> relationships -> insights."), ("code", HDR),
 ("code", "c = pd.read_csv(D + 'churn.csv')\nprint(c.shape)\nprof = pd.DataFrame({'dtype': c.dtypes.astype(str), 'missing_%': (c.isna().mean() * 100).round(1), 'unique': c.nunique()})\nprof"),
 ("code", "c['churn_flag'] = (c.churned == 'Yes').astype(int)\nprint('overall churn:', c.churn_flag.mean().round(3))\nfor col in ['contract', 'plan', 'payment_method']:\n    print(c.groupby(col).churn_flag.agg(['mean', 'size']).round(3), '\\n')"),
 ("code", "c['tenure_band'] = pd.cut(c.tenure_months, [-1, 5, 11, 23, 999], labels=['0-5', '6-11', '12-23', '24+'])\nax = c.groupby('tenure_band', observed=True).churn_flag.mean().plot.bar(figsize=(5, 3), title='Churn rate by tenure band'); plt.show()"),
 ("code", "c.groupby('support_tickets_6m').churn_flag.agg(['mean', 'size']).round(3).head(8)"),
 ("md", "## Findings (fill in your own)\n1. Contract type is the strongest driver ...\n2. Tenure ...\n3. Support tickets ...\n\n**Recommendation:** ...")],
"07_automation_and_api.ipynb": [("md", "# Automated reporting and APIs\nThe API cell below uses a local JSON string so it runs offline; the commented block shows the real `requests` pattern."), ("code", HDR + "\nimport json"),
 ("code", "payload = json.loads('{\"base\": \"INR\", \"rates\": {\"USD\": 0.012, \"EUR\": 0.011}}')\nprint(payload['rates'])\n# import requests, os\n# r = requests.get('https://api.example.com/rates', params={'base': 'INR'}, headers={'Authorization': os.environ['API_KEY']}, timeout=10)\n# r.raise_for_status(); data = r.json()"),
 ("code", "s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])\ns['year'] = s.order_date.dt.year\nkpi = s.groupby('year').agg(revenue=('revenue', 'sum'), profit=('profit', 'sum'), orders=('order_id', 'nunique')).round(0)\nkpi['margin_%'] = (100 * kpi.profit / kpi.revenue).round(1)\nregion = s.pivot_table(index='region', columns='year', values='revenue', aggfunc='sum').round(0)\nkpi"),
 ("code", "import tempfile, os\nout = os.path.join(tempfile.gettempdir(), 'monthly_report.xlsx')\nwith pd.ExcelWriter(out) as w:\n    kpi.to_excel(w, sheet_name='KPIs'); region.to_excel(w, sheet_name='Region x Year')\nprint('written', os.path.exists(out))")],
}
bad = []
for name, cells in NBS.items():
    nb = nblib.build(NB / name, cells); e = nblib.has_errors(nb)
    if e: bad.append(name)
    print(name, "OK" if not e else "ERRORS")
L.write_index("06-PYTHON-FOR-DATA-ANALYSIS", "Level 6 - Python for Data Analysis", f"Python for analysts: fundamentals, NumPy, pandas, visualisation, EDA and automation. 10 lessons, 7 executed notebooks, {len(PB)} exercises with executed answers.", made,
 extra=f"## Notebooks (all executed top to bottom when built)\n" + "\n".join(f"- [{n}](notebooks/{n})" for n in NBS) + f"\n\n## Exercises\n- [Questions](exercises/python_exercises.md) ({len(PB)})\n- [Answers](answers/python_answers.md)\n\n## Setup\n```bash\npython -m venv .venv && source .venv/bin/activate\npip install -r ../17-REFERENCE-AND-RESOURCES/requirements.txt\njupyter lab\n```\n")
L.update_tracker("PYTHON_TRACKER.md", "Python Tracker", made, extra_rows=f"\n- [ ] Exercises 1-{len(PB)}: ___ / {len(PB)} correct\n- [ ] Notebooks 01-07 re-run by me\n")
print(len(made), "lessons", len(PB), "exercises", "bad notebooks:", bad)
