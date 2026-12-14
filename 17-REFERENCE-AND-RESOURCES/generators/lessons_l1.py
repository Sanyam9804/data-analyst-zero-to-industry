M = "01-DATA-ANALYTICS-FUNDAMENTALS"

LESSONS = [
dict(module=M, slug="what-is-data-and-types-of-data", title="Lesson 1: What Is Data? Types of Data",
 intro="Everything an analyst does starts with data. In this lesson you learn what data is and the main ways it is classified, so you always know what you can (and cannot) do with a column.",
 objectives=["Define data, information and insight", "Tell structured, semi-structured and unstructured data apart", "Classify a column as quantitative (discrete/continuous) or qualitative (nominal/ordinal)", "Explain primary vs secondary data with an example"],
 prereq="None - this lesson starts from zero.",
 concept="""
**Data** is a recorded fact: a number, word, date, click or image. **Information** is data that has been organised so it answers a question. An **insight** is information that tells you what to do.

*Example:* `1299` is data. "The average order was Rs. 1,299" is information. "Orders under Rs. 1,000 are shrinking, so test a free-shipping threshold" is an insight.

**Structured vs unstructured**
- *Structured*: rows and columns with a fixed schema (Excel sheets, SQL tables, CSV). Easy to analyse.
- *Semi-structured*: has tags but no fixed table shape (JSON, XML, logs).
- *Unstructured*: free text, images, audio, video, PDFs. Needs extra processing before analysis.

**Quantitative vs qualitative**
- *Quantitative* (numbers you can calculate with): **discrete** (counts: orders, tickets) or **continuous** (measurements: price, weight, time).
- *Qualitative* (categories/labels): **nominal** (no order: city, gender, payment method) or **ordinal** (ordered: rating 1-5, "Low/Medium/High").

**Primary vs secondary**
- *Primary data* you collect yourself for this question (survey, A/B test, interviews).
- *Secondary data* was collected by someone else for another reason (company database, government statistics, Kaggle files).

**A trap:** ID columns and phone numbers look numeric but are *labels*; you never average them. Ratings (1-5) are ordinal; averaging them is common but you must remember the gaps are not equal.""",
 importance="Choosing a chart, a formula or a statistic depends on the data type. Averaging a nominal column or summing an ID is a classic beginner error that produces confident but meaningless numbers.",
 example="ShopSphere (our fictional retailer) stores orders in SQL tables (structured), product reviews as free text (unstructured), and web click events as JSON (semi-structured). The analyst's first job on any project is to list which columns exist and what type each one is.",
 syntax="""
No formula. Use this decision rule for any column:

1. Can I do arithmetic on it in a meaningful way? -> **Quantitative** (discrete or continuous)
2. Is it a label? -> **Qualitative**: ordered labels = ordinal, unordered = nominal
3. Is it an identifier or date? -> **Identifier / time** (special handling)""",
 demo=dict(kind="python", lines=[
  ("cust = pd.read_csv(D + 'customers.csv')", "Load the customers table (structured data) into a pandas DataFrame."),
  ("print(cust.shape)", "Show (rows, columns)."),
  ("print(cust.dtypes.head(8))", "Show the technical type pandas guessed for each column."),
  ("print(cust['segment'].value_counts())", "A qualitative (nominal) column: count each category."),
  ("print(round(cust['customer_id'].mean(), 1))", "Meaningless: an ID is a label, so this 'average' tells you nothing. This is the trap."),
 ]),
 exercise=dict(task="Open `15-PRACTICE-LAB/datasets/products.csv`. For every column write its data type (nominal, ordinal, discrete, continuous, identifier, date, boolean). Then use pandas to count how many products are in each `category`.",
  kind="python", solution="p = pd.read_csv(D + 'products.csv')\nprint(p.dtypes)\nprint(p['category'].value_counts())",
  explain="`product_id` identifier; `product_name`, `category`, `subcategory`, `brand` nominal; `unit_cost`, `unit_price` continuous; `launch_date` date; `is_active` boolean (nominal)."),
 mistakes=["Treating IDs, phone numbers or PIN codes as numbers to sum or average.", "Assuming every number column is quantitative (a '1-5' satisfaction code is ordinal).", "Ignoring that the same column can be stored as text (e.g., 'Rs. 1,299') and so cannot be summed until cleaned."],
 practices=["Write a data dictionary (column, type, meaning, example) before analysing.", "Check types as the first step of every project.", "Keep identifiers as text so leading zeros and long numbers are not damaged."],
 q_beg=[("Is 'city' qualitative or quantitative?", "Qualitative (nominal) - it is a label with no order."), ("Give one example each of discrete and continuous data.", "Discrete: number of orders (0,1,2...). Continuous: order value in rupees or delivery time in hours."), ("Is a customer review text structured?", "No - it is unstructured text.")],
 q_int=[("Why shouldn't you average `customer_id`?", "It is an identifier (a label); the arithmetic result has no business meaning."), ("Is a 1-5 star rating nominal, ordinal or continuous? Explain.", "Ordinal: categories with a natural order but unequal/unknown gaps.")],
 q_adv=[("A column `pincode` contains 110001, 400001, 560001. A teammate calculates its mean. What do you say and what type should it be?", "Pincode is a nominal label; store as text. A mean of pincodes is meaningless. If you need geography, group by pincode or map to region.")],
 q_view=[("What is the difference between data, information and insight?", "Data = raw facts; information = organised data that answers a question; insight = information that drives a decision."), ("Primary vs secondary data - which would you prefer and why?", "Primary fits the question exactly but costs time/money; secondary is cheap and fast but may not match the question. Start with secondary, collect primary when gaps matter.")]),

dict(module=M, slug="what-is-data-analytics-and-the-analyst-role", title="Lesson 2: What Is Data Analytics? What Does a Data Analyst Do?",
 intro="Data analytics turns raw data into decisions. This lesson explains the job, the daily work and the skills of a Data Analyst so you know exactly what you are training for.",
 objectives=["Define data analytics in one sentence", "List the daily tasks of a Data Analyst", "Describe the core skills and tools", "Explain how analysts create business value"],
 concept="""
**Data analytics** is the process of collecting, cleaning, examining and interpreting data to answer business questions and support decisions.

**A Data Analyst typically:**
1. Meets stakeholders to understand the question ("Why did Q3 sales fall in the South?").
2. Finds and extracts data (SQL queries, Excel files, APIs).
3. Cleans it (duplicates, missing values, wrong formats).
4. Analyses it (grouping, comparing, trends, statistics).
5. Visualises it (Excel/Power BI dashboards, charts).
6. Communicates findings and recommendations (slides, dashboards, short emails).
7. Maintains reports (weekly/monthly MIS, KPI dashboards).

**Skills ladder:** Excel -> SQL -> a BI tool (Power BI/Tableau) -> Python basics -> statistics -> communication. Communication is the skill that is most often missing in juniors.

**What an analyst is *not* paid for:** building complex models nobody uses. They are paid for *decisions improved*.""",
 importance="Knowing the real job prevents two mistakes: learning too many tools shallowly, and ignoring the business and communication side that hiring managers test in interviews.",
 example="A category manager asks: 'Which products should we discount before Diwali?' The analyst pulls 3 years of sales (SQL), finds slow-moving high-stock products (inventory table), computes margins (Excel/pandas) and recommends 12 products with the discount % that still keeps margin above 15%.",
 syntax="Value of analysis = (Quality of question) x (Quality of data) x (Quality of communication)\nIf any factor is near zero the whole result is near zero.",
 demo=dict(kind="sql", lines=[
  ("SELECT category,", "Group results by product category."),
  ("       ROUND(SUM(s.quantity * s.unit_price * (1 - s.discount_pct/100.0))) AS revenue", "Revenue = quantity x price after discount, summed per category."),
  ("FROM sales s JOIN products p USING (product_id)", "Combine each sale line with its product to get the category."),
  ("GROUP BY category ORDER BY revenue DESC;", "One row per category, biggest first - a first 'where is the money?' answer."),
 ]),
 exercise=dict(task="Pretend a manager asks 'Which channel brings the most orders?'. Write the business question precisely, name the table and columns you would use, then run a query.", kind="sql",
  solution="SELECT channel, COUNT(*) AS orders\nFROM orders\nWHERE status <> 'Cancelled'\nGROUP BY channel\nORDER BY orders DESC;",
  explain="Question: 'How many non-cancelled orders came through each sales channel 2023-2025?' Table `orders`, columns `channel`, `status`."),
 mistakes=["Starting analysis before the business question is clear.", "Reporting numbers without a recommendation.", "Believing the job is only 'make dashboards'."],
 practices=["Restate the question back to the stakeholder in one sentence.", "Always finish with: finding -> reason -> recommended action.", "Document assumptions."],
 q_beg=[("Define data analytics in one sentence.", "Using data to answer business questions and support decisions."), ("Name three daily tasks of a Data Analyst.", "Writing SQL queries, cleaning data, building dashboards/reports, presenting insights.")],
 q_int=[("Why is communication called the most underrated analyst skill?", "Insights have no value until stakeholders understand and act on them; technical skill alone does not change decisions.")],
 q_adv=[("A manager says 'sales are bad, analyse it'. What do you do first?", "Clarify: which metric (revenue/orders/margin), which period and compared with what (last year/target), which segment. Agree on a definition before pulling data.")],
 q_view=[("What does a Data Analyst do?", "Collects, cleans, analyses and visualises data to answer business questions, then communicates recommendations."), ("Why do you want to be a Data Analyst?", "Structure answer: curiosity about how data drives decisions, a concrete project you built, and what business value you want to create.")]),

dict(module=M, slug="data-lifecycle-collection-to-storytelling", title="Lesson 3: The Data Analytics Lifecycle (Collection to Storytelling)",
 intro="Every analysis passes through the same stages. Learn the seven stages, what happens in each, and see a real mini-example run on messy data.",
 objectives=["Name and order the stages of the analytics lifecycle", "Explain collection, processing, cleaning, transformation, analysis, visualisation and storytelling", "Spot data quality problems in a raw file", "Connect each stage to a tool"],
 concept="""
**The lifecycle**

| # | Stage | Question it answers | Typical tools |
|---|---|---|---|
| 0 | Business question | What decision are we supporting? | Meetings, notes |
| 1 | **Data collection** | Where is the data? | SQL, APIs, exports, surveys, web forms |
| 2 | **Data processing** | Is it loaded in a usable form? | Power Query, pandas, ETL |
| 3 | **Data cleaning** | Is it correct and consistent? | Excel, SQL, pandas |
| 4 | **Data transformation** | Is it shaped for the analysis? | Calculated columns, joins, pivots |
| 5 | **Data analysis** | What is happening and why? | SQL, pivot tables, Python, statistics |
| 6 | **Data visualisation** | How do I show it clearly? | Power BI, Excel, Matplotlib |
| 7 | **Data storytelling** | What should the audience do? | Slides, dashboards, short memos |

**Analysts spend 50-70% of their time on stages 1-4.** Clean data is not glamorous, but wrong data makes every later stage wrong.

**Real-world example (ShopSphere):** Question: "Is our festive discounting hurting profit?" Collect orders + sales + products (SQL). Clean: remove cancelled orders. Transform: compute profit per line. Analyse: compare profit % in Oct-Dec vs other months. Visualise: a line chart of margin by month. Story: "Margins drop 4 points in festive months because 20% discounts are used on low-margin Electronics; cap Electronics discounts at 10%."
""",
 importance="Interviewers ask 'walk me through your project'. The lifecycle is the skeleton of a good answer.",
 example="A bank collects loan applications (collection), loads them to a warehouse (processing), fixes missing incomes (cleaning), builds age bands (transformation), finds approval rates by band (analysis), charts them (visualisation) and recommends a policy change (storytelling).",
 syntax="Lifecycle = Question -> Collect -> Process -> Clean -> Transform -> Analyse -> Visualise -> Story -> Action -> (new question)",
 demo=dict(kind="python", lines=[
  ("raw = pd.read_csv(D + 'messy_sales.csv')", "COLLECT: load the raw file exactly as received."),
  ("print('rows:', len(raw))", "Know the size before changing anything."),
  ("print('duplicate rows:', raw.duplicated().sum())", "CLEAN check 1: exact duplicates."),
  ("print('missing quantity:', raw['quantity'].isna().sum())", "CLEAN check 2: missing values."),
  ("print(raw['region'].str.strip().str.title().value_counts())", "CLEAN check 3: standardise text, then count - 5 regions instead of many spellings."),
  ("clean = raw.drop_duplicates()", "TRANSFORM/CLEAN: remove duplicates (keep a copy of raw!)."),
  ("print('rows after de-dup:', len(clean))", "Prove the change with a before/after count."),
 ]),
 exercise=dict(task="Using `messy_sales.csv`, count how many rows have a *negative or zero* quantity. Decide (and write down) what you would do with them and why.", kind="python",
  solution="m = pd.read_csv(D + 'messy_sales.csv')\nprint((m['quantity'] <= 0).sum())",
  explain="Quantities <= 0 are invalid for a sale. Do not silently delete: flag, ask the data owner (maybe returns), then exclude from revenue analysis and document the decision."),
 mistakes=["Cleaning in place and losing the raw file.", "Skipping the business question and diving into data.", "Not recording what you changed (no audit trail)."],
 practices=["Keep raw data read-only; clean into a new file.", "Log every cleaning decision with counts.", "Validate after each stage (row counts, totals)."],
 q_beg=[("List the stages of the analytics lifecycle in order.", "Question, collection, processing, cleaning, transformation, analysis, visualisation, storytelling."), ("Which stage usually takes the most time?", "Collection and cleaning (about half or more of project time).")],
 q_int=[("What is the difference between data cleaning and data transformation?", "Cleaning fixes errors (duplicates, missing, typos). Transformation reshapes or derives data (joins, new columns, aggregation) for analysis.")],
 q_adv=[("After de-duplication, the row count dropped from 1,555 to 1,500. How do you justify this to a stakeholder?", "Show the log: 55 exact duplicate rows removed. Reconcile totals before/after and confirm the removed rows were true duplicates (same order_id and all fields).")],
 q_view=[("Walk me through the lifecycle of a project you did.", "Use the 7-stage skeleton with one sentence and one number per stage."), ("How do you ensure data quality?", "Profile (types, nulls, duplicates, ranges), validate against source totals, document rules, re-run checks after every transformation.")]),

dict(module=M, slug="four-types-of-analytics", title="Lesson 4: Descriptive, Diagnostic, Predictive and Prescriptive Analytics",
 intro="Analytics questions come in four flavours. Knowing which one you are being asked tells you which method to use.",
 objectives=["Define the four types of analytics", "Match a business question to its type", "Show a simple example of each using real data", "Explain which types a junior analyst mainly performs"],
 concept="""
| Type | Question | Example | Typical method |
|---|---|---|---|
| **Descriptive** | What happened? | Revenue by year | Aggregation, charts, KPIs |
| **Diagnostic** | Why did it happen? | Why did 2025 revenue grow? Which category/region drove it? | Drill-down, comparisons, correlation |
| **Predictive** | What will probably happen? | Next quarter's sales | Trend, regression, forecasting |
| **Prescriptive** | What should we do? | Which products to discount, how much stock to order | Rules, optimisation, experiments |

Junior analysts work mostly in **descriptive and diagnostic**; predictive/prescriptive are growth areas. Machine learning is optional for entry-level roles.""",
 importance="A stakeholder who asks 'why' needs diagnostic work, not another dashboard of 'what'. Matching the question to the type avoids wasted work.",
 example="Descriptive: Delivered orders fell 3% in March. Diagnostic: the drop is only in the North region after a courier change. Predictive: if unchanged, April will fall another 3%. Prescriptive: switch courier back for North and monitor weekly.",
 syntax="Growth % = (This period - Previous period) / Previous period x 100\nContribution % = Segment change / Total change x 100",
 demo=dict(kind="sql", lines=[
  ("WITH yearly AS (", "Start a CTE (temporary named result) holding revenue per year and category."),
  ("  SELECT EXTRACT(YEAR FROM o.order_date)::int AS yr, p.category,", "Pull the year from the order date; keep category."),
  ("         SUM(s.quantity*s.unit_price*(1-s.discount_pct/100.0)) AS revenue", "Revenue per group."),
  ("  FROM sales s JOIN orders o USING (order_id) JOIN products p USING (product_id)", "Join lines to orders (date) and products (category)."),
  ("  WHERE o.status <> 'Cancelled'", "Cancelled orders are not revenue."),
  ("  GROUP BY 1, 2)", "Group by the 1st and 2nd selected columns."),
  ("SELECT category,", "Diagnostic view per category..."),
  ("       ROUND(MAX(revenue) FILTER (WHERE yr=2025) - MAX(revenue) FILTER (WHERE yr=2024)) AS change_2025_vs_2024", "...change in revenue 2025 vs 2024: which category drove growth?"),
  ("FROM yearly GROUP BY category ORDER BY change_2025_vs_2024 DESC;", "Biggest contributors first."),
 ]),
 exercise=dict(task="Descriptive: compute total revenue per year. Diagnostic: which region contributed most to 2025's growth over 2024? (Use the `sales_flat.csv` data in pandas.)", kind="python",
  solution="f = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])\nf['yr'] = f.order_date.dt.year\nprint(f.groupby('yr').revenue.sum().round(0))\nr = f.pivot_table(index='region', columns='yr', values='revenue', aggfunc='sum')\nprint((r[2025] - r[2024]).round(0).sort_values(ascending=False))",
  explain="First block is descriptive (what), second is diagnostic (where growth came from)."),
 mistakes=["Giving a descriptive answer to a 'why' question.", "Predicting without checking that history is stable.", "Recommending actions that the data does not support."],
 practices=["Label each slide/insight with the question type.", "Move from descriptive to diagnostic by slicing one dimension at a time.", "State the uncertainty on predictions."],
 q_beg=[("Which type answers 'What happened?'", "Descriptive."), ("Which answers 'What should we do?'", "Prescriptive.")],
 q_int=[("Revenue fell 8%. Give one diagnostic question you would ask.", "Which category/region/channel/customer segment caused the drop, and did price, volume or mix change?")],
 q_adv=[("Revenue grew 22% but profit grew 18%. Which analysis type explains the gap and what would you check?", "Diagnostic: compare margin by category, discount levels and cost changes; check mix shift to lower-margin products.")],
 q_view=[("Explain the four types of analytics with one example each.", "Use the same business story: what happened, why, what next, what to do."), ("Is machine learning required to be a data analyst?", "No. Entry-level analysts mainly do descriptive/diagnostic work with SQL, Excel/BI and Python; ML is an optional growth area.")]),

dict(module=M, slug="bi-and-data-driven-decisions", title="Lesson 5: Business Intelligence and Data-Driven Decision-Making",
 intro="Business Intelligence (BI) is the system of dashboards and reports that lets a company see its performance. This lesson explains BI and what 'data-driven' really means.",
 objectives=["Define business intelligence", "List BI components (sources, warehouse, ETL, model, dashboards)", "Explain data-driven vs gut-feel decisions", "Define KPI and give examples"],
 concept="""
**Business Intelligence** = people, processes and tools that turn operational data into regular, trusted reporting.

**BI architecture (simple)**
`Source systems (orders, HR, finance) -> ETL/ELT -> Data warehouse/Database -> Data model (facts + dimensions) -> Dashboards/Reports -> Decisions`

**KPI (Key Performance Indicator):** a measurable number tied to a goal. Good KPIs are *specific, measurable, owned, time-bound*. Examples: Revenue, Gross margin %, Average order value, Repeat purchase rate, Customer churn %, Employee attrition %, Cost per acquisition.

**Data-driven decision making** means: define the decision -> pick the metric -> collect evidence -> decide -> measure the result. It does *not* mean ignoring experience; it means testing it.

**Reporting vs analysis:** reporting says *what* (repeatable, scheduled). Analysis says *why / so what* (one-off, investigative). BI covers reporting plus self-service exploration.""",
 importance="Most entry-level analyst jobs (MIS, reporting, BI analyst) are BI jobs: building and maintaining trusted KPI reports.",
 example="ShopSphere's weekly MIS report shows revenue, orders, AOV, return rate and stock-outs. When return rate crosses 6%, an alert triggers a deep-dive analysis.",
 syntax="Average Order Value (AOV) = Total revenue / Number of orders\nReturn rate = Returned orders / Delivered+Returned orders",
 demo=dict(kind="sql", lines=[
  ("SELECT TO_CHAR(o.order_date, 'YYYY') AS year,", "Year label for each KPI row."),
  ("       COUNT(DISTINCT o.order_id) AS orders,", "Number of distinct orders."),
  ("       ROUND(SUM(line_revenue)) AS revenue,", "Total revenue (from the sales_detail view)."),
  ("       ROUND(SUM(line_revenue)/COUNT(DISTINCT o.order_id)) AS aov", "KPI: average order value."),
  ("FROM orders o JOIN sales_detail d ON d.order_id = o.order_id", "Join orders with their revenue lines."),
  ("WHERE o.status <> 'Cancelled' GROUP BY 1 ORDER BY 1;", "Exclude cancelled orders, one row per year."),
 ]),
 exercise=dict(task="Write a query that returns the *return rate* (returned orders / all non-cancelled orders) per year, as a percentage with 1 decimal.", kind="sql",
  solution="SELECT EXTRACT(YEAR FROM order_date)::int AS year,\n       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'Returned') / COUNT(*), 1) AS return_rate_pct\nFROM orders\nWHERE status <> 'Cancelled'\nGROUP BY 1 ORDER BY 1;",
  explain="`FILTER (WHERE ...)` counts only returned orders; dividing by all non-cancelled orders gives the rate."),
 mistakes=["Defining a KPI differently in different reports.", "Too many KPIs on one dashboard.", "Reporting a KPI with no target or comparison."],
 practices=["Write each KPI's definition and owner in a KPI dictionary.", "Show KPIs with a comparison (vs last period, vs target).", "Limit a dashboard page to 5-7 key visuals."],
 q_beg=[("What is a KPI?", "A measurable value that shows progress toward a business goal."), ("Name three KPIs for an e-commerce company.", "Revenue, average order value, conversion rate (also return rate, CAC, repeat rate).")],
 q_int=[("What is the difference between reporting and analysis?", "Reporting is routine 'what happened'; analysis investigates 'why' and 'what next'.")],
 q_adv=[("Two teams report different 'monthly revenue' numbers. How do you resolve it?", "Compare definitions (gross vs net of returns, order date vs ship date, cancelled included?), trace to the source table, agree one definition in a KPI dictionary and build a single certified dataset.")],
 q_view=[("What is Business Intelligence?", "Tools and processes that collect, model and present business data as trusted dashboards/reports for decision making."), ("What does data-driven mean to you?", "Decisions backed by measurable evidence and followed by measuring results, while still using domain judgment.")]),

dict(module=M, slug="analyst-vs-business-analyst-vs-scientist-vs-bi", title="Lesson 6: Data Analyst vs Business Analyst vs Data Scientist vs BI Analyst",
 intro="Job titles overlap. Learn the real differences so you can read a job description and target the right entry-level role.",
 objectives=["Compare the four roles on focus, tools and outputs", "Read a job description and classify the role", "Choose an entry path that fits your skills"],
 concept="""
| | **Data Analyst** | **Business Analyst** | **BI Analyst / Developer** | **Data Scientist** |
|---|---|---|---|---|
| Main question | What do the data say? | What should the business/process change? | How do we track performance? | What will happen / can a model automate it? |
| Core tools | SQL, Excel, Power BI/Tableau, Python basics | Excel, SQL basics, Jira, process maps, documentation | Power BI/Tableau, DAX, SQL, data modeling | Python/R, ML libraries, statistics, SQL |
| Typical output | Analysis, dashboards, insight decks | Requirements (BRD/FRD), process improvements | Dashboards, semantic models, scheduled reports | Predictive models, experiments |
| Maths depth | Descriptive stats, A/B basics | Light | Light-moderate (DAX logic) | Heavy (probability, ML) |
| Stakeholder time | High | Very high | Medium | Medium |

**Related entry roles:** *MIS Analyst* (Excel/SQL reports for management), *Reporting Analyst* (scheduled reports and dashboards), *Operations Analyst* (process KPIs in logistics/ops), *Data Analyst Intern/Junior Data Analyst* (generalist: SQL + Excel + BI).

**Rule of thumb:** If the JD stresses *requirements, process, stakeholders* -> BA. *Dashboards, DAX, models* -> BI. *SQL, analysis, insights* -> Data Analyst. *Machine learning, model deployment* -> Data Scientist.""",
 importance="Applying blindly to every 'data' title wastes effort. Matching your portfolio to the role's tools raises interview rates.",
 example="'Reporting Analyst - Excel, SQL, Power BI, monthly MIS' -> your Project 1 (Excel) + Project 3 (Power BI) are the evidence to show.",
 syntax="Fit score = (skills you can prove with a project) / (skills listed as required)",
 demo=dict(kind="text", lines=[], expected="Skill gap check (example):\nJD requires: SQL, Excel, Power BI, communication  -> 4\nYou can prove with projects: SQL (Project 2), Excel (Project 1), Power BI (Project 3) -> 3\nFit = 3/4 = 75%  -> apply, and prepare a story for communication."),
 exercise=dict(task="Find two real job descriptions (Naukri/LinkedIn) for 'Junior Data Analyst' and 'MIS Analyst'. For each list required tools, then compute your fit score (skills you can prove / skills required).", kind="text", solution="Table: skill | required in JD1 | required in JD2 | my proof (project/notebook).", expected="A two-column comparison and two fit percentages.", explain="Add missing skills to your plan; remove JDs below 50% fit for now."),
 mistakes=["Believing Data Scientist is the 'next level' that every analyst must want.", "Applying only to titles that say 'Data Analyst' and missing MIS/Reporting roles.", "Listing tools you cannot demonstrate."],
 practices=["Build the 4-tool base: Excel, SQL, Power BI, Python.", "Tailor resume bullets to the JD's language.", "Keep one project per core tool."],
 q_beg=[("Which role focuses on requirements and process improvement?", "Business Analyst."), ("Which role builds dashboards and data models mostly?", "BI Analyst/Developer.")],
 q_int=[("How is a Data Analyst different from a Data Scientist?", "Analysts explain what happened/why using SQL/BI/stats; scientists build predictive models with ML and deeper maths.")],
 q_adv=[("A JD says 'Data Analyst' but lists Spark, Kafka and TensorFlow. What do you conclude?", "It is closer to a data engineer/scientist role or an unrealistic wish list; check the team and responsibilities before applying.")],
 q_view=[("Why Data Analyst and not Data Scientist?", "I enjoy business problems, communication and dashboards; I will add predictive skills over time but my current strength is SQL, BI and storytelling.")]),

dict(module=M, slug="thinking-like-an-analyst", title="Lesson 7: Thinking Like an Analyst (Questions, Hypotheses, Metrics)",
 intro="Tools are easy; framing problems is the real skill. Learn a repeatable way to turn a vague request into an analysis plan.",
 objectives=["Turn a vague request into a precise question", "Write a hypothesis and the metric that tests it", "Apply a simple 'metric tree' to break a KPI down", "Plan an analysis in five lines"],
 concept="""
**The 5-line analysis plan**
1. **Decision:** what will change because of this?
2. **Question:** one precise, measurable question.
3. **Metric:** definition, numerator, denominator, time period.
4. **Cut:** by which dimensions (region, channel, product, customer segment, time)?
5. **Output:** table, chart or dashboard, for whom, by when.

**Metric tree** - break a KPI into drivers so you know where to look:
`Revenue = Orders x Average order value`; `Orders = Customers x Orders per customer`; `AOV = Items per order x Average item price`.

**Hypothesis style:** "If X then Y because Z, measured by M." Example: "If free shipping starts at Rs. 999, AOV will rise because customers add items, measured by AOV per order."

**Investigating a decline**: check (1) is it real (data issue?), (2) where (segment), (3) when (timing), (4) what changed (price, mix, promotion, supply), (5) so what (action).""",
 importance="This is the most-asked interview scenario: 'revenue declined, what do you do?'. A structured approach beats guessing.",
 example="Request: 'Why are sales down?'. Plan: Decision = adjust promotions; Metric = monthly net revenue vs same month last year; Cuts = region, category, channel; Output = 1-page deck.",
 syntax="Revenue = Orders x AOV\nAOV = Revenue / Orders\nMix effect: change in the share of high/low-margin items",
 demo=dict(kind="sql", lines=[
  ("SELECT EXTRACT(YEAR FROM o.order_date)::int AS year,", "Year."),
  ("       COUNT(DISTINCT o.order_id) AS orders,", "Driver 1: number of orders."),
  ("       ROUND(SUM(d.line_revenue) / COUNT(DISTINCT o.order_id)) AS aov,", "Driver 2: average order value."),
  ("       ROUND(SUM(d.line_revenue)) AS revenue", "Result = orders x AOV (approximately, before rounding)."),
  ("FROM orders o JOIN sales_detail d USING (order_id)", "Orders and their line revenue."),
  ("WHERE o.status <> 'Cancelled' GROUP BY 1 ORDER BY 1;", "Valid orders only."),
 ]),
 exercise=dict(task="Using the metric tree, decide from the demo output whether 2025's revenue growth came mainly from more orders or higher AOV. Write one sentence.", kind="text", solution="Compare 2024 vs 2025 growth % of orders and of AOV; whichever grew more is the main driver.", expected="Orders grew faster than AOV, so growth is volume-led (confirm with the numbers from the demo)."),
 mistakes=["Starting queries without a defined metric.", "Looking only at the total and never at segments.", "Forgetting to check whether the data itself changed (tracking bug, new data source)."],
 practices=["Write the metric definition before the query.", "Decompose KPIs into drivers.", "State the comparison base (vs last year? target?)."],
 q_beg=[("What is a hypothesis in analytics?", "A testable statement about cause and effect that a metric can confirm or reject.")],
 q_int=[("Break down revenue into drivers.", "Revenue = number of customers x orders per customer x average order value.")],
 q_adv=[("Revenue is down 10% YoY. Give your investigation steps.", "1) Validate data/definitions. 2) Compare orders vs AOV. 3) Slice by region/category/channel/customer segment. 4) Check timing, promotions, stock-outs, pricing. 5) Quantify each factor and recommend action.")],
 q_view=[("How would you investigate declining revenue?", "Use the five steps: validate, decompose, segment, find what changed, recommend and quantify impact."), ("How do you handle a vague request?", "Ask clarifying questions about decision, metric, period, audience; confirm in writing before analysing.")]),
]
