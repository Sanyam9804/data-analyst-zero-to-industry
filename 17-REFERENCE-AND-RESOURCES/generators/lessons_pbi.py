from lessonlib import mk
M = "05-POWER-BI"
F = "f=pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv',parse_dates=['order_date']); v=f[f.status!='Cancelled']\n"
NV = "**Not validated in Power BI Desktop** (this repository was built without Power BI). Expected values below are computed independently in Python so you can check your own report.\n\n"
def P(slug, title, intro, obj, concept, imp, ex, syn, lines, task, sol, expl, mist, prac, qb, qi, qa, qv, verify, ex_verify):
    l = mk(M, slug, title, intro, obj, NV + concept.strip(), imp, ex, syn, lines, task, sol, expl, mist, prac, qb, qi, qa, qv, kind="excel", ex_kind="excel", verify=verify, ex_verify=ex_verify, prereq="Excel lessons and SQL basics are helpful (star schema, joins).")
    return l
LESSONS = [
P("powerbi-fundamentals", "Lesson 1: Power BI Fundamentals (Desktop, Service, Architecture, Connection Modes)",
 "Power BI is Microsoft's BI platform: connect to data, model it, build visuals and share them. This lesson maps the product and its parts.",
 ["Differentiate Power BI Desktop, Service and Mobile", "Describe the architecture: data sources -> Power Query -> data model -> DAX -> report -> Service", "Choose between Import, DirectQuery and Live connection", "Connect to Excel, CSV and SQL (PostgreSQL) sources"],
 """
- **Power BI Desktop** (free Windows app): build the model and report (.pbix). **Power BI Service** (app.powerbi.com): publish, share, schedule refresh, dashboards, workspaces. **Mobile**: view.
- **Architecture:** Source -> **Power Query** (clean/shape) -> **Data model** (tables + relationships + DAX) -> **Report** (visuals) -> **Publish** to a workspace -> **Refresh** (gateway for on-premises data).
- **Import mode:** data is copied into the in-memory VertiPaq engine: fastest, scheduled refresh, 1 GB model limit on shared capacity (per dataset). **DirectQuery:** queries run live on the source: always fresh but slower and limits DAX/M features. **Live connection:** to a published dataset or Analysis Services; model is elsewhere. **Composite:** mix.
- **Connect:** Home > Get data > Text/CSV, Excel workbook, PostgreSQL database (Server, Database, optional SQL statement). Use the Navigator to tick tables, then *Transform Data*.
- **Pane layout:** Report view, Table view, Model view, DAX query view.
- Mac users: Desktop runs only on Windows; use a VM/cloud PC or the Service's web authoring.""",
 "Knowing the architecture lets you troubleshoot refresh failures and choose the right mode - a frequent interview topic.", "ShopSphere's sales dashboard imports 22,000 sales lines nightly from PostgreSQL, refreshed by a gateway at 6 a.m.",
 "Home > Get data > Text/CSV > fact_sales.csv > Transform Data",
 [("Home > Get data > Text/CSV > select fact_sales.csv", "Open the file preview."), ("Click Transform Data", "Opens Power Query to clean before loading."), ("Repeat for dim_date, dim_product, dim_customer, dim_employee", "Load all star-schema tables from 05-POWER-BI/data."), ("Home > Close & Apply", "Load into the model (Import mode)."), ("Model view: check relationships", "Verify tables connect.")],
 "Load the five star-schema files and report the row count of fact_sales shown in the Table view (Data pane).", "Row count: see expected result; Table view shows 22,081 rows for fact_sales.", "Your count should equal the expected value.", ["Using DirectQuery by default when Import would be faster.", "Loading unneeded columns.", "Mixing time zones."],
 ["Import by default.", "Name tables fact_ / dim_.", "Keep source files in a stable folder or use a parameter for the path."],
 [("What is the difference between Desktop and Service?", "Desktop builds models/reports; Service hosts, shares and refreshes them."), ("What does Import mode do?", "Copies data into the model for fast in-memory queries.")],
 [("When would you use DirectQuery?", "When data is huge or must be real-time and the source can handle the query load.")], [("Why might a dataset refresh fail in the Service?", "Credentials changed, gateway offline, source schema changed, or timeout.")],
 [("Explain Power BI architecture.", "Sources -> Power Query -> model -> DAX -> report -> publish -> refresh (gateway).")],
 "print(len(pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv')))", "print(len(pd.read_csv(D+'../../05-POWER-BI/data/fact_sales.csv')))"),

P("power-query-and-m", "Lesson 2: Power Query and M Language Fundamentals",
 "Power Query cleans and reshapes data before it enters the model. The same engine exists in Excel.",
 ["Clean columns: types, nulls, duplicates, trim, split", "Merge and append queries", "Pivot and unpivot", "Add conditional and custom columns", "Read and edit basic M code"],
 """
**Transform tab / right-click actions (each creates an Applied Step):** Remove Duplicates, Remove Errors, Replace Values/Errors, Fill Down/Up, Trim, Clean, Capitalize Each Word, Split Column (by delimiter/position), Change Type (use Locale for dates), Pivot/Unpivot Columns, Group By, Add Column > Conditional Column / Custom Column / Index.
**Merge Queries** = join (Left Outer, Inner, Full...). Expand the merged column afterwards. **Append Queries** = stack tables (same columns).
**M basics:** each step is `StepName = Function(PreviousStep, args)`; the query ends with `in LastStep`.
```
let
    Source = Csv.Document(File.Contents("C:\\data\\fact_sales.csv"),[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"order_date", type date}, {"net_revenue", type number}}),
    Valid = Table.SelectRows(Typed, each [status] <> "Cancelled"),
    Margin = Table.AddColumn(Valid, "margin_pct", each if [net_revenue] = 0 then null else [profit] / [net_revenue], type number)
in
    Margin
```
**Best practices:** filter early, remove unused columns early, set types last, one transformation purpose per step, rename steps, use parameters for file paths, disable load for staging queries, avoid merging huge tables unnecessarily. Query folding (steps translated to SQL) keeps database sources fast: check by right-clicking a step ("View Native Query").""",
 "Clean data is the foundation: wrong types or duplicates silently break DAX results.", "A monthly extract has dates as text and 'N/A' discounts; Power Query fixes both every refresh.",
 "= Table.SelectRows(Source, each [status] <> \"Cancelled\")\n= Table.AddColumn(Prev, \"Name\", each [a] * [b], type number)",
 [("Valid = Table.SelectRows(Typed, each [status] <> \"Cancelled\")", "Keeps only non-cancelled rows; `each` runs for every row and `[status]` is that row's status."), ("Margin = Table.AddColumn(Valid, \"margin_pct\", each [profit] / [net_revenue], type number)", "Adds a calculated column."), ("Grouped = Table.Group(Margin, {\"channel\"}, {{\"revenue\", each List.Sum([net_revenue]), type number}})", "Group By channel with a sum (like SQL GROUP BY).")],
 "In Power Query on fact_sales: remove cancelled rows, add `margin_pct`, group by channel to get revenue, and note the revenue for the Website channel.", "Steps as in the demo. Website revenue should match the value below.", "Same as expected output.", ["Changing type before cleaning text.", "Using Replace instead of Remove when rows are invalid.", "Merging on columns with different types."], ["Name each step.", "Keep staging queries load-disabled."],
 [("What is Applied Steps?", "The recorded list of transformations that re-run on refresh.")], [("Merge vs Append?", "Merge = join side-by-side; Append = stack rows.")], [("What is query folding?", "Power Query pushes steps to the source as native SQL so the database does the work.")],
 [("How do you unpivot month columns?", "Select the id columns, right-click > Unpivot Other Columns.")],
 F + "print(round(v[v.channel=='Website'].net_revenue.sum(),2))", F + "print(round(v[v.channel=='Website'].net_revenue.sum(),2))"),

P("data-modeling-star-schema", "Lesson 3: Data Modeling (Star Schema, Relationships, Date Tables)",
 "A good model makes DAX simple and reports fast. The recommended shape is the star schema.",
 ["Explain fact and dimension tables", "Compare star and snowflake schemas", "Create relationships with correct cardinality and filter direction", "Build and mark a date table", "Optimise a model"],
 """
- **Fact table** (events/transactions, numbers): fact_sales. **Dimension tables** (descriptions): dim_product, dim_customer, dim_date, dim_employee.
- **Star schema:** one central fact surrounded by dimensions, each joined by a single key (one-to-many, dimension -> fact). **Snowflake:** dimensions normalised into sub-dimensions (more joins, slower, harder).
- **Relationships:** Model view, drag key to key. **Cardinality:** One-to-many (1:*) is standard; many-to-many only when needed. **Cross-filter direction:** Single (dimension filters fact) is the default and safest; Both can create ambiguity and slow reports (use sparingly).
- **Date table:** one row per date, continuous, covering all data; create with DAX (`CALENDAR`/`CALENDARAUTO`) or import `dim_date`; **Mark as date table**; relate `dim_date[date]` to `fact_sales[order_date]`. Required for time intelligence.
- **Optimise:** remove unused columns, prefer integers for keys, avoid calculated columns on large tables (use measures), disable auto date/time, hide fact key columns and use measures for aggregations, reduce column cardinality (split datetime).""",
 "Most 'wrong total' bugs and slow reports come from a poor model, not from DAX.", "Relationship: dim_product[product_id] (1) -> fact_sales[product_id] (many); slicing by product category now filters sales.",
 "dim_date[date] 1 ---> * fact_sales[order_date]\ndim_product[product_id] 1 ---> * fact_sales[product_id]\ndim_customer[customer_id] 1 ---> * fact_sales[customer_id]",
 [("Model view > drag dim_product[product_id] onto fact_sales[product_id]", "Creates a 1:* relationship (single direction)."), ("Repeat for customer, employee, date", "Complete the star."), ("Table tools > Mark as date table > dim_date[date]", "Enables time intelligence."), ("Hide fact_sales key columns", "Keep the field list clean; analysts use dimension fields instead.")],
 "Create the star model. Then check: sum of net_revenue by dim_product[category] must equal the total net_revenue (no fan-out). What is the total?", "Total net revenue (all statuses) shown below.", "If a category total plus the others equals the grand total, the relationship is correct.", ["Joining two fact tables directly.", "Bi-directional filters everywhere.", "Date table with gaps or not marked.", "Using the fact table's date column for time intelligence."], ["Keep it a star.", "One date table.", "Hide technical columns."],
 [("What is a fact table?", "A table of measurable events, e.g., sales lines.")], [("What is cardinality?", "The relationship type between tables: 1:*, 1:1, *:*.")], [("Why avoid bi-directional filtering?", "Ambiguous filter paths, performance cost and unexpected totals.")], [("Star vs snowflake?", "Star: denormalised dimensions, simpler/faster; snowflake: normalised sub-dimensions.")],
 F + "print(round(f.net_revenue.sum(),2))", F + "print(round(f.net_revenue.sum(),2))"),

P("dax-basics-measures", "Lesson 4: DAX Basics (Calculated Columns, Measures, Aggregations, Row vs Filter Context)",
 "DAX is the formula language of Power BI. Measures calculate on the fly in the current filter context.",
 ["Distinguish calculated columns and measures", "Write SUM, AVERAGE, COUNT, DISTINCTCOUNT, DIVIDE, IF, SWITCH measures", "Explain row context and filter context", "Use iterators SUMX, AVERAGEX, COUNTX and RELATED"],
 """
- **Calculated column:** computed row by row at refresh and stored (uses *row context*). **Measure:** computed at query time for whatever the visual filters (uses *filter context*). Prefer measures for numbers you aggregate.
- **Filter context** = the filters from slicers, visual axes, rows/columns of a matrix. The same measure gives different values per cell.
- **Aggregators:** `SUM`, `AVERAGE`, `MIN`, `MAX`, `COUNT`, `COUNTROWS`, `DISTINCTCOUNT`.
- **Iterators (X functions):** `SUMX(table, expression)` evaluates the expression for each row, then sums: `SUMX(fact_sales, fact_sales[quantity]*fact_sales[unit_price])`. `AVERAGEX`, `COUNTX`, `MAXX`.
- **RELATED(col)** fetches a column from the one-side table in row context; `RELATEDTABLE` goes the other way.
- **DIVIDE(a, b, alt)** safe division. **IF**, **SWITCH(TRUE(), cond1, v1, cond2, v2, default)**.
- Naming: measures `[Total Revenue]`, columns `Table[Column]`. Keep measures in a dedicated `_Measures` table.""",
 "All KPIs on a dashboard are DAX measures; context is the concept interviewers probe most.", "[Average Order Value] = DIVIDE([Net Revenue], [Orders]) changes as you filter by region, month or channel with no extra code.",
 "Measure = expression\nTotal Revenue = SUM(fact_sales[net_revenue])\nMargin % = DIVIDE([Total Profit], [Total Revenue])",
 [("Net Revenue = CALCULATE(SUM(fact_sales[net_revenue]), fact_sales[status] <> \"Cancelled\")", "Sum revenue after removing cancelled orders (CALCULATE changes the filter context)."), ("Orders = CALCULATE(DISTINCTCOUNT(fact_sales[order_id]), fact_sales[status] <> \"Cancelled\")", "Unique non-cancelled orders."), ("AOV = DIVIDE([Net Revenue], [Orders])", "Average order value; DIVIDE avoids divide-by-zero."), ("Profit = CALCULATE(SUM(fact_sales[profit]), fact_sales[status] <> \"Cancelled\")", "Profit for valid orders."), ("Margin % = DIVIDE([Profit], [Net Revenue])", "Ratio of two measures - format as percentage.")],
 "Write measures for Net Revenue, Orders, AOV, Profit and Margin %; put them on cards. What should the cards show with no filters?", "The five measures above. Expected values below.", "Net revenue ~ 51.6 million; compare with the checksum.", ["Using calculated columns for aggregations.", "Dividing with `/` instead of DIVIDE.", "Forgetting to exclude cancelled orders consistently.", "Putting measures on the wrong table."], ["Build base measures once and reuse them.", "Format measures (currency, %).", "Comment complex DAX with //."],
 [("Measure vs calculated column?", "A measure is evaluated at query time in filter context; a calculated column is stored per row at refresh.")], [("What does DISTINCTCOUNT do?", "Counts unique values.")], [("Explain filter context with an example.", "A card shows total revenue, but in a table row for 'North' the same measure shows only North's revenue because the row filters the data.")],
 [("Difference between SUM and SUMX?", "SUM aggregates one column; SUMX evaluates an expression row by row then sums.")],
 F + "o=v.order_id.nunique(); r=v.net_revenue.sum(); p=v.profit.sum(); print('Net Revenue', round(r,2)); print('Orders', o); print('AOV', round(r/o,2)); print('Profit', round(p,2)); print('Margin %', round(p/r,4))",
 F + "o=v.order_id.nunique(); r=v.net_revenue.sum(); p=v.profit.sum(); print('Net Revenue', round(r,2)); print('Orders', o); print('AOV', round(r/o,2)); print('Profit', round(p,2)); print('Margin %', round(p/r,4))"),

P("dax-calculate-filters", "Lesson 5: CALCULATE, FILTER, ALL, ALLEXCEPT, REMOVEFILTERS and Context Transition",
 "CALCULATE is the most important DAX function: it changes filter context.",
 ["Use CALCULATE with filter arguments", "Use FILTER, ALL, ALLEXCEPT, REMOVEFILTERS", "Compute percent of total and ranking", "Explain context transition"],
 """
- `CALCULATE(<expression>, <filter1>, <filter2>, ...)` evaluates the expression after modifying the filter context. Boolean filters are shortcuts: `fact_sales[channel] = "Website"`.
- `FILTER(table, condition)` returns rows; use for complex conditions: `CALCULATE([Net Revenue], FILTER(fact_sales, fact_sales[quantity] > 1))`.
- `ALL(table or column)` removes filters; `REMOVEFILTERS(...)` (clearer, same effect); `ALLEXCEPT(table, col1, ...)` removes all filters except those columns; `ALLSELECTED` respects outside slicers.
- **% of total:** `DIVIDE([Net Revenue], CALCULATE([Net Revenue], REMOVEFILTERS(dim_product)))`.
- **Ranking:** `RANKX(ALL(dim_product[category]), [Net Revenue])`.
- **Context transition:** when CALCULATE (or a measure) is evaluated inside a row context, the current row becomes a filter. This is why a measure referenced in a calculated column works per row.""",
 "Percent of total, comparisons to a benchmark and ranking all need CALCULATE.", "Share of each category in total revenue even when a category slicer is applied.",
 "CALCULATE(<measure>, <filter>, ...)\nREMOVEFILTERS(dim_product)\nRANKX(ALL(col), [Measure])",
 [("Website Revenue = CALCULATE([Net Revenue], fact_sales[channel] = \"Website\")", "Revenue only for Website, regardless of the channel on the visual."), ("Total All Products = CALCULATE([Net Revenue], REMOVEFILTERS(dim_product))", "Grand total ignoring product filters."), ("% of Total = DIVIDE([Net Revenue], [Total All Products])", "Each row's share of the total."), ("Category Rank = RANKX(ALL(dim_product[category]), [Net Revenue], , DESC)", "1 = highest revenue category.")],
 "Create [Website Revenue] and [Website Share %] = Website Revenue / Net Revenue. What is Website's share of total?", "As the demo: DIVIDE([Website Revenue],[Net Revenue]).", "Matches the value computed below.", ["Using FILTER over whole tables when a boolean filter is enough (slower).", "ALL(fact) instead of ALL(column) removing too much.", "Not understanding that visual filters still apply unless removed."], ["Prefer boolean filter arguments.", "Use VAR for readability."],
 [("What does CALCULATE do?", "Evaluates an expression in a modified filter context.")], [("ALL vs ALLEXCEPT?", "ALL removes all filters from a table/column; ALLEXCEPT removes all except the listed columns.")], [("What is context transition?", "A row context becomes an equivalent filter context when CALCULATE is applied.")], [("How do you compute % of total?", "DIVIDE(value in context, CALCULATE(value, REMOVEFILTERS(dimension))).")],
 F + "print('Website share', round(v[v.channel=='Website'].net_revenue.sum()/v.net_revenue.sum(),4))", F + "print('Website share', round(v[v.channel=='Website'].net_revenue.sum()/v.net_revenue.sum(),4))"),

P("dax-time-intelligence", "Lesson 6: Time Intelligence (YTD, MTD, QTD, Previous Year, Running Totals)",
 "Compare periods and accumulate over time with built-in time functions.",
 ["Use TOTALYTD, TOTALMTD, TOTALQTD", "Use SAMEPERIODLASTYEAR and DATEADD", "Compute growth % and running totals", "Know the date-table requirements"],
 """
Requires a **marked date table** related to the fact date column.
- `TOTALYTD([Net Revenue], dim_date[date])`; `TOTALQTD`, `TOTALMTD`. Fiscal year end: `TOTALYTD(..., "31/03")`.
- `CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))` = previous year; `DATEADD(dim_date[date], -1, MONTH)` for previous month.
- **YoY %** = `DIVIDE([Net Revenue] - [Revenue PY], [Revenue PY])`.
- **Running total:** `CALCULATE([Net Revenue], FILTER(ALL(dim_date), dim_date[date] <= MAX(dim_date[date])))`.
- **Moving average:** `AVERAGEX(DATESINPERIOD(dim_date[date], MAX(dim_date[date]), -3, MONTH), [Net Revenue])`.
- Use `VAR` to store intermediate values.""",
 "Period comparisons are in almost every executive dashboard.", "Year-to-date revenue card with a delta vs last year.",
 "Revenue YTD = TOTALYTD([Net Revenue], dim_date[date])\nRevenue PY = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))",
 [("Revenue YTD = TOTALYTD([Net Revenue], dim_date[date])", "Cumulative revenue from 1 Jan to the last date in the current filter."), ("Revenue PY = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR(dim_date[date]))", "Same period one year earlier."), ("YoY % = DIVIDE([Net Revenue] - [Revenue PY], [Revenue PY])", "Growth versus last year."), ("Running Total = CALCULATE([Net Revenue], FILTER(ALL(dim_date), dim_date[date] <= MAX(dim_date[date])))", "All revenue up to the latest date in context.")],
 "Create a matrix with dim_date[month_name] rows showing [Net Revenue], [Revenue PY] and [YoY %] and slicer year = 2025. What is total 2025 revenue and 2025 YoY %?", "Measures as above.", "Compare with the numbers below.", ["Date table not marked or incomplete.", "Using the fact table's date column in time functions.", "Month names sorting alphabetically (set Sort by column = month_num)."], ["One date table.", "Sort month names by month number.", "Handle blanks in PY."],
 [("What does SAMEPERIODLASTYEAR need?", "A continuous marked date table.")], [("How do you compute YTD?", "TOTALYTD(measure, dates).")], [("Why can YoY be BLANK?", "No prior-year data for that period.")], [("MTD vs QTD vs YTD?", "Cumulative from the start of the month, quarter or year to the current date.")],
 F + "y25=v[v.order_date.dt.year==2025].net_revenue.sum(); y24=v[v.order_date.dt.year==2024].net_revenue.sum(); print('2025 revenue', round(y25,2)); print('2024 revenue', round(y24,2)); print('YoY %', round((y25-y24)/y24,4))",
 F + "y25=v[v.order_date.dt.year==2025].net_revenue.sum(); y24=v[v.order_date.dt.year==2024].net_revenue.sum(); print('2025 revenue', round(y25,2)); print('YoY %', round((y25-y24)/y24,4))"),

P("visualization-and-dashboard-design", "Lesson 7: Visualisation and Dashboard Design in Power BI",
 "Choose the right visual and lay out a report that answers questions quickly.",
 ["Choose chart types for tasks", "Use cards, KPIs, tables, matrices, maps, slicers", "Add drill-through, tooltips, bookmarks and conditional formatting", "Apply design principles"],
 """
| Question | Visual |
|---|---|
| Single number | Card / KPI (with target and trend) |
| Compare categories | Bar/column (sorted) |
| Trend over time | Line / area |
| Part of whole (2-5 parts) | Donut/pie (otherwise bar) |
| Exact values | Table / matrix (with conditional formatting data bars) |
| Geography | Map / filled map |
| Relationship | Scatter |
| Filter | Slicer (dropdown, tile, date range) |

**Interactivity:** cross-filtering between visuals; **drill down** hierarchies (Year > Quarter > Month); **drill-through** pages (right-click a region > go to detail page); **tooltips** (custom tooltip pages); **bookmarks** (save states, navigation buttons); **conditional formatting** (colour by rule/value); **Field parameters** let users switch the measure.
**Design:** page = one story; top-left KPIs, then trend, then breakdown; consistent colours; max ~7 visuals; titles that state the message; align to grid; accessible contrast; avoid 3D and rainbow palettes; mobile layout optional.
**Performance Analyzer** (View tab) shows which visual is slow.""",
 "A technically correct report that people cannot read does not get used.", "Executive page: 5 KPI cards, monthly trend, region bar, category donut; drill-through to a product detail page.",
 "Visual best practice: Title = insight, axis labels, units, sorted bars, one highlight colour",
 [("Insert > Card > [Net Revenue]", "KPI card."), ("Line chart: Axis = dim_date[year_month], Values = [Net Revenue]", "Trend over time."), ("Clustered bar: Axis = customer region, Values = [Net Revenue], sort descending", "Regional comparison."), ("Add slicers: dim_date[year], dim_product[category]", "Interactive filters."), ("Format > Conditional formatting > Data bars on the table", "Visual cue inside a table.")],
 "Build page 1 of the Sales dashboard with 4 KPI cards, a monthly line chart, a region bar chart, a category donut and two slicers. Which region has the highest net revenue? (Customer region from dim_customer.)", "Layout as described; read the top bar.", "Compare with the value below.", ["Too many visuals/colours.", "Pie charts with many slices.", "Unsorted bars.", "No titles or units."], ["Start with a wireframe.", "Use a theme (JSON) for consistent colours.", "Test with a colleague."],
 [("Which visual shows a trend?", "Line chart.")], [("What is drill-through?", "Navigating from a visual to a detail page filtered to the selected item.")], [("When use a bookmark?", "To save a view/filter state for navigation or toggling visuals.")], [("How do you design a dashboard?", "Define audience and questions, KPIs first, then trend, then breakdown, consistent styling, test usability.")],
 F + "c=pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv'); x=v.merge(c[['customer_id','region']],on='customer_id'); print(x.groupby('region').net_revenue.sum().round(0).sort_values(ascending=False).head(3))",
 F + "c=pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv'); x=v.merge(c[['customer_id','region']],on='customer_id'); print(x.groupby('region').net_revenue.sum().round(0).sort_values(ascending=False).head(3))"),

P("advanced-powerbi-security-refresh", "Lesson 8: Advanced Power BI (RLS, OLS, Refresh, Gateway, Performance, Deployment)",
 "Production features: securing data, refreshing it, tuning it and deploying it.",
 ["Create row-level security roles", "Explain object-level security basics", "Configure scheduled and incremental refresh; explain gateways", "Use Performance Analyzer and optimise DAX", "Describe workspaces and deployment practices"],
 """
- **Row-level security (RLS):** Modeling > Manage roles > add a DAX filter on a table, e.g. `[region] = "North"` on dim_customer, or dynamic `[manager_email] = USERPRINCIPALNAME()`. Test with *View as*. In the Service assign users/groups to the role. Applies to viewers, not workspace Admin/Member/Contributor.
- **Object-level security (OLS):** hide tables/columns from roles (set via external tools such as Tabular Editor).
- **Scheduled refresh:** Service > dataset settings > schedule (up to 8/day on Pro). **Incremental refresh:** define `RangeStart` and `RangeEnd` Date/Time parameters, filter the date column, then set the policy (e.g., store 3 years, refresh last 7 days). Requires a source that supports query folding for best results.
- **Gateway:** software that lets the Service refresh on-premises sources (standard/enterprise gateway; personal mode for single users). Keep it on a reliable machine and keep credentials current.
- **Performance:** use Performance Analyzer (View tab) to time visuals (DAX query vs display); reduce visuals per page; avoid bi-directional filters, high-cardinality columns, iterators over large tables; use variables; use measures not calculated columns; aggregate tables for very large data.
- **Deployment:** Workspaces (dev/test/prod), deployment pipelines, apps for distribution, sensitivity labels, certified datasets, version control of PBIP/TMDL files, documentation of measures.""",
 "Enterprises care about security and reliability as much as visuals.", "Regional managers see only their region via RLS on a single shared report.",
 "RLS filter on dim_customer: [region] = USERPRINCIPALNAME() lookups or fixed value\nParameters: RangeStart, RangeEnd (Date/Time)",
 [("Modeling > Manage roles > New role 'North Manager'", "Create a role."), ("Table filter on dim_customer: [region] = \"North\"", "Rows are limited to North customers."), ("Modeling > View as > North Manager", "Test the role."), ("Service > dataset > Security > add members", "Assign people to the role after publishing.")],
 "Create the role in the demo and use View as. What net revenue does a North Manager see? (revenue of customers in the North region)", "Steps as in the demo.", "Compare with the value below.", ["Forgetting to assign members in the Service.", "Testing RLS only as the owner.", "Incremental refresh without parameters named exactly RangeStart/RangeEnd."], ["Use groups for role membership.", "Document every role.", "Monitor refresh failures."],
 [("What is RLS?", "Row-level security restricting rows visible to a user.")], [("Why a gateway?", "To refresh on-premises data sources from the Service.")], [("How does incremental refresh help?", "Only recent partitions are refreshed, reducing time and load.")], [("How do you find a slow visual?", "Performance Analyzer; check DAX query time and optimise the measure or model.")],
 F + "c=pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv'); x=v.merge(c[['customer_id','region']],on='customer_id'); print(round(x[x.region=='North'].net_revenue.sum(),2))",
 F + "c=pd.read_csv(D+'../../05-POWER-BI/data/dim_customer.csv'); x=v.merge(c[['customer_id','region']],on='customer_id'); print(round(x[x.region=='North'].net_revenue.sum(),2))"),
]
