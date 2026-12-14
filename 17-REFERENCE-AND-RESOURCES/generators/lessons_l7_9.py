from lessonlib import mk
M7, M8, M9, M10 = "07-DATA-CLEANING-AND-EDA", "08-BUSINESS-INTELLIGENCE", "09-ADVANCED-ANALYTICS", "10-DATA-ANALYST-TOOLS"
import ast
def _is_code(src):
    try: ast.parse(src); return True
    except SyntaxError: return False
def P(m, *a, **k):
    sol = a[10]  # solution text (slug,title,intro,objectives,concept,importance,example,syntax,lines,task,solution)
    ek = "python" if _is_code(sol) else "text"
    return mk(m, *a, kind=k.pop("kind", "python"), ex_kind=ek, prereq=k.pop("prereq", "Python lessons (pandas) and SQL basics."), **k)
S = "s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])\n"

L7 = [
P(M7, "cleaning-workflow-and-profiling", "Lesson 1: The Professional Cleaning Workflow - Requirements, Inspection and Profiling",
 "A repeatable seven-step method to go from a raw file to analysis-ready data, starting with understanding what the business needs.",
 ["Translate a business request into data requirements", "Inspect and profile a dataset", "Identify data-quality issue types", "Write a cleaning plan before changing anything"],
 """
**The 7 steps:** 1) Understand the business question and grain (what is one row?). 2) Inspect (shape, types, samples). 3) Profile (missing %, unique counts, ranges, patterns). 4) List issues and decide a rule for each (fix, flag, drop, ask). 5) Clean in code, in order, logging counts. 6) Validate (totals, constraints, spot checks). 7) Document (data dictionary + cleaning log) and save a new file; never overwrite raw.
**Issue types:** missing values, duplicates, inconsistent formatting/case/spelling, wrong data types, impossible values, outliers, mixed units/currencies, inconsistent categories, broken referential integrity, date format mix.
**Decisions need a rule and an owner:** e.g., quantity <= 0 -> flag and exclude from revenue; ask the source system owner whether they are returns.""",
 "Dirty data silently produces wrong numbers; a documented method is what makes your analysis trustworthy.", "A manager sends a CSV export and asks for revenue by region by Friday. Profiling first finds 55 duplicate lines that would overstate revenue by 3-4%.",
 "profile = dtype, % missing, n unique, min, max, top values\nclean_log = {rule: rows_affected}",
 [("m = pd.read_csv(D + 'messy_sales.csv')", "Load raw."), ("prof = pd.DataFrame({'dtype': m.dtypes.astype(str), 'missing': m.isna().sum(), 'unique': m.nunique()})", "Per-column profile."), ("print(prof)", "Show it."), ("print('duplicates:', m.duplicated().sum())", "Exact duplicate rows."), ("print(m.region.value_counts().head(8).to_dict())", "Spot inconsistent labels."), ("print(m.quantity.describe().round(1).to_dict())", "Ranges reveal impossible values (min < 0, max 250).")],
 "Profile messy_customers.csv: list at least 5 distinct issue types you can detect and the count of each (use pandas).", "m = pd.read_csv(D+'messy_customers.csv')\nprint('dup ids', m.customer_id.duplicated().sum())\nprint('missing email', m.email.isna().sum(), 'invalid', (~m.email.dropna().str.contains('@')).sum())\nprint('gender values', m.gender.unique())\nprint('missing birth', m.birth_date.isna().sum())\nprint('cities', m.city.nunique())", "See `answers/cleaning_log.json` for the full list.",
 ["Cleaning before understanding the question.", "Overwriting the raw file.", "Dropping rows without a rule.", "No before/after counts."], ["Keep raw read-only.", "Log every rule.", "Validate totals after cleaning."],
 [("What is the grain of a dataset?", "What one row represents.")], [("Why keep a cleaning log?", "So results are reproducible and auditable.")], [("Quantities are negative. What do you do?", "Investigate (returns?), flag, exclude from revenue with a documented rule, ask the data owner.")], [("How do you handle missing data?", "Understand why it is missing, then drop, impute (median/mode/model) or flag, depending on impact; document the choice.")], prereq="None."),

P(M7, "fixing-quality-issues", "Lesson 2: Fixing Missing Values, Duplicates, Outliers, Formats and Types",
 "The tactics for each issue type with pandas and SQL equivalents.",
 ["Treat missing values with the right strategy", "Remove duplicates safely", "Detect outliers (IQR, z-score) and decide", "Standardise text, categories, dates and numbers"],
 """
| Issue | Detect | Fix (pandas) | SQL |
|---|---|---|---|
| Missing | `df.isna().sum()` | `fillna`, `dropna`, flag column | `COALESCE`, `WHERE x IS NOT NULL` |
| Duplicates | `df.duplicated()` | `drop_duplicates(subset=..)` | `ROW_NUMBER() OVER (PARTITION BY key ORDER BY ..) = 1` |
| Text case/spaces | `value_counts()` | `.str.strip().str.title()` | `TRIM`, `INITCAP` |
| Category variants | `unique()` | `replace`/`map` dictionary | `CASE WHEN` / mapping table |
| Wrong type | `dtypes` | `to_numeric/to_datetime(errors='coerce')` | `::numeric`, `TO_DATE` |
| Impossible values | `describe()`, rules | set NaN or flag | `CASE WHEN` |
| Outliers | IQR fence, z-score | keep/flag/winsorise (`clip`) | `PERCENTILE_CONT` fences |
**Missing-value strategy:** missing completely at random -> median/mode fill is usually fine; if missingness is informative -> keep a flag; > 40% missing -> consider dropping the column; never fill with 0 unless 0 is true meaning.
**Never silently delete outliers**; explain the choice.""",
 "These tactics cover > 90% of cleaning work.", "Gender coded M/F/male/female/Not specified -> Male/Female/Unknown, counted before and after.",
 "df.drop_duplicates(subset=['order_id','product_name'])\ndf.col.fillna(df.col.median())\ndf.col.clip(lower, upper)",
 [("m = pd.read_csv(D + 'messy_hr.csv')", "Load messy HR data."), ("m['monthly_income'] = pd.to_numeric(m.monthly_income.astype(str).str.replace(r'[^0-9.]', '', regex=True))", "Strip 'INR ' and commas, convert."), ("m['overtime'] = m.overtime.astype(str).str.lower().map({'yes': 'Yes', 'y': 'Yes', 'true': 'Yes', 'no': 'No', 'n': 'No'})", "One coding for overtime."), ("m['age'] = m.age.where(m.age.between(18, 70))", "Impossible ages become NaN."), ("print(m.overtime.value_counts().to_dict(), m.age.isna().sum())", "Result of the rules."), ("print(round(m.monthly_income.mean()))", "Income is now numeric and averageable.")],
 "Clean messy_customers.csv: standardise names, gender, city, mark invalid emails, set impossible birth dates to NaT, remove duplicate customer_ids. Report row count and what each rule changed.", "import subprocess  # reference solution lives in 07-DATA-CLEANING-AND-EDA/solutions/cleaning_solutions.py\nm=pd.read_csv(D+'messy_customers.csv'); print(len(m), m.drop_duplicates('customer_id').shape[0])", "After de-duplication by customer_id you should have 900 rows.",
 ["Filling missing with zeros blindly.", "Deduplicating on all columns when near-duplicates differ only by case.", "Winsorising without telling anyone."], ["Standardise text first, then deduplicate.", "Create flag columns for imputed values."],
 [("How do you remove duplicates in pandas?", "drop_duplicates(subset=[...]).")], [("When use median instead of mean to impute?", "For skewed data or outliers.")], [("Near duplicates differ in case. How do you find them?", "Normalise (lower/strip) a key then duplicated().")], [("How do you detect outliers?", "IQR fences, z-scores, domain rules; then investigate.")]),

P(M7, "validation-and-transformation", "Lesson 3: Data Transformation and Validation",
 "After cleaning, reshape data for analysis and prove it is right.",
 ["Create derived columns, bins and flags", "Reshape with melt/pivot", "Validate with assertions and reconciliation", "Produce a clean output plus a data dictionary"],
 """
- **Derived columns:** revenue = qty x price x (1 - discount); date parts; `pd.cut` bins; customer-level aggregates.
- **Reshape:** `melt` (wide -> long) like Unpivot; `pivot_table` (long -> wide).
- **Validation:** `assert df.order_id.is_unique`, no nulls in key columns, values within allowed sets, totals reconcile with source (`abs(clean.revenue.sum() - expected) < 0.01`), row counts explained by the log, spot-check 5 random rows by hand.
- **Deliverables:** cleaned file, cleaning log (rule -> rows affected), data dictionary, and a note of assumptions.""",
 "A pipeline without validation is a guess.", "Reconciling cleaned revenue to the finance system total before building the dashboard.",
 "assert df.key.is_unique\nassert df.qty.between(1, 50).all()",
 [("c = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Clean source data."), ("assert c.order_date.notna().all()", "No missing dates."), ("assert (c.quantity > 0).all()", "Quantities positive."), ("calc = (c.quantity * c.unit_price * (1 - c.discount_pct / 100)).round(2)", "Recompute revenue."), ("print('max difference vs revenue column:', round((calc - c.revenue).abs().max(), 4))", "Reconciliation check."), ("wide = c.pivot_table(index='category', columns=c.order_date.dt.year, values='revenue', aggfunc='sum').round(0)", "Wide table."), ("print(wide.melt(ignore_index=False).head(3))", "melt turns it long again.")],
 "Write 5 validation assertions for sales_flat (keys, ranges, allowed status values, revenue formula, date range) and run them.", "c=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])\nassert c.status.isin(['Delivered','Shipped','Returned']).all()\nassert c.discount_pct.between(0,20).all()\nassert c.order_date.between('2023-01-01','2025-12-31').all()\nassert ((c.quantity*c.unit_price*(1-c.discount_pct/100)).round(2)-c.revenue).abs().max()<0.01\nassert c.revenue.gt(0).all()\nprint('all validations passed')", "Assertions fail loudly if the data breaks the rules.",
 ["Validating only the row count.", "Trusting totals without comparing to a source.", "No documentation."], ["Automate checks.", "Fail fast."],
 [("What does assert do?", "Raises an error if a condition is false.")], [("What is reconciliation?", "Comparing your totals with an independent source.")], [("What would you put in a data dictionary?", "Column, type, meaning, allowed values, source, cleaning rules applied.")], [("How do you ensure data quality?", "Profile, rule-based cleaning, validation checks, reconciliation, documentation.")]),

P(M7, "exploratory-data-analysis", "Lesson 4: Exploratory Data Analysis - Trends, Patterns, Correlations and Insights",
 "EDA is structured curiosity: look at distributions, segments, time and relationships, then write down what matters.",
 ["Run univariate, bivariate and time-series EDA", "Find trends and seasonality", "Run correlation analysis", "Turn findings into insight statements"],
 """
**EDA ladder:** 1) one variable (histogram, value_counts) 2) two variables (groupby, scatter, crosstab) 3) time (monthly line, YoY, seasonality) 4) segments (region, category, customer type) 5) correlations (`df.corr`) 6) anomalies. After each step write one sentence in the form **what - how big - so what**.
**Correlation caution:** association only. Check segments for Simpson's paradox (a trend reversing inside subgroups).
**Insight template:** "Month-to-month customers churn at 48% versus 4-14% for annual plans (n = 5,000), so shifting 10% of them to annual contracts could cut churn by about X points."
**Stop when** you can answer the business question with evidence and caveats.""",
 "Interviews and projects are judged on the quality of insights, not the number of charts.", "Seasonality: Oct-Dec revenue is 30% above average; plan stock and promos accordingly.",
 "df.groupby(seg).metric.agg([...])\ndf.corr(numeric_only=True)\ndf.resample('MS').sum()",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load."), ("m = s.groupby(s.order_date.dt.month).revenue.sum()", "Revenue by calendar month (all years)."), ("print((m / m.mean()).round(2).to_dict())", "Seasonality index: >1 means above-average month."), ("print(s[['quantity', 'unit_price', 'discount_pct', 'revenue', 'profit']].corr().round(2).loc['profit'].to_dict())", "What relates to profit?"), ("print(s.groupby('discount_pct').apply(lambda d: d.profit.sum() / d.revenue.sum()).round(3).to_dict())", "Margin falls as discount rises.")],
 "Find three insights about profit using sales_flat (each with a number and a recommended action).", "s=pd.read_csv(D+'sales_flat.csv')\nprint((s.groupby('category').profit.sum()/s.groupby('category').revenue.sum()).round(3).sort_values().to_dict())\nprint(s.groupby('channel').profit.sum().round(0).to_dict())", "Example: Electronics margin is lowest (~15-18%) yet drives most revenue -> cap electronics discounts.",
 ["Making dozens of charts without a question.", "Reporting correlation as cause.", "Ignoring segments."], ["Write the insight sentence immediately.", "Quantify everything."],
 [("What is EDA?", "Exploring data to find structure, quality issues and patterns.")], [("What is seasonality?", "A repeating pattern tied to the calendar.")], [("What is Simpson's paradox?", "A trend present in aggregated data reverses within subgroups.")], [("How do you present an insight?", "What happened, how big, why it matters, what to do.")]),

P(M7, "communicating-results", "Lesson 5: Communicating Results to Stakeholders",
 "Analysis only matters if people understand and act. Learn the one-page structure for analytical findings.",
 ["Structure a findings summary (BLUF)", "Choose supporting visuals", "Explain methods and caveats simply", "Tailor to technical vs non-technical audiences"],
 """
**BLUF (bottom line up front):** Headline -> 3 supporting findings with numbers -> recommendation and expected impact -> caveats/assumptions -> next steps.
**Audience rules:** executives want decisions and impact in 1 page; managers want segments and actions; analysts want method and data notes (put in an appendix).
**Visuals:** one chart per message; title = the takeaway; highlight the key bar/line.
**Caveats:** data period, exclusions (cancelled orders), definitions (what is 'revenue'), sample size and uncertainty.
**Email format:** Subject = the answer. First line = the answer. Then bullets. Attach the file/dashboard link.""",
 "Interview question: 'How do you communicate insights to non-technical stakeholders?'", "Instead of 'The p-value is 0.001', say 'Month-to-month customers are far more likely to leave; this is very unlikely to be chance.'",
 "Headline | 3 findings (with numbers) | Recommendation | Caveats | Next steps",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load."), ("y = s.groupby(s.order_date.dt.year).revenue.sum()", "Revenue by year."), ("growth = (y[2025] / y[2024] - 1) * 100", "Growth in 2025."), ("top = s[s.order_date.dt.year == 2025].groupby('category').revenue.sum().nlargest(1)", "Top category in 2025."), ("print(f'HEADLINE: Revenue grew {growth:.1f}% in 2025 to Rs. {y[2025]/1e6:.1f}M.')", "Headline with a number."), ("print(f'FINDING: {top.index[0]} contributed Rs. {top.iloc[0]/1e6:.1f}M ({top.iloc[0]/y[2025]*100:.0f}% of revenue).')", "Supporting finding."), ("print('RECOMMENDATION: protect margin on this category; cap discounts at 10% and track weekly.')", "Action.")],
 "Write a 5-line summary (headline, 2 findings, recommendation, caveat) of the churn dataset for the CEO.", "c=pd.read_csv(D+'churn.csv'); r=(c.churned=='Yes').mean(); m=(c[c.contract=='Month-to-month'].churned=='Yes').mean()\nprint(f'HEADLINE: {r:.0%} of customers have churned.')\nprint(f'FINDING: month-to-month customers churn at {m:.0%} vs {(c[c.contract!=\"Month-to-month\"].churned==\"Yes\").mean():.0%} for annual or longer contracts.')\nprint('RECOMMENDATION: offer an annual-plan incentive to month-to-month customers.')\nprint('CAVEAT: associations from one snapshot; test the offer with an A/B experiment.')", "Numbers first, action second, caveat last.",
 ["Burying the answer.", "Jargon.", "Too many charts.", "No recommendation."], ["Pyramid principle.", "One idea per slide.", "Rehearse the 60-second version."],
 [("What is BLUF?", "Bottom line up front: give the answer first.")], [("How do you adapt for executives?", "One page, decisions, impact, minimal method.")], [("How do you explain uncertainty simply?", "Use ranges and plain words: 'likely between 29% and 32%'.")], [("How do you communicate insights to non-technical stakeholders?", "Lead with the answer and impact, use simple visuals and plain language, give a clear recommendation and caveats.")]),
]

L8 = [
P(M8, "kpis-and-requirements", "Lesson 1: KPI Identification, Requirements Gathering and Stakeholder Communication",
 "Before building a report, agree what to measure and for whom.",
 ["Select KPIs that map to goals", "Write a KPI definition card", "Run a requirements interview", "Document dashboard requirements"],
 """
**KPI selection:** start from the goal (grow revenue profitably), choose 1 leading + 1 lagging metric, define formula, owner, source, refresh frequency, target and threshold colours. Avoid vanity metrics (page views without conversion).
**KPI card template:** Name | Definition | Formula | Numerator/Denominator | Filters (e.g., exclude cancelled) | Grain | Source table | Owner | Target | Refresh.
**Requirements interview questions:** What decision will this support? Who uses it and how often? Which 5 numbers matter most? Compared to what (target, last year)? What cuts (region, product)? What action follows a red KPI? What data exists? Deadline?
**Stakeholder communication:** confirm in writing, show wireframes early, agree on definitions, set refresh and ownership, manage scope (change log).
**Dashboard requirements doc:** purpose, audience, KPIs, filters, pages/wireframe, data sources, refresh, security (RLS), success criteria.""",
 "Most dashboard rework comes from unclear requirements, not technical errors.", "Sales head wants 'a dashboard': interview reveals the decision is weekly stock allocation, so the key views are sell-through by region and days of cover.",
 "KPI = definition + formula + owner + target + source",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Source data."), ("v = s[s.status != 'Returned']", "KPI filter: returns excluded (written in the KPI card)."), ("kpi = {'Net revenue': v.revenue.sum(), 'Orders': v.order_id.nunique(), 'AOV': v.revenue.sum()/v.order_id.nunique(), 'Gross margin %': 100*v.profit.sum()/v.revenue.sum()}", "Four KPIs computed exactly as defined."), ("print({k: round(x, 1) for k, x in kpi.items()})", "Report them.")],
 "Write KPI cards for: Revenue, AOV, Repeat purchase rate, Return rate. Include definition, formula, filters and owner.", "Template answer (see lesson text). Example: Repeat purchase rate = customers with >=2 non-cancelled orders in the period / customers with >=1 order; owner: CRM head.", "A good card is unambiguous: two people calculating from it get the same number.",
 ["Vague KPI definitions.", "Too many KPIs.", "No owner or target.", "Building before requirements are agreed."], ["Sign-off on definitions.", "Wireframe first.", "Version the KPI dictionary."],
 [("What is a KPI?", "A measurable value linked to a business goal.")], [("What goes in a KPI card?", "Definition, formula, filters, source, owner, target, refresh.")], [("Stakeholders disagree on a definition. What do you do?", "Show both numbers and the effect, facilitate a decision, record the agreed definition.")], [("How do you gather requirements?", "Interview on decisions, audience, metrics, cuts, comparisons and actions; confirm in writing with a wireframe.")]),

P(M8, "business-performance-analysis", "Lesson 2: Revenue, Profit, Customer Segmentation and Sales Analysis",
 "Core analyses behind commercial dashboards.",
 ["Decompose revenue and profit", "Do price-volume-mix thinking", "Segment customers and products (ABC/Pareto)", "Analyse sales by region/channel/product"],
 """
- **Revenue decomposition:** Revenue = Orders x AOV; AOV = Items per order x price per item. **Profit** = Revenue - COGS - discounts - operating costs; **margin %** = profit / revenue.
- **Price/volume/mix:** change in revenue = volume effect + price effect + mix effect (shift toward higher/lower priced items).
- **Segmentation:** by value (RFM tiers, ABC), by behaviour (new vs repeat), by demographics (region, age).
- **Pareto / ABC:** A = items making the first 80% of revenue, B = next 15%, C = last 5%.
- **Sales analysis cuts:** time (trend, seasonality), place (region/channel), product (category/brand), people (rep).
- Always compare to a benchmark: last period, last year, target.""",
 "These are the first analyses requested in nearly every retail/e-commerce analyst job.", "ABC analysis tells ops which products deserve strict stock control.",
 "Revenue = Orders x AOV\nMargin % = Profit / Revenue\nContribution = segment change / total change",
 [("s = pd.read_csv(D + 'sales_flat.csv')", "Load."), ("p = s.groupby('product_name').revenue.sum().sort_values(ascending=False)", "Revenue per product."), ("cum = p.cumsum() / p.sum()", "Cumulative share."), ("abc = pd.cut(cum, [0, .8, .95, 1.0001], labels=['A', 'B', 'C'])", "ABC classes."), ("print(abc.value_counts().to_dict())", "Number of products in each class."), ("print(round(p[abc == 'A'].sum() / p.sum(), 3))", "A products' share of revenue (~80%).")],
 "Segment customers into High/Medium/Low value using revenue terciles and report the share of revenue each tier contributes.", "s=pd.read_csv(D+'sales_flat.csv'); r=s.groupby('customer_id').revenue.sum(); t=pd.qcut(r,3,labels=['Low','Medium','High']); print((r.groupby(t,observed=True).sum()/r.sum()).round(3).to_dict())", "Top tercile typically contributes more than 60% of revenue.",
 ["Averaging margins instead of ratio of totals.", "Ignoring returns.", "Comparing unlike periods."], ["Use consistent definitions.", "Show contribution, not only totals."],
 [("What is AOV?", "Average order value = revenue / orders.")], [("What is ABC analysis?", "Classifying items by cumulative contribution (A top 80%).")], [("Revenue up 10%, profit flat. Why?", "Lower margin mix or higher discounts/costs; check price, volume, mix and costs.")], [("How would you segment customers?", "By value (RFM), behaviour (frequency/recency) and attributes; then tailor actions.")]),

P(M8, "retention-churn-marketing-ops-analytics", "Lesson 3: Retention, Churn, Marketing, Funnel and Operational Analytics",
 "The analytics families used by growth, marketing and operations teams.",
 ["Compute retention and churn", "Compute marketing metrics (CTR, CVR, CAC, ROAS, ROI)", "Analyse a funnel", "Define operational KPIs"],
 """
- **Retention** = customers active in period t+1 who were active in t / customers active in t. **Churn** = 1 - retention (needs a definition of 'active').
- **Marketing:** CTR = clicks/impressions; CVR = conversions/clicks; CPC = spend/clicks; **CAC** = spend / new customers; **ROAS** = revenue / spend; **ROI** = (revenue - spend) / spend; CLV ~ margin x expected lifetime.
- **Funnel:** sessions -> product view -> cart -> checkout -> purchase; step conversion and overall conversion; find the largest drop.
- **Operational:** fulfilment time (order -> ship), on-time %, stock-out rate, days of cover, return rate, cancellation rate, support tickets per 100 orders.""",
 "Different teams use different metrics; analysts translate each into formulas.", "Marketing: shift budget from low-ROAS to high-ROAS channels after checking saturation.",
 "CAC = spend / new customers\nROAS = revenue / spend\nStep conversion = users at step n / users at step n-1",
 [("e = pd.read_csv(D + 'ecommerce_sessions.csv')", "Web sessions."), ("steps = ['viewed_product', 'added_to_cart', 'started_checkout', 'purchased']", "Funnel steps."), ("n = [len(e)] + [int(e[x].sum()) for x in steps]", "Counts at each step."), ("print(n)", "Sessions -> view -> cart -> checkout -> purchase."), ("print([round(b / a, 3) for a, b in zip(n[:-1], n[1:])])", "Step conversion rates: the biggest leak is view -> cart."), ("m = pd.read_csv(D + 'marketing_campaigns.csv').groupby('channel')[['spend', 'revenue']].sum()", "Marketing by channel."), ("print((m.revenue / m.spend).round(2).sort_values(ascending=False).to_dict())", "ROAS by channel.")],
 "Compute conversion rate by device and by channel; name the weakest combination.", "e=pd.read_csv(D+'ecommerce_sessions.csv'); g=e.groupby(['device','channel']).purchased.agg(['mean','size']).round(4); print(g.sort_values('mean').head(3))", "Tablet or Social Media rows likely lowest; check sample size too.",
 ["Averaging campaign ratios.", "Attribution confusion.", "Ignoring cohort size."], ["Define 'active' clearly.", "Report numerator/denominator."],
 [("What is ROAS?", "Revenue divided by ad spend.")], [("CAC formula?", "Total acquisition spend / new customers acquired.")], [("Conversion fell but traffic rose. Why?", "Lower-quality traffic, site/app issue, mix shift to lower-converting channels/devices.")], [("How do you analyse a funnel?", "Count users per step, compute step and overall conversion, segment to find where and for whom drop-offs occur.")]),

P(M8, "data-storytelling-and-recommendations", "Lesson 4: Data Storytelling, Insight Generation and Actionable Recommendations",
 "Turn numbers into a narrative that triggers action.",
 ["Structure a data story (context, conflict, resolution)", "Generate insights that are specific and actionable", "Quantify the impact of a recommendation", "Present to stakeholders"],
 """
**Story structure:** Context (goal, baseline) -> Tension (what is wrong or surprising, with numbers) -> Evidence (2-3 charts) -> Resolution (recommended action) -> Impact (rupees/percent) -> Risks and next steps.
**Insight test (SMART-ish):** Is it *specific* (numbers), *new* (not obvious), *relevant* (ties to a goal), *actionable* (someone can act)?
**From insight to recommendation:** Insight: 'Month-to-month churn is 48%'. Recommendation: 'Offer a 10% discount for annual plans to month-to-month customers with 3+ tickets'. Impact: 'If 20% accept and churn falls to the annual level, we save ~X customers worth Rs. Y/month'. Metric to monitor: churn % of the targeted group vs a control group.
**Presenting:** 1 message per slide, headline titles, rehearse, expect 'so what?', and prepare the appendix.""",
 "Hiring managers assess storytelling through case-study questions and project walkthroughs.", "From 'Electronics margin is 17%' to 'cap electronics discounts at 10%: +Rs. 0.8M profit per year'.",
 "Impact = affected customers x expected change x value per customer",
 [("c = pd.read_csv(D + 'churn.csv')", "Churn data."), ("risk = c[(c.churned == 'No') & (c.contract == 'Month-to-month') & (c.support_tickets_6m >= 3)]", "At-risk active customers."), ("rev_at_risk = risk.monthly_charges.sum()", "Monthly revenue of that group."), ("save_rate = 0.20", "Assumption: 20% can be saved."), ("print(len(risk), round(rev_at_risk), round(rev_at_risk * save_rate))", "Customers, revenue at risk, revenue saved per month if the assumption holds.")],
 "Write a recommendation (insight, action, expected impact, how to measure, risk) for reducing returns using sales_flat.", "s=pd.read_csv(D+'sales_flat.csv'); r=s[s.status=='Returned'].groupby('category').revenue.sum()/s.groupby('category').revenue.sum(); print(r.round(3).sort_values(ascending=False).to_dict())", "Pick the category with the highest return share, propose a fix (better size guides/QA), estimate impact = returned revenue x reduction %.",
 ["Presenting charts without a recommendation.", "Recommendations with no impact estimate.", "Overclaiming certainty."], ["State assumptions.", "Define success metric and test design."],
 [("What is a data story?", "A narrative built on evidence that leads to a decision.")], [("What makes an insight actionable?", "Someone can take a specific action based on it.")], [("How do you quantify impact?", "Affected population x expected change x value, with stated assumptions and a range.")], [("Explain a project insight and recommendation.", "State finding with numbers, why it matters, action, expected impact and how you'd measure it.")]),
]

L9 = [
P(M9, "cohort-and-retention-analysis", "Lesson 1: Cohort and Retention Analysis",
 "Cohorts group customers by when they started so you can compare retention fairly.",
 ["Define cohorts and activity periods", "Build a retention matrix in pandas", "Read a retention heatmap", "Spot improving or worsening cohorts"],
 """
**Cohort** = customers who first purchased in the same month. **Offset** = months since the cohort month. **Retention(offset k)** = customers from the cohort active in month k / cohort size.
Steps: (1) first-order month per customer, (2) activity table of customer-month, (3) join, compute offset, (4) pivot cohort x offset, (5) divide by cohort size, (6) heatmap.
Interpretation: month-0 is 100%; a steep drop at month 1 means weak onboarding; flat tails show a loyal core; later cohorts with higher retention show improvement.""",
 "Aggregate retention hides whether newer customers behave better or worse than older ones.", "Cohort retention shows the Jan-2024 cohort retains 6% in month 3.",
 "offset = (activity_month - cohort_month) in months\nretention = active_in_offset / cohort_size",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load."), ("s['m'] = s.order_date.dt.to_period('M')", "Month period."), ("first = s.groupby('customer_id').m.min().rename('cohort')", "Cohort month per customer."), ("a = s[['customer_id', 'm']].drop_duplicates().join(first, on='customer_id')", "Activity table with cohort."), ("a['offset'] = (a.m - a.cohort).apply(lambda x: x.n)", "Months since first purchase."), ("mat = a.pivot_table(index='cohort', columns='offset', values='customer_id', aggfunc='nunique')", "Active customers per cohort and offset."), ("ret = mat.div(mat[0], axis=0).round(3)", "Retention matrix."), ("print(ret.loc['2024-01':'2024-03', [0, 1, 2, 3]])", "Three cohorts, first four months.")],
 "Compute the average month-1 retention across cohorts of 2024 and plot nothing - just report the number.", S + "s['m']=s.order_date.dt.to_period('M'); f=s.groupby('customer_id').m.min().rename('c'); a=s[['customer_id','m']].drop_duplicates().join(f,on='customer_id'); a['o']=(a.m-a.c).apply(lambda x:x.n); mt=a.pivot_table(index='c',columns='o',values='customer_id',aggfunc='nunique'); r=mt.div(mt[0],axis=0); print(round(r.loc['2024-01':'2024-12',1].mean(),4))", "Average of the month-1 column for 2024 cohorts.",
 ["Using calendar months instead of offsets.", "Immature cohorts (recent) included in averages.", "Counting orders instead of distinct customers."], ["Exclude incomplete periods.", "Use a heatmap."],
 [("What is a cohort?", "Customers grouped by start period.")], [("How is retention computed?", "Active in offset / cohort size.")], [("Why are recent cohorts tricky?", "They have not had time to reach later offsets.")], [("Explain cohort analysis to a manager.", "We track groups of customers who joined together to see how many keep buying over time.")]),

P(M9, "rfm-and-segmentation", "Lesson 2: Customer Segmentation and RFM Analysis",
 "RFM turns purchase history into actionable segments using Recency, Frequency and Monetary value.",
 ["Compute R, F and M per customer", "Score with quintiles", "Create named segments", "Recommend actions per segment"],
 """
**R** days since last order (lower is better), **F** number of orders, **M** total spend. Score each 1-5 with quantiles (`pd.qcut`; rank first for ties). Combine into segments: Champions (R5 F5), Loyal, Potential loyalists, New, At risk, Cannot lose, Hibernating.
Actions: Champions -> early access/referrals; At risk -> win-back offers; New -> onboarding; Hibernating -> low-cost reactivation or stop spend.
Also: k-means clustering on standardised features is an optional, more advanced alternative.""",
 "RFM is the standard first segmentation for CRM and marketing teams.", "Targeting a win-back campaign at 'At risk' customers instead of everyone saves budget.",
 "score = pd.qcut(metric.rank(method='first'), 5, labels=[1..5])",
 [("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Load."), ("g = s.groupby('customer_id').agg(last=('order_date', 'max'), F=('order_id', 'nunique'), M=('revenue', 'sum'))", "Per-customer base."), ("g['R'] = (pd.Timestamp('2025-12-31') - g['last']).dt.days", "Recency in days."), ("g['r'] = pd.qcut(g.R.rank(method='first', ascending=False), 5, labels=[1, 2, 3, 4, 5]).astype(int)", "Recent = high score."), ("g['f'] = pd.qcut(g.F.rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)", "Frequency score."), ("g['m'] = pd.qcut(g.M.rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)", "Monetary score."), ("g['seg'] = np.select([(g.r >= 4) & (g.f >= 4), g.f >= 4, (g.r <= 2) & (g.f >= 3)], ['Champions', 'Loyal', 'At risk'], 'Others')", "Named segments."), ("print(g.groupby('seg').agg(customers=('M', 'size'), revenue=('M', 'sum')).round(0).sort_values('revenue', ascending=False))", "Size and revenue per segment.")],
 "Add the share of total revenue per segment and recommend one action per segment.", S + "g=s.groupby('customer_id').agg(last=('order_date','max'),F=('order_id','nunique'),M=('revenue','sum')); g['R']=(pd.Timestamp('2025-12-31')-g['last']).dt.days; g['r']=pd.qcut(g.R.rank(method='first',ascending=False),5,labels=False)+1; g['f']=pd.qcut(g.F.rank(method='first'),5,labels=False)+1; g['seg']=np.select([(g.r>=4)&(g.f>=4),g.f>=4,(g.r<=2)&(g.f>=3)],['Champions','Loyal','At risk'],'Others'); print((g.groupby('seg').M.sum()/g.M.sum()).round(3).to_dict())", "Champions/Loyal typically hold a large share of revenue.",
 ["Scoring with ties failing in qcut (use rank).", "Reversing recency direction.", "Not acting on segments."], ["Fix the as-of date.", "Review segment sizes."],
 [("What does RFM stand for?", "Recency, Frequency, Monetary.")], [("How do you handle ties in qcut?", "Rank the metric with method='first' before qcut.")], [("Which segment is the win-back target?", "Customers who bought frequently but not recently (At risk).")], [("Alternatives to RFM?", "Clustering (k-means), value-tier, behavioural segments, predictive CLV.")]),

P(M9, "churn-and-logistic-regression", "Lesson 3: Churn Analysis and Logistic Regression Fundamentals",
 "Analyse who churns, then fit a simple logistic regression to score risk.",
 ["Define churn and compute churn by segment", "Explain logistic regression and odds ratios", "Fit and evaluate a simple model (accuracy, AUC)", "Use model scores to prioritise actions"],
 """
**Logistic regression** models the probability of a yes/no outcome: `P(churn) = 1 / (1 + e^-(b0 + b1 x1 + ...))`. Coefficients are log-odds; `exp(coef)` = **odds ratio** (>1 raises risk).
**Workflow:** define target -> train/test split (hold out 25%) -> fit -> evaluate on test (accuracy, precision/recall, ROC-AUC) -> interpret coefficients -> score customers -> decide a threshold using the business cost of a missed churner vs a wasted offer.
**Analyst vs data scientist:** analysts use simple, explainable models to support decisions; deep tuning, feature stores and deployment are data science/ML engineering and are optional for entry-level roles.
**Pitfalls:** leakage (using churn_reason to predict churn), imbalance, overfitting, correlation vs causation.""",
 "A churn score lets retention teams contact the right 10% instead of everyone.", "Top-decile risk customers have 3x the average churn rate.",
 "odds = p/(1-p); odds ratio = exp(coef)\nfrom sklearn.linear_model import LogisticRegression",
 [("from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split; from sklearn.metrics import roc_auc_score, accuracy_score", "Import tools."), ("c = pd.read_csv(D + 'churn.csv')", "Data."), ("X = pd.get_dummies(c[['tenure_months', 'monthly_charges', 'support_tickets_6m', 'days_since_last_login', 'contract', 'payment_method']], drop_first=True).astype(float)", "Numeric features and one-hot categories (churn_reason is excluded: leakage)."), ("y = (c.churned == 'Yes').astype(int)", "Target."), ("Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)", "Hold-out test set."), ("m = LogisticRegression(max_iter=2000).fit((Xtr - Xtr.mean()) / Xtr.std(), ytr)", "Fit on standardised features."), ("p = m.predict_proba((Xte - Xtr.mean()) / Xtr.std())[:, 1]", "Churn probabilities on the test set."), ("print('AUC', round(roc_auc_score(yte, p), 3), 'accuracy', round(accuracy_score(yte, p > 0.5), 3))", "Performance."), ("print(pd.Series(np.exp(m.coef_[0]), X.columns).round(2).sort_values(ascending=False).head(4).to_dict())", "Largest odds ratios per 1 SD increase.")],
 "Compute the churn rate in the top 10% highest-risk test customers versus overall (lift).", "from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split\nc=pd.read_csv(D+'churn.csv'); X=pd.get_dummies(c[['tenure_months','monthly_charges','support_tickets_6m','days_since_last_login','contract']],drop_first=True).astype(float); y=(c.churned=='Yes').astype(int)\nXtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y); mu,sd=Xtr.mean(),Xtr.std(); m=LogisticRegression(max_iter=2000).fit((Xtr-mu)/sd,ytr); p=m.predict_proba((Xte-mu)/sd)[:,1]\nyv=yte.values; top=yv[np.argsort(-p)[:len(p)//10]]; print(round(top.mean(),3), round(yv.mean(),3), round(top.mean()/yv.mean(),2))", "Lift = top-decile churn / overall churn.",
 ["Leakage.", "Evaluating on training data.", "Reporting accuracy only on imbalanced data.", "Treating coefficients as causal."], ["Hold-out test.", "Explain results in plain language.", "Start with a baseline."],
 [("What does logistic regression predict?", "The probability of a binary outcome.")], [("What is an odds ratio?", "exp(coefficient): multiplicative change in odds per unit change in the feature.")], [("Why is accuracy misleading for churn?", "If only 30% churn, always predicting 'no churn' gets 70% accuracy; use AUC, precision/recall, lift.")], [("Do analysts need machine learning?", "Not for entry-level; understanding simple models and when to use them is a bonus.")]),

P(M9, "forecasting-and-time-series", "Lesson 4: Forecasting and Time-Series Fundamentals",
 "Estimate future values from history with simple, explainable methods.",
 ["Identify trend, seasonality and noise", "Build naive, seasonal naive, moving-average and trend forecasts", "Measure error with MAE/MAPE", "Use Holt-Winters as a next step"],
 """
**Components:** trend, seasonality (repeating), noise. **Baselines first:** naive (last value), seasonal naive (same month last year), moving average, linear trend. **Backtest:** hold out the last 6-12 periods, forecast them, compare errors: MAE = mean |actual - forecast|; MAPE = mean |error|/actual.
**Holt-Winters (exponential smoothing)** captures trend + seasonality: `ExponentialSmoothing(y, trend='add', seasonal='mul', seasonal_periods=12)`.
**Rules:** beat the baseline or do not use the fancier model; show prediction ranges; revisit regularly; explain assumptions (no price change, no new competitor).""",
 "Planning, inventory and budgeting need forecasts; baseline thinking prevents overfitting.", "Forecast Q1 2026 revenue to set stock levels.",
 "MAPE = mean(|actual - forecast| / actual)",
 [("from statsmodels.tsa.holtwinters import ExponentialSmoothing", "Import."), ("s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])", "Data."), ("y = s.resample('MS', on='order_date').revenue.sum()", "Monthly revenue (36 points)."), ("train, test = y[:-6], y[-6:]", "Hold out the last 6 months."), ("naive = pd.Series(train.iloc[-1], index=test.index)", "Naive baseline."), ("snaive = pd.Series(train.iloc[-12:-6].values, index=test.index) * (train.iloc[-6:].sum() / train.iloc[-18:-12].sum())", "Seasonal naive scaled by growth."), ("hw = ExponentialSmoothing(train, trend='add', seasonal='mul', seasonal_periods=12).fit().forecast(6)", "Holt-Winters."), ("mape = lambda f: round((abs(test - f) / test).mean() * 100, 1)", "MAPE function."), ("print({'naive': mape(naive), 'seasonal naive': mape(snaive), 'holt-winters': mape(hw)})", "Compare methods (% error).")],
 "Forecast the next 3 months (2026-01 to 2026-03) with Holt-Winters trained on all 36 months and print them (Rs. million).", "from statsmodels.tsa.holtwinters import ExponentialSmoothing\ns=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date']); y=s.resample('MS',on='order_date').revenue.sum()\nf=ExponentialSmoothing(y,trend='add',seasonal='mul',seasonal_periods=12).fit().forecast(3); print((f/1e6).round(2).to_dict())", "State the assumption that growth and seasonality continue.",
 ["Forecasting without a baseline.", "No holdout test.", "Ignoring special events."], ["Report ranges.", "Re-forecast monthly."],
 [("What is seasonality?", "Repeating calendar-linked pattern.")], [("What is MAPE?", "Mean absolute percentage error.")], [("When is a simple forecast better than a complex one?", "When data is short/noisy; complex models may overfit and are harder to explain.")], [("How do you evaluate a forecast?", "Backtest on a holdout and compare MAE/MAPE to a naive baseline.")]),

P(M9, "regression-experimentation-analyst-vs-scientist", "Lesson 5: Linear Regression for Business, Business Experimentation and Analyst vs Data Scientist",
 "Use regression to quantify drivers, experiments to prove causes, and know where analyst work ends and data science begins.",
 ["Fit a multiple linear regression and interpret coefficients", "Design a business experiment", "Distinguish analyst and data scientist deliverables", "Decide when to escalate to data science"],
 """
**Multiple regression:** `income = a + b1*tenure + b2*overtime + ...`; each coefficient = change in y per unit of that x holding the others constant. Check R², p-values, residual plots, multicollinearity.
**Experimentation:** randomise; one change at a time; pre-define metric, sample size and duration; analyse once; consider guardrail metrics and practical significance. When you cannot randomise: before/after with a control group (difference-in-differences) and a caveat about confounders.
**Analyst vs data scientist:** Analysts: descriptive/diagnostic, dashboards, SQL, A/B analysis, simple regressions, communication. Data scientists: predictive/ML models, feature engineering at scale, model deployment/monitoring, deeper statistics. **Entry analyst roles do not require ML**; a strong SQL/BI/statistics/communication base is the priority.""",
 "Interviewers check that you know the boundaries and can still use regression/experiments sensibly.", "Estimate how much each year of tenure adds to salary after controlling for department.",
 "import statsmodels.formula.api as smf\nsmf.ols('income ~ tenure + C(overtime)', data=df).fit().summary()",
 [("import statsmodels.formula.api as smf", "Formula interface."), ("h = pd.read_csv(D + 'hr_attrition.csv')", "Data."), ("m = smf.ols('monthly_income ~ years_at_company + age + C(overtime) + C(department)', data=h).fit()", "Multiple regression with categorical variables."), ("print(m.params.round(0).head(4).to_dict())", "Coefficients: rupees per unit change."), ("print('R2', round(m.rsquared, 3), 'p(tenure)', round(m.pvalues['years_at_company'], 5))", "Fit and significance.")],
 "Fit sales profit ~ discount_pct + quantity + C(category) on sales_flat and interpret the discount coefficient in one sentence.", "import statsmodels.formula.api as smf\ns=pd.read_csv(D+'sales_flat.csv'); m=smf.ols('profit ~ discount_pct + quantity + C(category)',data=s).fit(); print(round(m.params['discount_pct'],1), round(m.rsquared,3))", "Coefficient = change in profit per extra discount point holding quantity and category constant; likely negative.",
 ["Interpreting coefficients causally.", "Ignoring multicollinearity.", "Overfitting with too many variables."], ["Start simple.", "Report limits."],
 [("What does a regression coefficient mean?", "Expected change in y for a one-unit increase in x, holding others constant.")], [("What is R-squared?", "Share of variance explained.")], [("When do you hand a problem to data science?", "When it needs production ML, large-scale feature engineering, or complex modelling beyond explainable methods.")], [("Is ML required to be a data analyst?", "No; it is optional growth, not an entry requirement.")]),
]

L10 = [
P(M10, "tools-overview-essential-vs-optional", "Lesson 1: The Analyst Toolkit - Essential vs Optional Tools",
 "A map of every tool in the roadmap and what level of skill employers expect from freshers.",
 ["List the essential tools for fresher roles", "Identify optional/bonus tools", "Plan how to demonstrate each tool with a project"],
 """
| Tool | Priority for freshers | What to be able to do |
|---|---|---|
| **Excel** (+ Power Query) | ESSENTIAL | formulas, lookups, pivots, charts, dashboard, cleaning |
| **SQL (PostgreSQL / any)** | ESSENTIAL | joins, aggregation, CTE, window functions |
| **Power BI** (or Tableau) | ESSENTIAL (one of them) | model, DAX basics, 1-2 dashboards |
| **Python (pandas)** | Strongly recommended | clean, analyse, chart; notebooks |
| **Git / GitHub** | Strongly recommended | commit, push, README, portfolio |
| **Jupyter / Colab** | Recommended | run analysis notebooks |
| **Google Sheets** | Recommended | many startups use it; formulas are similar (QUERY, ARRAYFORMULA, IMPORTRANGE) |
| **Tableau** | Optional (know the basics) | connect, build 3 charts, a dashboard |
| **VS Code** | Optional | editing Python/SQL, Git integration |
| **DBeaver** | Optional | GUI client for databases (PostgreSQL, MySQL) |
| **Kaggle** | Optional | datasets and practice notebooks |
| **Google Colab** | Optional | free hosted notebooks, no install |
Priority order for a first job: Excel -> SQL -> Power BI -> Python -> Git/GitHub -> everything else. Depth in four tools beats shallow knowledge of twelve.""",
 "It stops tool-chasing and focuses effort on what gets interviews.", "A fresher with 1 Excel dashboard, 1 SQL project, 1 Power BI dashboard and 1 Python notebook on GitHub covers most MIS/Reporting/Junior roles.",
 "Evidence of skill = project + README + screenshot",
 [("print('Excel -> SQL -> Power BI -> Python -> Git')", "The priority order.")],
 "List the 4 essential tools and one portfolio artifact that proves each.", "Excel: dashboard workbook; SQL: queries + case study; Power BI: dashboard screenshots + pbix; Python: notebook on GitHub.", "Evidence must be viewable by a recruiter in 2 minutes.",
 ["Collecting certificates instead of projects.", "Learning five BI tools at once."], ["One tool at a time, one project each."],
 [("Which tools are essential for a fresher analyst?", "Excel, SQL, a BI tool, plus Python recommended.")], [("Is Tableau mandatory?", "No, if you know Power BI; basics help.")], [("How do you show tool proficiency?", "Projects with documentation.")], [("What tools do you use?", "Name 4 tools and 1 project each.")], kind="python", prereq="None."),

P(M10, "git-github-and-environments", "Lesson 2: Git and GitHub, Jupyter, Colab, VS Code, DBeaver and Kaggle (Practical Setup)",
 "Install and use the supporting tools. Detailed Git/GitHub teaching continues in module 13.",
 ["Initialise a repo and make commits", "Push to GitHub", "Run Jupyter or Colab", "Connect DBeaver/VS Code to PostgreSQL", "Find datasets and notebooks on Kaggle"],
 """
**Git basics:** `git init`, `git add .`, `git commit -m "message"`, `git status`, `git log --oneline`, `git branch`, `git switch -c feature`, `git remote add origin URL`, `git push -u origin main`, `git pull`. **.gitignore** keeps junk and secrets out (`.venv/`, `*.pbix` if large, `.env`).
**Jupyter:** `pip install jupyterlab; jupyter lab`. **Google Colab:** colab.research.google.com - upload CSVs or mount Drive; free, no install.
**VS Code:** install Python and Jupyter extensions; open the repo folder; select the interpreter (.venv).
**DBeaver (free):** New connection -> PostgreSQL -> host localhost, port 5432, database shopsphere, user/password -> Test Connection; run SQL scripts, view ER diagrams.
**PostgreSQL setup:** install PostgreSQL, `createdb shopsphere`, then `03-SQL-FOR-DATA-ANALYSIS/database/build_db.sh`.
**Kaggle:** datasets, notebooks, free courses; always read licences. **Google Sheets:** `=QUERY(range, "select A, sum(C) group by A")`, `=IMPORTRANGE(url, range)`, `=ARRAYFORMULA()`, `=XLOOKUP()` also exists.""",
 "Employers expect a GitHub link and basic comfort with these tools.", "Commit each project step with a clear message so your history tells the story.",
 "git add . && git commit -m \"Add sales cleaning notebook\" && git push",
 [("import subprocess, tempfile, os", "Demonstrate Git safely in a temp folder."), ("d = tempfile.mkdtemp()", "Create a throwaway directory."), ("run = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True).stdout.strip()", "Helper to run commands."), ("run('git', 'init', '-q')", "Initialise a repository."), ("open(os.path.join(d, 'README.md'), 'w').write('# Demo')", "Create a file."), ("run('git', 'add', '.')", "Stage it."), ("run('git', '-c', 'user.name=Demo', '-c', 'user.email=demo@example.com', 'commit', '-qm', 'Initial commit')", "Commit it."), ("print(run('git', 'log', '--oneline'))", "Show the history (one commit).")],
 "Create a GitHub account, a repository called `data-analyst-portfolio`, and push this academy's folder 11-INDUSTRY-PROJECTS to it.", "git init; git add 11-INDUSTRY-PROJECTS; git commit -m 'Add projects'; git remote add origin <your-url>; git push -u origin main", "Never commit passwords or API keys.",
 ["Committing secrets.", "Huge binary files.", "Vague commit messages."], ["Commit small and often.", "Write README first."],
 [("What does git commit do?", "Saves a snapshot of staged changes with a message.")], [("What is .gitignore?", "A list of files Git should not track.")], [("What is a branch?", "An independent line of development.")], [("Have you used GitHub?", "Yes - describe your portfolio repo and READMEs.")], prereq="None."),
]
LESSONS = {M7: L7, M8: L8, M9: L9, M10: L10}
