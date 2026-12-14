from lessonlib import mk
M = "06-PYTHON-FOR-DATA-ANALYSIS"
def P(*a, **k): return mk(M, *a, kind="python", prereq=k.pop("prereq", "Previous lesson."), **k)
LESSONS = [
P("python-fundamentals", "Lesson 1: Python Fundamentals (Variables, Types, Operators, Strings)",
 "Learn only the Python an analyst needs first: storing values, doing arithmetic and working with text.",
 ["Create variables and identify int, float, str, bool, None", "Use arithmetic, comparison and logical operators", "Format and manipulate strings", "Read error messages"],
 """
- **Variable:** a name pointing to a value: `revenue = 1250.5`. Names use letters, digits, underscores; case-sensitive; no spaces.
- **Types:** `int` (7), `float` (7.5), `str` ("Pune"), `bool` (True/False), `NoneType` (None = nothing). `type(x)` shows it; convert with `int()`, `float()`, `str()`.
- **Operators:** `+ - * /` (always float), `//` floor division, `%` remainder, `**` power; comparisons `== != < > <= >=`; logic `and or not`; membership `in`.
- **Strings:** `"abc".upper()`, `.lower()`, `.strip()`, `.replace(a,b)`, `.split(",")`, slicing `s[0:3]`, f-strings `f"Revenue: {rev:,.2f}"`.
- Python counts from 0. Indentation (4 spaces) defines blocks.""",
 "Every later step (pandas, SQL strings, automation) builds on these basics.", "Build a dynamic report title: f\"Sales report for {region} - {year}\".",
 "x = 10; y = 3\nx / y   # 3.333\nx // y  # 3\nx % y   # 1\nf\"{value:,.2f}\"",
 [("revenue = 1250.5", "A float variable."), ("orders = 25", "An integer."), ("aov = revenue / orders", "Division gives a float (50.02)."), ("region = '  north '", "A string with spaces and lower case."), ("clean = region.strip().title()", "Remove spaces, capitalise: 'North'."), ("print(f'{clean}: AOV Rs. {aov:,.2f} from {orders} orders')", "f-string with number formatting."), ("print(type(aov), type(orders), type(clean))", "Check the types.")],
 "Given price = 499, qty = 3, discount_pct = 15: compute revenue after discount and print `Revenue: Rs. 1,272.45`.", "price, qty, discount_pct = 499, 3, 15\nrev = price * qty * (1 - discount_pct / 100)\nprint(f'Revenue: Rs. {rev:,.2f}')", "Percent -> fraction (divide by 100); f-string formats with commas.",
 ["Using = instead of ==.", "Mixing int and str: '5' + 3.", "Forgetting that / returns float.", "Indentation errors."], ["Meaningful variable names (snake_case).", "Use f-strings.", "Print intermediate values while debugging."],
 [("What type is 7/2?", "float (3.5)."), ("What does % do?", "Remainder.")], [("How do you remove spaces from both ends?", "text.strip().")], [("Why is '10' + 5 an error?", "Cannot add str and int; convert with int('10') + 5.")], [("Is Python case sensitive?", "Yes: Revenue and revenue are different names.")], prereq="None."),

P("python-collections", "Lesson 2: Lists, Tuples, Sets and Dictionaries",
 "Collections hold many values together. Dictionaries and lists mirror rows and columns of data.",
 ["Use lists, tuples, sets and dicts", "Index, slice and update them", "Loop through collections", "Choose the right collection"],
 """
| Type | Syntax | Ordered | Mutable | Duplicates | Use |
|---|---|---|---|---|---|
| list | `[1, 2, 3]` | yes | yes | yes | sequences of values |
| tuple | `(1, 2)` | yes | no | yes | fixed records |
| set | `{1, 2}` | no | yes | no | unique values, membership, set maths |
| dict | `{"a": 1}` | yes (insertion) | yes | keys unique | lookup by key, a record |

List methods: `append, extend, insert, remove, pop, sort, reverse, index, count`; `len(x)`, `sum(x)`, `min/max`. Slicing `x[1:4]`, `x[-1]`. Dict methods: `get(k, default)`, `keys(), values(), items()`, `update`. Sets: `a | b`, `a & b`, `a - b`.
A list of dicts is the natural format for JSON/API data and converts directly to a pandas DataFrame.""",
 "Cleaning (unique values), lookups (mappings) and API responses are all collection tasks.", "Mapping messy city names to clean ones with a dict.",
 "lst = [10, 20]; lst.append(30)\nd = {'north': 'North'}; d.get('south', 'Unknown')\nset(lst) & {20, 99}",
 [("regions = ['North', 'South', 'North', 'West', 'South']", "A list with duplicates."), ("unique = sorted(set(regions))", "set removes duplicates; sorted returns a list."), ("counts = {r: regions.count(r) for r in unique}", "Dict comprehension: frequency table."), ("print(unique); print(counts)", "Show both."), ("fix = {'bombay': 'Mumbai', 'bangalore': 'Bengaluru'}", "A mapping dict."), ("print(fix.get('bombay', 'unchanged'), fix.get('pune', 'unchanged'))", "get with default avoids KeyError.")],
 "From orders = [('A', 120), ('B', 80), ('A', 50), ('C', 200), ('B', 20)] build a dict of total amount per customer.", "orders = [('A', 120), ('B', 80), ('A', 50), ('C', 200), ('B', 20)]\ntotals = {}\nfor cust, amt in orders:\n    totals[cust] = totals.get(cust, 0) + amt\nprint(totals)", "get(key, 0) starts each total at zero.",
 ["Modifying a list while looping over it.", "KeyError from missing dict keys.", "Assuming sets keep order.", "Confusing list.sort() (in place) with sorted()."], ["Use dict.get.", "Use sets for membership tests.", "Keep records as dicts."],
 [("How do you get the last item of a list?", "lst[-1].")], [("Difference between list and tuple?", "Tuples are immutable.")], [("Why use a set to dedupe?", "Sets hold unique values; membership tests are fast.")], [("When use a dict over a list?", "When you look things up by key.")]),

P("python-control-functions", "Lesson 3: Conditions, Loops, Functions and Comprehensions",
 "Control flow and functions let you automate repeated analysis steps.",
 ["Write if/elif/else", "Use for and while loops", "Write functions with parameters and return values", "Write list and dict comprehensions", "Use lambda, map and sorted with key"],
 """
- `if cond: ... elif cond: ... else: ...`. Loops: `for x in items:`, `for i, x in enumerate(items):`, `for k, v in d.items():`, `while cond:`; `break`, `continue`; `range(n)`.
- **Function:** `def name(arg1, arg2=default): ... return value`. Docstrings describe purpose. Keep functions small and pure.
- **Comprehensions:** `[x*2 for x in nums if x > 0]`, `{k: v for k, v in pairs}`.
- **lambda** = tiny anonymous function: `sorted(rows, key=lambda r: r['revenue'], reverse=True)`.
- **Scope:** variables inside functions are local.""",
 "Reusable functions turn a one-off script into a report you can rerun every month.", "A function `margin_pct(revenue, cost)` used across all analyses.",
 "def f(x, y=1):\n    return x + y\n[ f(i) for i in range(3) if i != 1 ]",
 [("def margin_pct(revenue, cost):", "Define a function with two inputs."), ("    if revenue == 0:", "Guard against division by zero."), ("        return None", "Return nothing meaningful."), ("    return round(100 * (revenue - cost) / revenue, 1)", "Return the percentage."), ("rows = [(1000, 700), (0, 0), (500, 450)]", "Test data."), ("print([margin_pct(r, c) for r, c in rows])", "List comprehension calling the function.")],
 "Write a function `band(salary)` returning 'High' (>=100000), 'Mid' (>=50000) or 'Low', then apply it to [30000, 75000, 120000].", "def band(salary):\n    if salary >= 100000:\n        return 'High'\n    elif salary >= 50000:\n        return 'Mid'\n    return 'Low'\nprint([band(s) for s in [30000, 75000, 120000]])", "Check the highest threshold first.",
 ["Forgetting return (function gives None).", "Mutable default arguments.", "Off-by-one with range.", "Infinite while loops."], ["Docstrings.", "One purpose per function.", "Prefer comprehensions for simple transforms."],
 [("What does range(3) produce?", "0, 1, 2.")], [("What is a lambda?", "A one-line anonymous function.")], [("Why avoid mutable default arguments?", "The same list/dict is reused across calls.")], [("Write a function to compute AOV.", "def aov(revenue, orders): return revenue / orders if orders else None")]),

P("python-files-errors-oop", "Lesson 4: Exceptions, File Handling, Modules and OOP Basics",
 "Make scripts robust, read and write files, reuse code and understand classes.",
 ["Handle errors with try/except", "Read and write text, CSV and JSON files", "Import modules and write your own", "Define a simple class"],
 """
- **Exceptions:** `try: ... except ValueError as e: ... else: ... finally: ...`. Raise with `raise ValueError("message")`.
- **Files:** `with open(path, 'r', encoding='utf-8') as f: text = f.read()`. `csv` and `json` modules; `pathlib.Path` for paths.
- **Modules:** `import math`, `from pathlib import Path`; your own file `utils.py` can be imported. Install packages with `pip install pandas`.
- **OOP:** a class bundles data and functions: 
```python
class Order:
    def __init__(self, amount, status):
        self.amount = amount; self.status = status
    def is_valid(self):
        return self.status != 'Cancelled'
```
Analysts mostly *use* classes (DataFrame, Series); writing simple ones helps with pipelines.""",
 "Real data files are messy; code must not crash on one bad row.", "Skip unreadable rows, log them, continue.",
 "try:\n    ...\nexcept Exception as e:\n    print(e)\nwith open('f.txt') as f: ...",
 [("import json", "Standard library module."), ("raw = '{\"order_id\": 1, \"amount\": \"1,299\"}'", "A JSON string with a text amount."), ("rec = json.loads(raw)", "Parse JSON into a dict."), ("try:", "Start protected block."), ("    amt = float(rec['amount'].replace(',', ''))", "Remove the comma and convert."), ("except (ValueError, KeyError) as e:", "Catch expected problems only."), ("    amt = None; print('bad amount', e)", "Handle gracefully."), ("print(rec['order_id'], amt)", "Prints 1 1299.0.")],
 "Write a function `safe_float(text)` that returns float(text) or None when conversion fails; test with ['10', '1,200', 'abc'].", "def safe_float(t):\n    try:\n        return float(str(t).replace(',', ''))\n    except ValueError:\n        return None\nprint([safe_float(x) for x in ['10', '1,200', 'abc']])", "Catches only ValueError.",
 ["Bare except hiding bugs.", "Not closing files (use with).", "Hard-coded absolute paths.", "Forgetting encoding."], ["Use pathlib.", "Log errors with counts.", "Catch specific exceptions."],
 [("What does with open() do?", "Opens a file and closes it automatically.")], [("try/except use?", "Handle runtime errors without crashing.")], [("When is a class useful?", "To group state and behaviour, e.g., a reusable report generator.")], [("What is a module?", "A Python file whose names you can import.")]),

P("numpy-basics", "Lesson 5: NumPy (Arrays, Indexing, Broadcasting, Aggregations)",
 "NumPy provides fast arrays, the foundation of pandas and scientific Python.",
 ["Create arrays", "Index, slice and reshape", "Apply vectorised maths and broadcasting", "Aggregate and compute statistics"],
 """
- Create: `np.array([1,2,3])`, `np.arange(0,10,2)`, `np.linspace(0,1,5)`, `np.zeros((2,3))`, `np.ones`, `np.random.default_rng(42).normal(...)`.
- Attributes: `.shape`, `.dtype`, `.ndim`, `.size`. Reshape: `a.reshape(2,3)`, `a.T`.
- Indexing: `a[0]`, `a[1,2]`, slices `a[:, 0]`, boolean masks `a[a > 5]`.
- **Vectorisation:** `a * 2`, `a + b` operate element-wise without loops (fast).
- **Broadcasting:** arrays of different shapes combine if dimensions are compatible: `(3,3) + (3,)` adds the row to every row.
- Aggregations: `sum, mean, median, std, var, min, max, percentile, cumsum`, with `axis=0` (columns) or `axis=1` (rows). `np.where(cond, a, b)` = vectorised IF.""",
 "pandas columns are NumPy arrays; vectorised thinking replaces slow loops.", "Compute margin for 20,000 rows in one line.",
 "np.where(a > 0, 'pos', 'neg')\na.mean(axis=0)",
 [("import numpy as np", "Import NumPy."), ("price = np.array([100, 250, 400, 80])", "Prices."), ("qty = np.array([3, 1, 2, 10])", "Quantities."), ("rev = price * qty", "Element-wise multiply: no loop."), ("print(rev, rev.sum(), rev.mean())", "Array, total and mean."), ("print(np.where(rev > 500, 'big', 'small'))", "Vectorised IF."), ("m = np.arange(6).reshape(2, 3)", "2x3 matrix."), ("print(m.sum(axis=0), m.sum(axis=1))", "Column sums and row sums.")],
 "Given scores = np.array([62, 75, 88, 45, 93, 70]), standardise to z-scores and report how many are above 1 SD.", "import numpy as np\ns = np.array([62, 75, 88, 45, 93, 70])\nz = (s - s.mean()) / s.std()\nprint(z.round(2), (z > 1).sum())", "Vectorised z = (x-mean)/std.",
 ["Using Python loops on big arrays.", "Mixing shapes incorrectly.", "Forgetting the axis argument."], ["Prefer vectorised operations.", "Check .shape often."],
 [("What does arr.shape return?", "A tuple of dimensions.")], [("What is broadcasting?", "Automatic expansion of smaller arrays to match larger shapes in operations.")], [("axis=0 vs axis=1?", "0 = down the rows (per column); 1 = across columns (per row).")], [("Why is NumPy fast?", "Contiguous typed memory and C-level vectorised loops.")]),

P("pandas-basics", "Lesson 6: Pandas Basics (Series, DataFrames, Reading, Selecting, Filtering, Sorting)",
 "pandas is the analyst's main Python tool: a DataFrame is an Excel sheet or SQL table in code.",
 ["Read CSV, Excel and JSON", "Inspect with head, info, describe, shape, dtypes", "Select columns, filter rows with conditions, sort", "Use loc and iloc"],
 """
- **Read:** `pd.read_csv(path)`, `pd.read_excel(path, sheet_name=...)`, `pd.read_json(path)`. Options: `parse_dates=[...]`, `usecols`, `dtype`, `na_values`.
- **Inspect:** `df.head()`, `df.shape`, `df.info()`, `df.describe()`, `df.dtypes`, `df['col'].value_counts()`, `df.isna().sum()`.
- **Select:** `df['col']` (Series), `df[['a','b']]` (DataFrame), `df.loc[rows, cols]` (labels/conditions), `df.iloc[0:5, 0:3]` (positions).
- **Filter:** `df[df.revenue > 1000]`; combine with `&`, `|`, `~` and brackets: `df[(df.region == 'North') & (df.revenue > 1000)]`; `.isin([...])`, `.between(a, b)`, `.str.contains('x')`.
- **Sort:** `df.sort_values(['region','revenue'], ascending=[True, False])`.
- **New columns:** `df['margin'] = df.revenue - df.cost`.
- SQL mapping: `SELECT` -> column selection, `WHERE` -> boolean mask, `ORDER BY` -> sort_values.""",
 "It replaces repetitive Excel work and scales to millions of rows.", "Load sales_flat.csv, filter Electronics in the West, sort by revenue.",
 "df = pd.read_csv(path, parse_dates=['order_date'])\ndf[(df.region == 'West') & (df.category == 'Electronics')].sort_values('revenue', ascending=False)",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load with dates parsed."), ("print(s.shape)", "Rows and columns."), ("print(s[['order_id', 'category', 'revenue']].head(3))", "Pick three columns, first rows."), ("west = s[(s.region == 'West') & (s.category == 'Electronics')]", "Boolean filter with two conditions."), ("print(len(west), round(west.revenue.sum()))", "Count and total."), ("print(west.sort_values('revenue', ascending=False)[['order_id', 'revenue']].head(3))", "Top three lines."), ("print(s.loc[s.revenue > 40000, ['order_id', 'product_name', 'revenue']].head(3))", "loc with a condition and a column list.")],
 "How many Returned lines are there in sales_flat and what is their total revenue?", "s = pd.read_csv(D+'sales_flat.csv')\nr = s[s.status == 'Returned']\nprint(len(r), round(r.revenue.sum(), 2))", "Boolean mask then aggregate.",
 ["Using and/or instead of &/| in conditions.", "Missing brackets around conditions.", "Chained assignment warnings (use .loc).", "Forgetting parse_dates."], ["Inspect before analysing.", "Use .copy() when making a modified subset."],
 [("How do you see the first rows?", "df.head().")], [("loc vs iloc?", "loc uses labels/conditions; iloc uses integer positions.")], [("Why use & not 'and' in filters?", "pandas compares element-wise; & works on Series, 'and' does not.")], [("How do you count missing values per column?", "df.isna().sum().")], prereq="Lessons 1-5."),

P("pandas-cleaning-transform", "Lesson 7: Pandas Data Cleaning and Transformation",
 "Fix real-world messiness: missing values, duplicates, types, text and outliers.",
 ["Handle missing values (drop, fill, flag)", "Remove duplicates", "Convert types and parse dates", "Clean text with .str", "Use apply, map and replace; cap outliers"],
 """
- **Missing:** `df.isna().sum()`, `df.dropna(subset=[...])`, `df.fillna({'col': 0})`, fill with median `df.col.fillna(df.col.median())`; add a flag column before filling.
- **Duplicates:** `df.duplicated().sum()`, `df.drop_duplicates(subset=[...], keep='first')`.
- **Types:** `pd.to_numeric(s, errors='coerce')`, `pd.to_datetime(s, errors='coerce', dayfirst=True)`, `s.astype('category')`.
- **Text:** `s.str.strip().str.title()`, `.str.replace(r'[^\\d.]', '', regex=True)`, `.str.lower()`, `.str.contains()`.
- **Map/replace:** `s.map({'M':'Male','F':'Female'})`, `s.replace({'Bangalore':'Bengaluru'})`.
- **Apply:** `df.apply(func, axis=1)`; prefer vectorised code, use apply only when needed.
- **Outliers:** IQR fences, `clip(lower, upper)`, flag don't delete.
- **Always log counts** before/after each rule.""",
 "Analysts spend most of their time here; the cleaning log is part of a trustworthy report.", "messy_sales.csv has text prices, mixed dates, duplicates - this lesson fixes them.",
 "pd.to_numeric(s.str.replace(r'[^\\d.]', '', regex=True))\ndf.drop_duplicates()",
 [("m = pd.read_csv(D + 'messy_sales.csv')", "Load the messy file."), ("print(len(m), m.duplicated().sum())", "Rows and exact duplicates."), ("m = m.drop_duplicates()", "Remove duplicates."), ("m['region'] = m.region.str.strip().str.title()", "Standardise text."), ("m['unit_price'] = pd.to_numeric(m.unit_price.astype(str).str.replace(r'[^0-9.]', '', regex=True))", "Strip 'Rs. ' and commas then convert."), ("m['discount_pct'] = pd.to_numeric(m.discount_pct, errors='coerce')", "'N/A' becomes NaN."), ("print(len(m), m.region.unique())", "Row count and clean regions."), ("print(m[['unit_price', 'discount_pct']].describe().round(1))", "Types are now numeric.")],
 "In messy_sales.csv count rows where quantity is missing, negative or zero, and rows where quantity > 50.", "m = pd.read_csv(D+'messy_sales.csv')\nbad = m.quantity.isna() | (m.quantity <= 0)\nprint(bad.sum(), (m.quantity > 50).sum())", "isna() | <= 0 captures missing and invalid values.",
 ["Dropping rows without recording how many.", "Filling NaN with 0 when 0 is meaningful.", "Parsing dates without dayfirst when needed.", "Chained assignment."], ["Keep raw untouched.", "Write a cleaning function.", "Assert expectations after cleaning (no duplicates, no nulls)."],
 [("How do you drop duplicates?", "df.drop_duplicates().")], [("errors='coerce' does what?", "Turns unparseable values into NaN instead of raising.")], [("When fill with median vs mean?", "Median for skewed data/outliers.")], [("How do you document cleaning?", "A log of rules and counts changed per rule.")]),

P("pandas-groupby-merge-time", "Lesson 8: GroupBy, Merge, Pivot, DateTime and String Operations",
 "Summarise, combine and reshape data: the pandas equivalent of GROUP BY, JOIN and pivot tables.",
 ["Group and aggregate with groupby/agg", "Merge, join and concat DataFrames", "Create pivot tables and crosstabs", "Work with datetime (resample, dt accessor)", "Export results"],
 """
- **GroupBy:** `df.groupby('region').revenue.sum()`; several metrics: `df.groupby(['region','category']).agg(revenue=('revenue','sum'), orders=('order_id','nunique'), avg=('revenue','mean'))`; `.reset_index()`; `.transform('sum')` keeps row count (for % of group).
- **Merge:** `a.merge(b, on='key', how='left')` (inner/left/right/outer); `validate='m:1'` catches duplicate keys; `pd.concat([a, b])` stacks.
- **Pivot:** `pd.pivot_table(df, index='region', columns='year', values='revenue', aggfunc='sum')`; `pd.crosstab(a, b, normalize='index')`.
- **DateTime:** `df.date.dt.year/month/day_name()`, `df.set_index('date').resample('M').revenue.sum()`, `pd.Grouper(freq='M')`.
- **Export:** `df.to_csv(path, index=False)`, `to_excel`, `to_json`.""",
 "These five operations produce nearly every business table and chart.", "Revenue by region and year, merged with targets, exported to Excel.",
 "df.groupby(keys).agg(name=('col','func'))\na.merge(b, on='key', how='left')\ndf.resample('M', on='date')",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load."), ("s['year'] = s.order_date.dt.year", "Extract year."), ("g = s.groupby(['year', 'region']).agg(revenue=('revenue', 'sum'), orders=('order_id', 'nunique')).reset_index()", "Two metrics per year and region."), ("print(g.head(5).round(0))", "First rows."), ("p = s.pivot_table(index='region', columns='year', values='revenue', aggfunc='sum')", "Region x year matrix."), ("print((p[2025] / p[2024] - 1).round(3))", "Growth by region."), ("m = s.resample('MS', on='order_date').revenue.sum()", "Monthly revenue series."), ("print(m.tail(3).round(0))", "Last three months.")],
 "Compute revenue share (%) of each category within each region using groupby + transform.", "s = pd.read_csv(D+'sales_flat.csv')\ng = s.groupby(['region','category']).revenue.sum().reset_index()\ng['share'] = (100*g.revenue/g.groupby('region').revenue.transform('sum')).round(1)\nprint(g.sort_values(['region','share'], ascending=[True,False]).head(6))", "transform returns the region total on every row, so division gives the share.",
 ["Merging on non-unique keys (row explosion).", "Forgetting reset_index.", "Averaging averages.", "Timezone/date format confusion."], ["Use validate in merge.", "Check row counts after joins.", "Use named aggregation."],
 [("How do you count unique customers per region?", "groupby('region').customer_id.nunique().")], [("inner vs left merge?", "inner keeps matches; left keeps all left rows.")], [("What does transform do?", "Returns a result aligned to the original rows, e.g., group totals for percentages.")], [("pivot_table vs groupby?", "pivot_table reshapes with columns; groupby returns long format.")]),

P("python-visualization", "Lesson 9: Data Visualisation with Matplotlib and Seaborn",
 "Charts reveal patterns that tables hide; learn the standard set and when to use each.",
 ["Create line, bar, histogram, scatter, box plots and heatmaps", "Label and style charts", "Plot a correlation matrix", "Save figures"],
 """
- **Matplotlib** (low level): `fig, ax = plt.subplots(figsize=(8,4)); ax.plot(x, y); ax.set_title(...); ax.set_xlabel(...); plt.tight_layout(); plt.savefig('x.png', dpi=150)`.
- **Seaborn** (high level, pandas friendly): `sns.histplot(df.col, bins=30)`, `sns.barplot(data=df, x='region', y='revenue', estimator='sum')`, `sns.boxplot(data=df, x='category', y='revenue')`, `sns.scatterplot`, `sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', center=0)`.
- Choose: distribution -> histogram/box; comparison -> bar; trend -> line; relationship -> scatter; correlations -> heatmap.
- Rules: title states the point, labelled axes with units, sorted bars, limited colours, no clutter. Use `plt.show()` in notebooks; use `matplotlib.use('Agg')` in scripts without a display.""",
 "Insight communication depends on clear charts.", "Monthly revenue line + category bar for a report.",
 "sns.histplot(data=df, x='col'); plt.savefig('chart.png')",
 [("import matplotlib; matplotlib.use('Agg')", "Non-interactive backend (works in scripts)."), ("import matplotlib.pyplot as plt", "Import pyplot."), ("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load."), ("m = s.resample('MS', on='order_date').revenue.sum() / 1e6", "Monthly revenue in millions."), ("fig, ax = plt.subplots(figsize=(8, 3.5))", "Create a canvas."), ("ax.plot(m.index, m.values, marker='o'); ax.set_title('Monthly revenue (Rs. million)'); ax.set_ylabel('Rs. million')", "Draw and label."), ("fig.tight_layout(); fig.savefig('monthly_revenue.png', dpi=120)", "Save the figure to a file."), ("print('saved', round(m.max(), 2), m.idxmax().strftime('%b %Y'))", "Best month printed for a text check.")],
 "Create a histogram of `revenue` (clip at the 99th percentile) and a boxplot of revenue by category. State what the shapes tell you.", "import matplotlib; matplotlib.use('Agg')\nimport matplotlib.pyplot as plt, seaborn as sns\ns = pd.read_csv(D+'sales_flat.csv')\nclip = s.revenue.clip(upper=s.revenue.quantile(.99))\nsns.histplot(clip, bins=40); plt.savefig('hist.png')\nprint(round(clip.skew(),2))", "Right-skewed distribution: most lines are small, a few large (see skew).",
 ["Pie charts with many slices.", "Truncated bar axes.", "Unlabelled axes.", "Too many colours."], ["Annotate the key point.", "Consistent palette.", "Export at 150 dpi for reports."],
 [("Which chart for trend?", "Line.")], [("Why histogram?", "Shows the distribution shape.")], [("What does a boxplot show?", "Median, quartiles, whiskers and outliers.")], [("How do you save a chart?", "plt.savefig('file.png', dpi=150).")]),

P("python-eda-reporting-apis", "Lesson 10: EDA, Profiling, Feature Engineering, Automated Reporting, APIs and Jupyter",
 "Put it all together: a repeatable exploratory analysis workflow, simple feature engineering, API data and report automation.",
 ["Run a systematic EDA", "Profile data quality", "Engineer simple features", "Call a REST API with requests (and parse JSON)", "Automate an Excel/HTML report", "Use Jupyter notebooks effectively"],
 """
**EDA checklist:** shape/dtypes -> missing/duplicates -> distributions (histograms) -> categories (value_counts) -> relationships (corr, groupby) -> time trends -> outliers -> hypotheses -> summary.
**Profiling:** per column: type, % missing, unique count, min/max, top values. A 10-line function can profile any DataFrame.
**Feature engineering basics:** date parts (month, weekday), ratios (profit margin), bins (`pd.cut`/`qcut`), flags (`is_weekend`), aggregates per customer (orders, total spend, recency), one-hot encoding (`pd.get_dummies`).
**APIs:** `requests.get(url, params=..., timeout=10)`; `r.raise_for_status()`; `r.json()`; pagination; keep secrets in environment variables; respect rate limits. (Network access is not needed for this lesson's demo: it parses a JSON string.)
**Automated reporting:** compute tables with pandas, write with `pd.ExcelWriter` (multiple sheets) or build HTML/markdown, schedule with cron/Task Scheduler.
**Jupyter:** cells run in order; restart and run all before sharing; keep narrative in Markdown; do not commit secrets or huge outputs.""",
 "This is the day-to-day workflow of a Python-using analyst.", "Monthly script writes Excel with KPIs and charts for managers.",
 "pd.get_dummies(df, columns=['segment'])\nrequests.get(url, timeout=10).json()\nwith pd.ExcelWriter('out.xlsx') as w: df.to_excel(w, 'Sheet1')",
 [("c = pd.read_csv(D + 'churn.csv')", "Load churn data."), ("prof = pd.DataFrame({'dtype': c.dtypes.astype(str), 'missing_%': (c.isna().mean()*100).round(1), 'unique': c.nunique()})", "A mini data-profile table."), ("print(prof.head(8))", "Profile of the first columns."), ("c['tenure_band'] = pd.cut(c.tenure_months, [-1, 5, 11, 23, 999], labels=['0-5', '6-11', '12-23', '24+'])", "Feature: tenure bands."), ("c['churn_flag'] = (c.churned == 'Yes').astype(int)", "Numeric target flag."), ("print(c.groupby('tenure_band', observed=True).churn_flag.mean().round(3))", "Churn rate by band: churn falls with tenure."), ("import json; payload = json.loads('{\"rates\": {\"USD\": 0.012, \"EUR\": 0.011}}')", "Simulated API response."), ("print(payload['rates']['USD'])", "Read a value from the JSON.")],
 "Engineer features per customer from sales_flat: orders, total revenue, average order value, days since last order (as of 2025-12-31). Print the top 3 customers by revenue.", "s = pd.read_csv(D+'sales_flat.csv', parse_dates=['order_date'])\nf = s.groupby('customer_id').agg(orders=('order_id','nunique'), revenue=('revenue','sum'), last=('order_date','max'))\nf['aov'] = f.revenue/f.orders\nf['recency_days'] = (pd.Timestamp('2025-12-31') - f['last']).dt.days\nprint(f.sort_values('revenue', ascending=False).head(3).round(1))", "One groupby builds the customer feature table (the basis for RFM and segmentation).",
 ["Running notebook cells out of order.", "Leaking the target into features.", "Hard-coding API keys.", "No timeout on requests."], ["Restart & Run All before sharing.", "Wrap steps in functions.", "Store secrets in environment variables."],
 [("What is EDA?", "Exploring data to understand structure, quality, patterns before modelling/reporting.")], [("What does pd.cut do?", "Bins numeric values into intervals.")], [("How do you avoid exposing an API key?", "Environment variables or a secrets manager, never in the code or GitHub.")], [("What is feature engineering?", "Creating informative variables from raw data.")]),
]
