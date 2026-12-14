"""Excel practice question bank: 7 datasets x ~32 questions, each with a formula, an expected
result computed independently in pandas, an explanation and a common mistake.

Each questions_*(c, df) function receives
   c(col)  -> absolute range string for a Data-sheet column, e.g. Data!$O$2:$O$5001
   df      -> the DataFrame that is in the sheet (so formula and expected value always agree)
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from lessonlib import DATASETS

TS = pd.Timestamp
Y_END = TS("2025-12-31")


def load(name: str) -> pd.DataFrame:
    if name == "Employee":
        e = pd.read_csv(DATASETS / "employees.csv", parse_dates=["hire_date", "termination_date"])
        d = pd.read_csv(DATASETS / "departments.csv")
        e = e.merge(d, on="department_id").drop(columns=["department_id"]).rename(columns={"department_name": "department"})
        return e[["employee_id", "first_name", "last_name", "gender", "department", "location", "job_title", "manager_id", "hire_date",
                  "salary", "status", "termination_date", "performance_rating", "email"]]
    if name == "Sales":
        s = pd.read_csv(DATASETS / "sales_flat.csv", parse_dates=["order_date"])
        return s.sample(5000, random_state=21).sort_values(["order_date", "order_id"]).reset_index(drop=True)
    if name == "Customer":
        return pd.read_csv(DATASETS / "customers_profile.csv", parse_dates=["birth_date", "signup_date", "first_order", "last_order"])
    if name == "Retail":
        r = pd.read_csv(DATASETS / "retail_store_daily.csv", parse_dates=["date"])
        r = r[r.store.str[:3].isin(["S01", "S02", "S03", "S04"])].reset_index(drop=True)
        r["month_num"] = r.date.dt.month
        return r
    if name == "HR":
        return pd.read_csv(DATASETS / "hr_attrition.csv", parse_dates=["hire_date"])
    if name == "Financial":
        return pd.read_csv(DATASETS / "financial_monthly.csv", parse_dates=["month"])
    if name == "Ecommerce":
        e = pd.read_csv(DATASETS / "ecommerce_sessions.csv", parse_dates=["session_date"])
        return e.sample(5000, random_state=5).sort_values("session_date").reset_index(drop=True)
    raise KeyError(name)


class Bank:
    def __init__(self):
        self.items = []

    def add(self, level, q, f, e, why, mist, v=True):
        self.items.append(dict(level=level, q=q, f=f, e=e, why=why, mist=mist, v=v))


def _row_of(df, col, value):
    return int(df.index[df[col] == value][0]) + 2


# --------------------------------------------------------------------------- SALES
def questions_sales(c, df):
    b = Bank(); A = b.add
    rev, prof, qty, reg, cat, ch, dt, disc, up = (c(x) for x in ("revenue", "profit", "quantity", "region", "category", "channel", "order_date", "discount_pct", "unit_price"))
    A("Beginner", "What is the total revenue?", f"=SUM({rev})", df.revenue.sum(), "SUM adds every number in the revenue column.", "Selecting the header cell too, or including a total row so numbers are counted twice.")
    A("Beginner", "How many sales lines (rows) are there?", f"=COUNTA({c('order_id')})", len(df), "COUNTA counts non-empty cells; the range starts at row 2 so the header is excluded.", "Using COUNT on a text column returns 0 because COUNT only counts numbers.")
    A("Beginner", "What is the average revenue per sales line?", f"=AVERAGE({rev})", df.revenue.mean(), "AVERAGE = SUM / COUNT of numeric cells.", "Confusing 'per line' with 'per order' (one order has several lines).")
    A("Beginner", "What is the largest single-line revenue?", f"=MAX({rev})", df.revenue.max(), "MAX returns the largest number.", "Reading the answer off a sorted column but forgetting to un-sort afterwards.")
    A("Beginner", "What is the smallest quantity sold on any line?", f"=MIN({qty})", df.quantity.min(), "MIN returns the smallest number.", "None - but check the result is plausible (quantity should be >= 1).")
    A("Beginner", "What is the total profit?", f"=SUM({prof})", df.profit.sum(), "SUM of the profit column (profit = revenue - cost, already in the data).", "Recalculating profit from revenue minus total cost and double counting returns.")
    A("Beginner", "How much revenue came from the North region?", f'=SUMIF({reg},"North",{rev})', df[df.region == "North"].revenue.sum(), "SUMIF(range, criteria, sum_range) adds revenue only where region = North.", "Mixing up the argument order (criteria range first, sum range last).")
    A("Beginner", "How many sales lines are in the Electronics category?", f'=COUNTIF({cat},"Electronics")', (df.category == "Electronics").sum(), "COUNTIF counts the rows that match a condition.", "Typing 'electronics ' with a trailing space; text criteria are not case sensitive but spaces matter.")
    A("Beginner", "How many total units were sold?", f"=SUM({qty})", df.quantity.sum(), "Units = sum of quantity, not the number of rows.", "Using COUNT (which gives rows) instead of SUM.")
    A("Beginner", "What is the overall profit margin (profit / revenue)?", f"=SUM({prof})/SUM({rev})", df.profit.sum() / df.revenue.sum(), "Margin is a ratio of totals. Format the cell as %.", "Averaging row-level margins, which gives a different (wrong) number because rows have different sizes.")
    A("Intermediate", "Revenue from West-region Electronics lines?", f'=SUMIFS({rev},{reg},"West",{cat},"Electronics")', df[(df.region == "West") & (df.category == "Electronics")].revenue.sum(), "SUMIFS puts the sum range first, then pairs of (range, criteria) that must ALL be true.", "Using SUMIF with two conditions - it only supports one.")
    A("Intermediate", "How many lines have a discount of 15% or more?", f'=COUNTIF({disc},">=15")', (df.discount_pct >= 15).sum(), "Operators go inside quotes: \">=15\".", "Writing >=15 without quotes causes an error.")
    A("Intermediate", "Average revenue of Website-channel lines?", f'=AVERAGEIF({ch},"Website",{rev})', df[df.channel == "Website"].revenue.mean(), "AVERAGEIF averages only matching rows.", "Using AVERAGE on a filtered range - AVERAGE ignores filters; use SUBTOTAL if you filter.")
    A("Intermediate", "Total revenue in calendar year 2025?", f"=SUMPRODUCT((YEAR({dt})=2025)*{rev})", df[df.order_date.dt.year == 2025].revenue.sum(), "YEAR() turns each date into its year; the TRUE/FALSE test becomes 1/0 and multiplies revenue.", "SUMIF cannot apply YEAR() to a range; use SUMPRODUCT or helper column.")
    A("Intermediate", "Revenue in Q4 2025 (1 Oct - 31 Dec 2025)?", f'=SUMIFS({rev},{dt},">="&DATE(2025,10,1),{dt},"<"&DATE(2026,1,1))', df[(df.order_date >= "2025-10-01") & (df.order_date < "2026-01-01")].revenue.sum(), "Join the operator and the DATE() with &. Use < next-day to include the whole last day.", "Typing dates as text like \"10/1/2025\", which depends on regional settings.")
    A("Intermediate", "How many lines made a loss (profit < 0)?", f'=COUNTIF({prof},"<0")', (df.profit < 0).sum(), "Loss-making lines are those with negative profit.", "Quoting only the number: COUNTIF(range, <0) errors.")
    A("Intermediate", "Electronics share of total revenue (%)?", f'=SUMIF({cat},"Electronics",{rev})/SUM({rev})', df[df.category == "Electronics"].revenue.sum() / df.revenue.sum(), "Part divided by whole.", "Forgetting to format as % so 0.62 looks like 0.")
    A("Intermediate", "How many lines mention 'Shirt' in the product name?", f'=COUNTIF({c("product_name")},"*Shirt*")', df.product_name.str.contains("Shirt").sum(), "* is a wildcard for any characters.", "Using exact match without wildcards returns 0.")
    A("Intermediate", "Revenue handled by lines with 'Online (no rep)' as sales rep?", f'=SUMIF({c("sales_rep")},"Online (no rep)",{rev})', df[df.sales_rep == "Online (no rep)"].revenue.sum(), "Parentheses are fine inside quoted text criteria.", "Treating ( ) as wildcards - only * ? ~ are special.")
    A("Intermediate", "Revenue-weighted average discount %?", f"=SUMPRODUCT({disc},{rev})/SUM({rev})", (df.discount_pct * df.revenue).sum() / df.revenue.sum(), "Weights each discount by how much revenue it applies to.", "A simple AVERAGE of discount_pct treats a Rs.100 line the same as a Rs.40,000 line.")
    A("Intermediate", "What is the 3rd largest line revenue?", f"=LARGE({rev},3)", df.revenue.nlargest(3).iloc[-1], "LARGE(range, k) returns the k-th largest.", "Using MAX and assuming no ties.")
    A("Advanced", "Total revenue of the 5 biggest lines?", f"=SUMPRODUCT(LARGE({rev},{{1,2,3,4,5}}))", df.revenue.nlargest(5).sum(), "The array constant {1,2,3,4,5} asks LARGE for five values at once; SUMPRODUCT adds them.", "Typing {1;2;3;4;5} (semicolons) works too, but mixing separators for your region may error.")
    A("Advanced", "Median line revenue?", f"=MEDIAN({rev})", df.revenue.median(), "Median is the middle value; robust to very large lines.", "Reporting the mean for skewed data like revenue.")
    A("Advanced", "Sample standard deviation of line revenue?", f"=STDEV.S({rev})", df.revenue.std(), "STDEV.S for a sample (n-1); STDEV.P for a whole population.", "Using STDEV.P by accident.")
    A("Advanced", "How many distinct categories exist?", f"=SUMPRODUCT(1/COUNTIF({cat},{cat}))", df.category.nunique(), "Each value contributes 1/(its frequency); together they sum to the number of distinct values.", "Blank cells in the range cause #DIV/0!; also this is slow on very large data (use UNIQUE in 365).")
    A("Advanced", "How many distinct orders are there?", f"=SUMPRODUCT(1/COUNTIF({c('order_id')},{c('order_id')}))", df.order_id.nunique(), "An order has several lines, so count unique order_id.", "COUNTA of order_id counts lines, not orders.")
    A("Advanced", "Revenue in December 2025 using EOMONTH?", f'=SUMIFS({rev},{dt},">="&DATE(2025,12,1),{dt},"<="&EOMONTH(DATE(2025,12,1),0))', df[(df.order_date >= "2025-12-01") & (df.order_date <= "2025-12-31")].revenue.sum(), "EOMONTH(date,0) gives the last day of that month.", "Hard-coding 30 or 31 days.")
    A("Advanced", "How many lines have revenue above the overall average?", f'=COUNTIF({rev},">"&AVERAGE({rev}))', (df.revenue > df.revenue.mean()).sum(), "Concatenate the operator with a calculated value.", "Writing \">AVERAGE(range)\" inside quotes; it is read as text.")
    A("Advanced", "90th percentile of line revenue?", f"=PERCENTILE.INC({rev},0.9)", float(np.percentile(df.revenue, 90)), "90% of lines are at or below this value.", "Typing 90 instead of 0.9.")
    A("Advanced", "Correlation between unit price and revenue?", f"=CORREL({up},{rev})", float(df.unit_price.corr(df.revenue)), "Between -1 and +1; positive means they rise together.", "Interpreting correlation as causation.")
    oid = int(df.order_id.iloc[9]); first_rev = float(df[df.order_id == oid].revenue.iloc[0])
    A("Advanced", f"Using INDEX+MATCH, what is the revenue of the first line of order {oid}?", f"=INDEX({rev},MATCH({oid},{c('order_id')},0))", first_rev, "MATCH finds the position of the first match (0 = exact); INDEX returns the value at that position.", "Leaving out the 0 so MATCH assumes sorted data and may give wrong results.")
    top_reg = df.groupby("region").revenue.sum().idxmax()
    A("Advanced", "Which region has the highest total revenue? (array formula)", f"=INDEX({reg},MATCH(MAX(SUMIF({reg},{reg},{rev})),SUMIF({reg},{reg},{rev}),0))", top_reg, "SUMIF with a range as criteria returns one total per row; MAX finds the biggest; MATCH locates it. Press Ctrl+Shift+Enter in Excel 2019 or older.", "Forgetting to array-enter in older Excel gives the wrong region.")
    return b.items


# --------------------------------------------------------------------------- EMPLOYEE
def questions_employee(c, df):
    b = Bank(); A = b.add
    sal, st, dep, gen, hd, td = (c(x) for x in ("salary", "status", "department", "gender", "hire_date", "termination_date"))
    A("Beginner", "What is the total monthly salary bill?", f"=SUM({sal})", df.salary.sum(), "Add all salaries.", "Including employees who have left when the question is about current cost.")
    A("Beginner", "How many employees are in the data?", f"=COUNTA({c('employee_id')})", len(df), "Count non-empty employee IDs.", "Counting names with COUNT (numbers only).")
    A("Beginner", "What is the average salary?", f"=AVERAGE({sal})", df.salary.mean(), "Mean of salary.", "Applying AVERAGE on a column containing text like 'N/A'.")
    A("Beginner", "Highest salary?", f"=MAX({sal})", df.salary.max(), "MAX.", "-")
    A("Beginner", "Lowest salary?", f"=MIN({sal})", df.salary.min(), "MIN.", "-")
    A("Beginner", "How many employees are Active?", f'=COUNTIF({st},"Active")', (df.status == "Active").sum(), "COUNTIF on status.", "Counting 'Active' with a typo such as 'Actve'.")
    A("Beginner", "How many female employees?", f'=COUNTIF({gen},"Female")', (df.gender == "Female").sum(), "COUNTIF on gender.", "-")
    A("Beginner", "How many employees work in Sales?", f'=COUNTIF({dep},"Sales")', (df.department == "Sales").sum(), "COUNTIF on department.", "-")
    A("Beginner", "Total salary of the Engineering department?", f'=SUMIF({dep},"Engineering",{sal})', df[df.department == "Engineering"].salary.sum(), "SUMIF by department.", "-")
    A("Beginner", "How many employees have NO termination date (blank)?", f"=COUNTBLANK({td})", df.termination_date.isna().sum(), "COUNTBLANK counts empty cells; equals the Active headcount.", "Cells containing a space look blank but are not counted.")
    A("Intermediate", "Average salary in Data & Analytics?", f'=AVERAGEIF({dep},"Data & Analytics",{sal})', df[df.department == "Data & Analytics"].salary.mean(), "AVERAGEIF.", "-")
    A("Intermediate", "Active female employees in Engineering?", f'=COUNTIFS({st},"Active",{gen},"Female",{dep},"Engineering")', ((df.status == "Active") & (df.gender == "Female") & (df.department == "Engineering")).sum(), "COUNTIFS needs all conditions true.", "Using COUNTIF with several conditions.")
    eid = int(df.employee_id.iloc[149]); c_sal = list(df.columns).index("salary") + 1; lastcol = chr(64 + len(df.columns))
    A("Intermediate", f"Use VLOOKUP to get the salary of employee {eid}.", f"=VLOOKUP({eid},Data!$A$2:${lastcol}${len(df) + 1},{c_sal},FALSE)", float(df[df.employee_id == eid].salary.iloc[0]), f"Lookup value, table (first column must be the ID), column number {c_sal}, FALSE = exact match.", "Omitting FALSE: approximate match can return another employee's salary.")
    A("Intermediate", "First name of the highest-paid employee (INDEX+MATCH)?", f"=INDEX({c('first_name')},MATCH(MAX({sal}),{sal},0))", df.loc[df.salary.idxmax(), "first_name"], "MATCH finds the row of the maximum; INDEX returns that row's first name.", "Using VLOOKUP, which cannot look left of the lookup column.")
    A("Intermediate", "How many employees were hired in 2022?", f'=COUNTIFS({hd},">="&DATE(2022,1,1),{hd},"<="&DATE(2022,12,31))', ((df.hire_date >= "2022-01-01") & (df.hire_date <= "2022-12-31")).sum(), "A date range needs two conditions on the same column.", "Using YEAR() directly in COUNTIFS (not allowed).")
    A("Intermediate", "How many employees earn more than 100,000?", f'=COUNTIF({sal},">100000")', (df.salary > 100000).sum(), "Operator in quotes.", "-")
    A("Intermediate", "Total salary of employees with performance rating 4 or 5?", f'=SUMIFS({sal},{c("performance_rating")},">=4")', df[df.performance_rating >= 4].salary.sum(), "SUMIFS with >= operator.", "-")
    A("Intermediate", "How many job titles start with 'Senior'?", f'=COUNTIF({c("job_title")},"Senior*")', df.job_title.str.startswith("Senior").sum(), "Wildcard at the end.", "-")
    A("Intermediate", "Average salary gap: Male minus Female?", f'=AVERAGEIF({gen},"Male",{sal})-AVERAGEIF({gen},"Female",{sal})', df[df.gender == "Male"].salary.mean() - df[df.gender == "Female"].salary.mean(), "Subtract two conditional averages. A raw gap does not control for role or seniority.", "Concluding discrimination from an uncontrolled average gap.")
    A("Intermediate", "Attrition rate (Left / total)?", f'=COUNTIF({st},"Left")/COUNTA({c("employee_id")})', (df.status == "Left").mean(), "Part / whole.", "Dividing by Active instead of total.")
    A("Advanced", "Average tenure in years of ACTIVE employees as of 31-Dec-2025?", f'=SUMPRODUCT(({st}="Active")*(DATE(2025,12,31)-{hd}))/365.25/COUNTIF({st},"Active")', ((Y_END - df[df.status == "Active"].hire_date).dt.days / 365.25).mean(), "Days since hire for Active rows, summed, divided by 365.25 and by the headcount.", "Using TODAY() makes the answer change every day; fix the as-of date.")
    A("Advanced", "Median salary in Sales (array formula)?", f'=MEDIAN(IF({dep}="Sales",{sal}))', df[df.department == "Sales"].salary.median(), "IF returns salaries only for Sales; MEDIAN ignores FALSE. Array-enter (Ctrl+Shift+Enter) in older Excel.", "Forgetting array entry.")
    A("Advanced", "Number of direct reports of employee 1?", f"=COUNTIF({c('manager_id')},1)", (df.manager_id == 1).sum(), "Count how many rows list employee 1 as manager.", "-")
    A("Advanced", "75th percentile salary?", f"=PERCENTILE.INC({sal},0.75)", float(np.percentile(df.salary, 75)), "Third quartile.", "-")
    A("Advanced", "Sum of the three highest salaries?", f"=SUMPRODUCT(LARGE({sal},{{1,2,3}}))", df.salary.nlargest(3).sum(), "LARGE with array constant.", "-")
    A("Advanced", "How many employees were hired in the 24 months before 31-Dec-2025 (use EDATE)?", f'=COUNTIF({hd},">="&EDATE(DATE(2025,12,31),-24))', (df.hire_date >= TS("2023-12-31")).sum(), "EDATE(date,-24) moves back exactly 24 months.", "Subtracting 730 days (ignores leap years/month lengths).")
    A("Advanced", "Average tenure (years) of employees who LEFT?", f'=SUMPRODUCT(({st}="Left")*({td}-{hd}))/365.25/COUNTIF({st},"Left")', ((df[df.status == "Left"].termination_date - df[df.status == "Left"].hire_date).dt.days / 365.25).mean(), "Termination minus hire for Left rows only.", "Blank termination dates are treated as 0 for Active rows, so multiply by the Left flag.")
    A("Advanced", f"What is the salary rank (1 = highest) of employee {eid}?", f"=RANK(VLOOKUP({eid},Data!$A$2:${lastcol}${len(df) + 1},{c_sal},FALSE),{sal},0)", int((df.salary > df[df.employee_id == eid].salary.iloc[0]).sum() + 1), "RANK of a value within the column; 0 = descending.", "Duplicate salaries share a rank.")
    A("Beginner", "What is the median salary of all employees?", f"=MEDIAN({sal})", df.salary.median(), "MEDIAN returns the middle value.", "Using AVERAGE for skewed salaries.")
    A("Beginner", "How many employees have a performance rating of 5?", f"=COUNTIF({c('performance_rating')},5)", (df.performance_rating == 5).sum(), "COUNTIF on a number.", "-")
    A("Advanced", "Number of employees paid above the average AND rated 5?", f'=COUNTIFS({sal},">"&AVERAGE({sal}),{c("performance_rating")},5)', ((df.salary > df.salary.mean()) & (df.performance_rating == 5)).sum(), "Mix of calculated and fixed criteria.", "-")
    return b.items


# --------------------------------------------------------------------------- CUSTOMER
def questions_customer(c, df):
    b = Bank(); A = b.add
    sp, orders, seg, reg, ac, city, gen = (c(x) for x in ("total_spend", "total_orders", "segment", "region", "acquisition_channel", "city", "gender"))
    A("Beginner", "How many customers are in the file?", f"=COUNTA({c('customer_id')})", len(df), "COUNTA of IDs.", "-")
    A("Beginner", "Total spend of all customers?", f"=SUM({sp})", df.total_spend.sum(), "SUM.", "-")
    A("Beginner", "Average spend per customer?", f"=AVERAGE({sp})", df.total_spend.mean(), "Includes customers with zero orders.", "Not realising zero-spend customers pull the average down.")
    A("Beginner", "Highest spend by a single customer?", f"=MAX({sp})", df.total_spend.max(), "MAX.", "-")
    A("Beginner", "How many Premium customers?", f'=COUNTIF({seg},"Premium")', (df.segment == "Premium").sum(), "COUNTIF.", "-")
    A("Beginner", "How many customers are in the South region?", f'=COUNTIF({reg},"South")', (df.region == "South").sum(), "COUNTIF.", "-")
    A("Beginner", "How many customers have never ordered?", f'=COUNTIF({orders},0)', (df.total_orders == 0).sum(), "Count rows where total_orders = 0.", "-")
    A("Beginner", "Total orders placed by all customers?", f"=SUM({orders})", df.total_orders.sum(), "SUM.", "-")
    A("Beginner", "Total loyalty points issued?", f"=SUM({c('loyalty_points')})", df.loyalty_points.sum(), "SUM.", "-")
    A("Beginner", "Oldest customer's age?", f"=MAX({c('age')})", df.age.max(), "MAX.", "Blank birth dates give blank age; they are ignored by MAX.")
    A("Intermediate", "Total spend of Premium customers?", f'=SUMIF({seg},"Premium",{sp})', df[df.segment == "Premium"].total_spend.sum(), "SUMIF.", "-")
    A("Intermediate", "Average spend of customers who ordered at least once?", f'=AVERAGEIF({orders},">0",{sp})', df[df.total_orders > 0].total_spend.mean(), "AVERAGEIF with >0.", "Averaging all customers mixes in non-buyers.")
    A("Intermediate", "Repeat customers (2+ orders)?", f'=COUNTIF({orders},">=2")', (df.total_orders >= 2).sum(), "COUNTIF >=2.", "Counting orders instead of customers.")
    A("Intermediate", "Repeat-customer rate among buyers?", f'=COUNTIF({orders},">=2")/COUNTIF({orders},">=1")', (df.total_orders >= 2).sum() / (df.total_orders >= 1).sum(), "Repeat / buyers.", "Dividing by all customers (including non-buyers).")
    A("Intermediate", "Female customers from Mumbai?", f'=COUNTIFS({gen},"Female",{city},"Mumbai")', ((df.gender == "Female") & (df.city == "Mumbai")).sum(), "COUNTIFS.", "-")
    A("Intermediate", "Total spend of customers acquired via Referral?", f'=SUMIF({ac},"Referral",{sp})', df[df.acquisition_channel == "Referral"].total_spend.sum(), "SUMIF.", "-")
    A("Intermediate", "Average age of customers (ignoring blanks)?", f"=AVERAGE({c('age')})", df.age.mean(), "AVERAGE ignores blank cells.", "Replacing blanks with 0 would drag the average down.")
    A("Intermediate", "How many customers joined in 2024?", f'=COUNTIFS({c("signup_date")},">="&DATE(2024,1,1),{c("signup_date")},"<="&DATE(2024,12,31))', ((df.signup_date >= "2024-01-01") & (df.signup_date <= "2024-12-31")).sum(), "Date range COUNTIFS.", "-")
    A("Intermediate", "How many customers have missing birth_date?", f"=COUNTBLANK({c('birth_date')})", df.birth_date.isna().sum(), "COUNTBLANK.", "-")
    A("Intermediate", "Customers with spend above 10,000?", f'=COUNTIF({sp},">10000")', (df.total_spend > 10000).sum(), "COUNTIF.", "-")
    A("Advanced", "Spend share of the top 10% of customers (by spend)?", f"=SUMIF({sp},\">=\"&PERCENTILE.INC({sp},0.9))/SUM({sp})", df[df.total_spend >= np.percentile(df.total_spend, 90)].total_spend.sum() / df.total_spend.sum(), "Find the 90th percentile spend, sum everyone at/above it, divide by total.", "Sorting and eyeballing the top 200 instead of using a threshold.")
    A("Advanced", "Average days between first and last order for repeat customers (use array)?", f'=SUMPRODUCT(({orders}>=2)*({c("last_order")}-{c("first_order")}))/COUNTIF({orders},">=2")', float(((df.last_order - df.first_order).dt.days[df.total_orders >= 2]).mean()), "Multiply the date difference by a 1/0 flag for repeat customers.", "Rows with blank dates need the flag to avoid errors; here blanks only occur for non-buyers.")
    A("Advanced", "Which segment has the highest average spend? (array)", f'=INDEX(Lists!$A$2:$A$4,MATCH(MAX(AVERAGEIF({seg},Lists!$A$2:$A$4,{sp})),AVERAGEIF({seg},Lists!$A$2:$A$4,{sp}),0))', df.groupby("segment").total_spend.mean().idxmax(), "Lists!A2:A4 holds the three segment names; AVERAGEIF returns one average per segment.", "Missing the Lists sheet reference.")
    A("Advanced", "Coefficient of variation of spend (std / mean)?", f"=STDEV.S({sp})/AVERAGE({sp})", df.total_spend.std() / df.total_spend.mean(), "Relative spread; > 1 means very skewed spend.", "-")
    A("Advanced", "Correlation between total_orders and total_spend?", f"=CORREL({orders},{sp})", float(df.total_orders.corr(df.total_spend)), "Strong positive expected.", "-")
    A("Advanced", "Customers aged 30-39 (inclusive)?", f'=COUNTIFS({c("age")},">=30",{c("age")},"<=39")', ((df.age >= 30) & (df.age <= 39)).sum(), "Two conditions on one column.", "-")
    A("Advanced", "Total spend of North + South customers (two SUMIFs added)?", f'=SUMIF({reg},"North",{sp})+SUMIF({reg},"South",{sp})', df[df.region.isin(["North", "South"])].total_spend.sum(), "OR logic = add SUMIFs.", "Using a single SUMIFS with both criteria returns 0 (a row cannot be both).")
    A("Advanced", "Median spend among buyers only (array)?", f"=MEDIAN(IF({orders}>0,{sp}))", df[df.total_orders > 0].total_spend.median(), "IF filters buyers; MEDIAN ignores FALSE.", "-")
    A("Advanced", "Customers who signed up but whose last_order is before 2025-07-01 (lapsed buyers)?", f'=COUNTIFS({orders},">0",{c("last_order")},"<"&DATE(2025,7,1))', ((df.total_orders > 0) & (df.last_order < "2025-07-01")).sum(), "Buyers whose last purchase is old.", "Counting non-buyers (blank last_order).")
    A("Advanced", "Average loyalty points per Premium customer?", f'=AVERAGEIF({seg},"Premium",{c("loyalty_points")})', df[df.segment == "Premium"].loyalty_points.mean(), "AVERAGEIF.", "-")
    A("Advanced", "Total spend share of the Premium segment (%)?", f'=SUMIF({seg},"Premium",{sp})/SUM({sp})', df[df.segment == "Premium"].total_spend.sum() / df.total_spend.sum(), "Part/whole.", "-")
    return b.items


# --------------------------------------------------------------------------- RETAIL
def questions_retail(c, df):
    b = Bank(); A = b.add
    rev, cg, un, ft, store, cat, dow, dt = (c(x) for x in ("revenue", "cogs", "units_sold", "footfall", "store", "category", "day_of_week", "date"))
    s1 = df.store.iloc[0]
    A("Beginner", "Total revenue across all stores and categories?", f"=SUM({rev})", df.revenue.sum(), "SUM.", "-")
    A("Beginner", "Total units sold?", f"=SUM({un})", df.units_sold.sum(), "SUM.", "-")
    A("Beginner", "Total cost of goods sold?", f"=SUM({cg})", df.cogs.sum(), "SUM.", "-")
    A("Beginner", "Total gross profit (revenue - COGS)?", f"=SUM({rev})-SUM({cg})", df.revenue.sum() - df.cogs.sum(), "Subtract totals.", "-")
    A("Beginner", "Gross margin %?", f"=(SUM({rev})-SUM({cg}))/SUM({rev})", (df.revenue.sum() - df.cogs.sum()) / df.revenue.sum(), "Gross profit / revenue.", "-")
    A("Beginner", "How many rows are there?", f"=COUNTA({store})", len(df), "COUNTA.", "-")
    A("Beginner", "Revenue of the Electronics category?", f'=SUMIF({cat},"Electronics",{rev})', df[df.category == "Electronics"].revenue.sum(), "SUMIF.", "-")
    A("Beginner", f"Revenue of store '{s1}'?", f'=SUMIF({store},"{s1}",{rev})', df[df.store == s1].revenue.sum(), "SUMIF by store.", "-")
    A("Beginner", "Highest daily category revenue in any row?", f"=MAX({rev})", df.revenue.max(), "MAX.", "-")
    A("Beginner", "Revenue on Saturdays?", f'=SUMIF({dow},"Saturday",{rev})', df[df.day_of_week == "Saturday"].revenue.sum(), "SUMIF by day name.", "-")
    A("Intermediate", "Weekend revenue (Saturday + Sunday)?", f'=SUMIF({dow},"Saturday",{rev})+SUMIF({dow},"Sunday",{rev})', df[df.day_of_week.isin(["Saturday", "Sunday"])].revenue.sum(), "OR logic by adding SUMIFs.", "-")
    A("Intermediate", "Gross margin % of the Apparel category?", f'=(SUMIF({cat},"Apparel",{rev})-SUMIF({cat},"Apparel",{cg}))/SUMIF({cat},"Apparel",{rev})', (df[df.category == "Apparel"].revenue.sum() - df[df.category == "Apparel"].cogs.sum()) / df[df.category == "Apparel"].revenue.sum(), "Margin per category from conditional sums.", "Averaging daily margins.")
    A("Intermediate", "Revenue in March 2025?", f'=SUMIFS({rev},{dt},">="&DATE(2025,3,1),{dt},"<="&EOMONTH(DATE(2025,3,1),0))', df[(df.date >= "2025-03-01") & (df.date <= "2025-03-31")].revenue.sum(), "EOMONTH for month end.", "-")
    A("Intermediate", "Average footfall per store-day (footfall repeats on 5 category rows; use Grocery rows only)?", f'=AVERAGEIFS({ft},{cat},"Grocery")', df[df.category == "Grocery"].footfall.mean(), "Footfall is stored once per category row; filtering one category counts each store-day once.", "Averaging all rows weights nothing wrongly here but SUMming footfall multiplies visitors by 5.")
    A("Intermediate", "Total visitors (footfall counted once per store-day)?", f'=SUMIFS({ft},{cat},"Grocery")', df[df.category == "Grocery"].footfall.sum(), "Same trick with SUMIFS.", "Plain SUM overstates visitors 5x.")
    A("Intermediate", "Revenue per visitor (all revenue / total visitors)?", f'=SUM({rev})/SUMIFS({ft},{cat},"Grocery")', df.revenue.sum() / df[df.category == "Grocery"].footfall.sum(), "Ratio of two totals; denominator needs the de-duplicated footfall.", "-")
    A("Intermediate", "Electronics revenue on weekdays only (Mon-Fri)?", f'=SUMIFS({rev},{cat},"Electronics",{dow},"<>Saturday",{dow},"<>Sunday")', df[(df.category == "Electronics") & (~df.day_of_week.isin(["Saturday", "Sunday"]))].revenue.sum(), "<> means not equal.", "-")
    A("Intermediate", "Number of rows with zero units sold?", f"=COUNTIF({un},0)", (df.units_sold == 0).sum(), "COUNTIF.", "-")
    A("Intermediate", "Average units per row for Grocery?", f'=AVERAGEIF({cat},"Grocery",{un})', df[df.category == "Grocery"].units_sold.mean(), "AVERAGEIF.", "-")
    A("Intermediate", "Average revenue per unit (ARPU-like)?", f"=SUM({rev})/SUM({un})", df.revenue.sum() / df.units_sold.sum(), "Total revenue / total units.", "-")
    A("Beginner", "Revenue of the Beauty category?", f'=SUMIF({cat},"Beauty",{rev})', df[df.category == "Beauty"].revenue.sum(), "SUMIF.", "-")
    A("Beginner", "Average units sold per row?", f"=AVERAGE({un})", df.units_sold.mean(), "AVERAGE.", "-")
    A("Advanced", "Which store has the highest revenue? (array)", f"=INDEX({store},MATCH(MAX(SUMIF({store},{store},{rev})),SUMIF({store},{store},{rev}),0))", df.groupby("store").revenue.sum().idxmax(), "Max of per-store totals.", "-")
    A("Advanced", "Which category has the best gross margin %? (use Lists, array)", f'=INDEX(Lists!$A$2:$A$6,MATCH(MAX((SUMIF({cat},Lists!$A$2:$A$6,{rev})-SUMIF({cat},Lists!$A$2:$A$6,{cg}))/SUMIF({cat},Lists!$A$2:$A$6,{rev})),(SUMIF({cat},Lists!$A$2:$A$6,{rev})-SUMIF({cat},Lists!$A$2:$A$6,{cg}))/SUMIF({cat},Lists!$A$2:$A$6,{rev}),0))', (lambda g: ((g.revenue - g.cogs) / g.revenue).idxmax())(df.groupby("category")[["revenue", "cogs"]].sum()), "Lists!A2:A6 has category names; compute margin for all five at once.", "-")
    A("Advanced", "Weekend uplift: average weekend revenue per row vs weekday (ratio)?", f'=(SUMIF({dow},"Saturday",{rev})+SUMIF({dow},"Sunday",{rev}))/(COUNTIF({dow},"Saturday")+COUNTIF({dow},"Sunday"))/((SUM({rev})-SUMIF({dow},"Saturday",{rev})-SUMIF({dow},"Sunday",{rev}))/(COUNTA({dow})-COUNTIF({dow},"Saturday")-COUNTIF({dow},"Sunday")))', (lambda w, k: w.revenue.mean() / k.revenue.mean())(df[df.day_of_week.isin(["Saturday", "Sunday"])], df[~df.day_of_week.isin(["Saturday", "Sunday"])]), "Average per row weekend / average per row weekday; >1 means weekends are busier.", "Comparing totals (2 weekend days vs 5 weekdays) instead of per-row averages.")
    A("Advanced", "Conversion proxy: units sold per visitor for Grocery?", f'=SUMIF({cat},"Grocery",{un})/SUMIFS({ft},{cat},"Grocery")', df[df.category == "Grocery"].units_sold.sum() / df[df.category == "Grocery"].footfall.sum(), "Units / visitors.", "-")
    A("Advanced", "Standard deviation of daily Grocery revenue?", f"=STDEV.S(IF({cat}=\"Grocery\",{rev}))", df[df.category == "Grocery"].revenue.std(), "Array formula limited to Grocery.", "-")
    A("Advanced", "Total COGS as % of revenue for store S01 (starts with 'S01')?", f'=SUMIF({store},"S01*",{cg})/SUMIF({store},"S01*",{rev})', df[df.store.str.startswith("S01")].cogs.sum() / df[df.store.str.startswith("S01")].revenue.sum(), "Wildcard to match store code.", "-")
    A("Advanced", "Highest single-day footfall?", f"=MAX({ft})", df.footfall.max(), "MAX.", "-")
    A("Advanced", "Revenue in the busiest month (array: compare 12 months)?", f"=MAX(SUMIF({c('month_num')},{{1,2,3,4,5,6,7,8,9,10,11,12}},{rev}))", df.groupby(df.date.dt.month).revenue.sum().max(), "Needs helper column month_num (provided in the workbook: =MONTH(date)).", "-")
    return b.items


# --------------------------------------------------------------------------- HR
def questions_hr(c, df):
    b = Bank(); A = b.add
    at, ot, dep, inc, ten, gen, sat, age = (c(x) for x in ("attrition", "overtime", "department", "monthly_income", "years_at_company", "gender", "job_satisfaction", "age"))
    A("Beginner", "How many employees are in the dataset?", f"=COUNTA({c('employee_id')})", len(df), "COUNTA.", "-")
    A("Beginner", "How many employees left (attrition = Yes)?", f'=COUNTIF({at},"Yes")', (df.attrition == "Yes").sum(), "COUNTIF.", "-")
    A("Beginner", "Attrition rate?", f'=COUNTIF({at},"Yes")/COUNTA({at})', (df.attrition == "Yes").mean(), "Left / total.", "-")
    A("Beginner", "Average monthly income?", f"=AVERAGE({inc})", df.monthly_income.mean(), "AVERAGE.", "-")
    A("Beginner", "Average age?", f"=AVERAGE({age})", df.age.mean(), "AVERAGE.", "-")
    A("Beginner", "Maximum years at company?", f"=MAX({ten})", df.years_at_company.max(), "MAX.", "-")
    A("Beginner", "How many employees work overtime?", f'=COUNTIF({ot},"Yes")', (df.overtime == "Yes").sum(), "COUNTIF.", "-")
    A("Beginner", "Female employees?", f'=COUNTIF({gen},"Female")', (df.gender == "Female").sum(), "COUNTIF.", "-")
    A("Beginner", "Employees in the Sales department?", f'=COUNTIF({dep},"Sales")', (df.department == "Sales").sum(), "COUNTIF.", "-")
    A("Beginner", "Median monthly income?", f"=MEDIAN({inc})", df.monthly_income.median(), "MEDIAN.", "-")
    A("Intermediate", "Attrition rate among overtime workers?", f'=COUNTIFS({ot},"Yes",{at},"Yes")/COUNTIF({ot},"Yes")', ((df.overtime == "Yes") & (df.attrition == "Yes")).sum() / (df.overtime == "Yes").sum(), "Leavers within the overtime group / group size.", "Dividing by total employees.")
    A("Intermediate", "Attrition rate among NON-overtime workers?", f'=COUNTIFS({ot},"No",{at},"Yes")/COUNTIF({ot},"No")', ((df.overtime == "No") & (df.attrition == "Yes")).sum() / (df.overtime == "No").sum(), "Compare with the previous answer: overtime is a risk indicator.", "Concluding overtime *causes* attrition without further analysis.")
    A("Intermediate", "Attrition rate in the Sales department?", f'=COUNTIFS({dep},"Sales",{at},"Yes")/COUNTIF({dep},"Sales")', ((df.department == "Sales") & (df.attrition == "Yes")).sum() / (df.department == "Sales").sum(), "Department-level rate.", "-")
    A("Intermediate", "Average income of employees who left?", f'=AVERAGEIF({at},"Yes",{inc})', df[df.attrition == "Yes"].monthly_income.mean(), "AVERAGEIF.", "-")
    A("Intermediate", "Average income of employees who stayed?", f'=AVERAGEIF({at},"No",{inc})', df[df.attrition == "No"].monthly_income.mean(), "AVERAGEIF.", "-")
    A("Intermediate", "Average tenure of leavers?", f'=AVERAGEIF({at},"Yes",{ten})', df[df.attrition == "Yes"].years_at_company.mean(), "AVERAGEIF.", "-")
    A("Intermediate", "Employees with job satisfaction 1 (lowest)?", f"=COUNTIF({sat},1)", (df.job_satisfaction == 1).sum(), "COUNTIF.", "-")
    A("Intermediate", "Attrition rate among satisfaction-1 employees?", f'=COUNTIFS({sat},1,{at},"Yes")/COUNTIF({sat},1)', ((df.job_satisfaction == 1) & (df.attrition == "Yes")).sum() / (df.job_satisfaction == 1).sum(), "Rate within a group.", "-")
    A("Intermediate", "Employees under 30?", f'=COUNTIF({age},"<30")', (df.age < 30).sum(), "COUNTIF.", "-")
    A("Intermediate", "Attrition rate for employees aged under 30?", f'=COUNTIFS({age},"<30",{at},"Yes")/COUNTIF({age},"<30")', ((df.age < 30) & (df.attrition == "Yes")).sum() / (df.age < 30).sum(), "COUNTIFS / COUNTIF.", "-")
    A("Intermediate", "Share of female employees (%)?", f'=COUNTIF({gen},"Female")/COUNTA({gen})', (df.gender == "Female").mean(), "Part/whole.", "-")
    A("Advanced", "Which department has the highest attrition rate? (array with Lists)", f'=INDEX(Lists!$A$2:$A$7,MATCH(MAX(COUNTIFS({dep},Lists!$A$2:$A$7,{at},"Yes")/COUNTIF({dep},Lists!$A$2:$A$7)),COUNTIFS({dep},Lists!$A$2:$A$7,{at},"Yes")/COUNTIF({dep},Lists!$A$2:$A$7),0))', (lambda g: g.idxmax())(df.assign(a=df.attrition.eq("Yes")).groupby("department").a.mean()), "Compute all six department rates at once and find the max.", "Picking the department with the most leavers instead of the highest *rate*.")
    A("Advanced", "Income quartile 1 (25th percentile)?", f"=QUARTILE.INC({inc},1)", float(np.percentile(df.monthly_income, 25)), "QUARTILE.INC.", "-")
    A("Advanced", "Interquartile range of income?", f"=QUARTILE.INC({inc},3)-QUARTILE.INC({inc},1)", float(np.percentile(df.monthly_income, 75) - np.percentile(df.monthly_income, 25)), "Q3-Q1; used for outlier fences.", "-")
    A("Advanced", "Upper outlier fence for income (Q3 + 1.5 IQR)?", f"=QUARTILE.INC({inc},3)+1.5*(QUARTILE.INC({inc},3)-QUARTILE.INC({inc},1))", float(np.percentile(df.monthly_income, 75) + 1.5 * (np.percentile(df.monthly_income, 75) - np.percentile(df.monthly_income, 25))), "Tukey fence.", "-")
    A("Advanced", "How many income outliers are above that fence?", f'=COUNTIF({inc},">"&(QUARTILE.INC({inc},3)+1.5*(QUARTILE.INC({inc},3)-QUARTILE.INC({inc},1))))', (df.monthly_income > np.percentile(df.monthly_income, 75) + 1.5 * (np.percentile(df.monthly_income, 75) - np.percentile(df.monthly_income, 25))).sum(), "Combine fence and COUNTIF.", "-")
    A("Advanced", "Correlation between income and years at company?", f"=CORREL({inc},{ten})", float(df.monthly_income.corr(df.years_at_company)), "Expect strongly positive.", "-")
    A("Advanced", "Average income gap Male minus Female?", f'=AVERAGEIF({gen},"Male",{inc})-AVERAGEIF({gen},"Female",{inc})', df[df.gender == "Male"].monthly_income.mean() - df[df.gender == "Female"].monthly_income.mean(), "Raw gap, not controlled for role/tenure.", "-")
    A("Advanced", "Attrition rate for employees with overtime AND satisfaction <= 2?", f'=COUNTIFS({ot},"Yes",{sat},"<=2",{at},"Yes")/COUNTIFS({ot},"Yes",{sat},"<=2")', (lambda m: (m.attrition == "Yes").mean())(df[(df.overtime == "Yes") & (df.job_satisfaction <= 2)]), "High-risk segment.", "-")
    A("Advanced", "Hiring in 2020 (count)?", f'=COUNTIFS({c("hire_date")},">="&DATE(2020,1,1),{c("hire_date")},"<="&DATE(2020,12,31))', ((df.hire_date >= "2020-01-01") & (df.hire_date <= "2020-12-31")).sum(), "Date range COUNTIFS.", "-")
    return b.items


# --------------------------------------------------------------------------- FINANCIAL
def questions_financial(c, df):
    b = Bank(); A = b.add
    rev, cg, mk, sal, rent, oth, bud, gp, op, bu, mo = (c(x) for x in ("revenue", "cogs", "marketing", "salaries", "rent", "other_opex", "budget_revenue", "gross_profit", "operating_profit", "business_unit", "month"))
    A("Beginner", "Total revenue 2023-2025?", f"=SUM({rev})", df.revenue.sum(), "SUM.", "-")
    A("Beginner", "Total COGS?", f"=SUM({cg})", df.cogs.sum(), "SUM.", "-")
    A("Beginner", "Total gross profit?", f"=SUM({gp})", df.gross_profit.sum(), "SUM of the gross_profit column.", "-")
    A("Beginner", "Total operating profit?", f"=SUM({op})", df.operating_profit.sum(), "SUM.", "-")
    A("Beginner", "Total marketing spend?", f"=SUM({mk})", df.marketing.sum(), "SUM.", "-")
    A("Beginner", "Overall gross margin %?", f"=SUM({gp})/SUM({rev})", df.gross_profit.sum() / df.revenue.sum(), "Ratio of totals.", "-")
    A("Beginner", "Overall operating margin %?", f"=SUM({op})/SUM({rev})", df.operating_profit.sum() / df.revenue.sum(), "Ratio of totals.", "-")
    A("Beginner", "Total revenue of E-commerce?", f'=SUMIF({bu},"E-commerce",{rev})', df[df.business_unit == "E-commerce"].revenue.sum(), "SUMIF.", "-")
    A("Beginner", "How many rows (months x units)?", f"=COUNTA({bu})", len(df), "COUNTA.", "-")
    A("Beginner", "Total budgeted revenue?", f"=SUM({bud})", df.budget_revenue.sum(), "SUM.", "-")
    A("Intermediate", "Revenue in 2025?", f"=SUMPRODUCT((YEAR({mo})=2025)*{rev})", df[df.month.dt.year == 2025].revenue.sum(), "YEAR in SUMPRODUCT.", "-")
    A("Intermediate", "Revenue growth 2025 vs 2024 (%)?", f"=SUMPRODUCT((YEAR({mo})=2025)*{rev})/SUMPRODUCT((YEAR({mo})=2024)*{rev})-1", df[df.month.dt.year == 2025].revenue.sum() / df[df.month.dt.year == 2024].revenue.sum() - 1, "(New / old) - 1.", "Dividing by new instead of old.")
    A("Intermediate", "Budget variance (actual - budget) in revenue?", f"=SUM({rev})-SUM({bud})", df.revenue.sum() - df.budget_revenue.sum(), "Positive = beat the budget.", "-")
    A("Intermediate", "Budget attainment % (actual / budget)?", f"=SUM({rev})/SUM({bud})", df.revenue.sum() / df.budget_revenue.sum(), "Ratio.", "-")
    A("Intermediate", "Operating margin % of B2B Sales?", f'=SUMIF({bu},"B2B Sales",{op})/SUMIF({bu},"B2B Sales",{rev})', df[df.business_unit == "B2B Sales"].operating_profit.sum() / df[df.business_unit == "B2B Sales"].revenue.sum(), "SUMIF ratio.", "-")
    A("Intermediate", "Gross margin % of Marketplace?", f'=SUMIF({bu},"Marketplace",{gp})/SUMIF({bu},"Marketplace",{rev})', df[df.business_unit == "Marketplace"].gross_profit.sum() / df[df.business_unit == "Marketplace"].revenue.sum(), "-", "-")
    A("Intermediate", "Marketing spend as % of revenue?", f"=SUM({mk})/SUM({rev})", df.marketing.sum() / df.revenue.sum(), "Ratio.", "-")
    A("Intermediate", "Total opex (marketing + salaries + rent + other)?", f"=SUM({mk})+SUM({sal})+SUM({rent})+SUM({oth})", (df.marketing + df.salaries + df.rent + df.other_opex).sum(), "Add four cost columns.", "-")
    A("Intermediate", "Revenue in December 2025 (all units)?", f'=SUMIFS({rev},{mo},DATE(2025,12,1))', df[df.month == "2025-12-01"].revenue.sum(), "Months are stored as first-of-month dates.", "-")
    A("Intermediate", "How many unit-months missed the revenue budget?", f"=SUMPRODUCT(({rev}<{bud})*1)", (df.revenue < df.budget_revenue).sum(), "(...)*1 turns TRUE/FALSE into 1/0 (double minus -- also works in Excel).", "-")
    A("Beginner", "Total salaries cost?", f"=SUM({sal})", df.salaries.sum(), "SUM.", "-")
    A("Beginner", "Total rent cost?", f"=SUM({rent})", df.rent.sum(), "SUM.", "-")
    A("Advanced", "Which business unit has the highest operating margin? (array with Lists)", f"=INDEX(Lists!$A$2:$A$5,MATCH(MAX(SUMIF({bu},Lists!$A$2:$A$5,{op})/SUMIF({bu},Lists!$A$2:$A$5,{rev})),SUMIF({bu},Lists!$A$2:$A$5,{op})/SUMIF({bu},Lists!$A$2:$A$5,{rev}),0))", (lambda g: (g.operating_profit / g.revenue).idxmax())(df.groupby("business_unit")[["operating_profit", "revenue"]].sum()), "Ratios for all four units, then max.", "-")
    A("Advanced", "Best month (date) by total revenue (array with helper Lists months)?", f"=INDEX(Lists!$C$2:$C$37,MATCH(MAX(SUMIF({mo},Lists!$C$2:$C$37,{rev})),SUMIF({mo},Lists!$C$2:$C$37,{rev}),0))", df.groupby("month").revenue.sum().idxmax().to_pydatetime(), "Lists!C2:C37 holds the 36 month-start dates.", "Format the result cell as a date.")
    A("Advanced", "CAGR of revenue from 2023 to 2025 (2 years)?", f"=(SUMPRODUCT((YEAR({mo})=2025)*{rev})/SUMPRODUCT((YEAR({mo})=2023)*{rev}))^(1/2)-1", (df[df.month.dt.year == 2025].revenue.sum() / df[df.month.dt.year == 2023].revenue.sum()) ** 0.5 - 1, "CAGR = (End/Start)^(1/years) - 1.", "Using 3 for 2023-2025 (that is 3 calendar years but 2 growth periods).")
    A("Advanced", "Rent as % of revenue for Retail Stores?", f'=SUMIF({bu},"Retail Stores",{rent})/SUMIF({bu},"Retail Stores",{rev})', df[df.business_unit == "Retail Stores"].rent.sum() / df[df.business_unit == "Retail Stores"].revenue.sum(), "Fixed-cost intensity.", "-")
    A("Advanced", "Break-even revenue for 2025 given total 2025 fixed costs (salaries+rent) and 2025 gross margin %?", f"=(SUMPRODUCT((YEAR({mo})=2025)*{sal})+SUMPRODUCT((YEAR({mo})=2025)*{rent}))/(SUMPRODUCT((YEAR({mo})=2025)*{gp})/SUMPRODUCT((YEAR({mo})=2025)*{rev}))", (lambda d: (d.salaries.sum() + d.rent.sum()) / (d.gross_profit.sum() / d.revenue.sum()))(df[df.month.dt.year == 2025]), "Break-even revenue = fixed costs / gross margin %.", "Forgetting that marketing and other opex are semi-variable.")
    A("Advanced", "Standard deviation of monthly revenue for Retail Stores?", f'=STDEV.S(IF({bu}="Retail Stores",{rev}))', df[df.business_unit == "Retail Stores"].revenue.std(), "Array formula.", "-")
    A("Advanced", "Correlation between marketing spend and revenue?", f"=CORREL({mk},{rev})", float(df.marketing.corr(df.revenue)), "Both grow with revenue, so correlation is high but not causal.", "-")
    A("Advanced", "Q4 2025 operating profit?", f'=SUMIFS({op},{mo},">="&DATE(2025,10,1),{mo},"<="&DATE(2025,12,1))', df[(df.month >= "2025-10-01") & (df.month <= "2025-12-01")].operating_profit.sum(), "Months are 1st-of-month dates, so <= DATE(2025,12,1) includes December.", "Using DATE(2025,12,31) works too.")
    A("Advanced", "Average monthly gross margin % across all rows (simple average of ratios)?", f"=SUMPRODUCT({gp}/{rev})/COUNTA({rev})", float((df.gross_profit / df.revenue).mean()), "Row-by-row ratio then average (differs slightly from ratio of totals).", "Know which one the business uses.")
    return b.items


# --------------------------------------------------------------------------- ECOMMERCE
def questions_ecommerce(c, df):
    b = Bank(); A = b.add
    ch, dv, pv, vw, ac, ck, pu, ov, nv, dt = (c(x) for x in ("channel", "device", "pages_viewed", "viewed_product", "added_to_cart", "started_checkout", "purchased", "order_value", "new_visitor", "session_date"))
    A("Beginner", "How many sessions are in the data?", f"=COUNTA({c('session_id')})", len(df), "COUNTA.", "-")
    A("Beginner", "How many sessions ended in a purchase?", f"=SUM({pu})", df.purchased.sum(), "purchased is 1/0, so SUM counts purchases.", "-")
    A("Beginner", "Overall conversion rate?", f"=SUM({pu})/COUNTA({c('session_id')})", df.purchased.mean(), "Purchases / sessions.", "-")
    A("Beginner", "Total revenue?", f"=SUM({ov})", df.order_value.sum(), "order_value is 0 for non-buyers.", "-")
    A("Beginner", "Average order value (buyers only)?", f'=SUM({ov})/SUM({pu})', df.order_value.sum() / df.purchased.sum(), "Divide by the number of purchases, not sessions.", "AVERAGE(order_value) includes zeros and understates AOV.")
    A("Beginner", "Sessions from Mobile?", f'=COUNTIF({dv},"Mobile")', (df.device == "Mobile").sum(), "COUNTIF.", "-")
    A("Beginner", "Sessions from new visitors?", f"=SUM({nv})", df.new_visitor.sum(), "1/0 flag summed.", "-")
    A("Beginner", "Sessions that added to cart?", f"=SUM({ac})", df.added_to_cart.sum(), "SUM of flag.", "-")
    A("Beginner", "Sessions that started checkout?", f"=SUM({ck})", df.started_checkout.sum(), "SUM of flag.", "-")
    A("Beginner", "Sessions from Email?", f'=COUNTIF({ch},"Email")', (df.channel == "Email").sum(), "COUNTIF.", "-")
    A("Intermediate", "Add-to-cart rate (cart sessions / product-view sessions)?", f"=SUM({ac})/SUM({vw})", df.added_to_cart.sum() / df.viewed_product.sum(), "Funnel step rate uses the previous step as the base.", "Dividing by all sessions mixes steps.")
    A("Intermediate", "Checkout start rate (checkout / cart)?", f"=SUM({ck})/SUM({ac})", df.started_checkout.sum() / df.added_to_cart.sum(), "Next funnel step.", "-")
    A("Intermediate", "Purchase rate at the end of the funnel (purchase / checkout)?", f"=SUM({pu})/SUM({ck})", df.purchased.sum() / df.started_checkout.sum(), "Last step.", "-")
    A("Intermediate", "Mobile conversion rate?", f'=SUMIF({dv},"Mobile",{pu})/COUNTIF({dv},"Mobile")', (df[df.device == "Mobile"].purchased).mean(), "Purchases within device / sessions within device.", "-")
    A("Intermediate", "Desktop conversion rate?", f'=SUMIF({dv},"Desktop",{pu})/COUNTIF({dv},"Desktop")', (df[df.device == "Desktop"].purchased).mean(), "-", "-")
    A("Intermediate", "Email-channel conversion rate?", f'=SUMIF({ch},"Email",{pu})/COUNTIF({ch},"Email")', (df[df.channel == "Email"].purchased).mean(), "-", "-")
    A("Intermediate", "Revenue from Organic Search?", f'=SUMIF({ch},"Organic Search",{ov})', df[df.channel == "Organic Search"].order_value.sum(), "SUMIF.", "-")
    A("Intermediate", "Average pages viewed per session?", f"=AVERAGE({pv})", df.pages_viewed.mean(), "AVERAGE.", "-")
    A("Intermediate", "Bounce-like sessions (1 page viewed)?", f"=COUNTIF({pv},1)", (df.pages_viewed == 1).sum(), "COUNTIF.", "-")
    A("Intermediate", "Bounce-like rate?", f"=COUNTIF({pv},1)/COUNTA({pv})", (df.pages_viewed == 1).mean(), "-", "-")
    A("Intermediate", "Revenue in January 2025?", f'=SUMIFS({ov},{dt},">="&DATE(2025,1,1),{dt},"<="&EOMONTH(DATE(2025,1,1),0))', df[(df.session_date >= "2025-01-01") & (df.session_date <= "2025-01-31")].order_value.sum(), "-", "-")
    A("Advanced", "Which channel has the highest conversion rate? (array with Lists)", f"=INDEX(Lists!$A$2:$A$7,MATCH(MAX(SUMIF({ch},Lists!$A$2:$A$7,{pu})/COUNTIF({ch},Lists!$A$2:$A$7)),SUMIF({ch},Lists!$A$2:$A$7,{pu})/COUNTIF({ch},Lists!$A$2:$A$7),0))", df.groupby("channel").purchased.mean().idxmax(), "-", "Using total purchases instead of the rate.")
    A("Advanced", "Revenue per session (RPS)?", f"=SUM({ov})/COUNTA({c('session_id')})", df.order_value.sum() / len(df), "Revenue / sessions.", "-")
    A("Advanced", "Cart abandonment rate (1 - purchases / cart sessions)?", f"=1-SUM({pu})/SUM({ac})", 1 - df.purchased.sum() / df.added_to_cart.sum(), "-", "-")
    A("Advanced", "Conversion rate of new vs returning: new visitors?", f'=SUMIFS({pu},{nv},1)/COUNTIF({nv},1)', df[df.new_visitor == 1].purchased.mean(), "-", "-")
    A("Advanced", "Conversion rate of returning visitors?", f'=SUMIFS({pu},{nv},0)/COUNTIF({nv},0)', df[df.new_visitor == 0].purchased.mean(), "-", "-")
    A("Advanced", "Median order value among buyers (array)?", f"=MEDIAN(IF({pu}=1,{ov}))", df[df.purchased == 1].order_value.median(), "-", "-")
    A("Advanced", "Funnel leak: biggest percentage drop step? Return the drop from view to cart as % of viewers.", f"=1-SUM({ac})/SUM({vw})", 1 - df.added_to_cart.sum() / df.viewed_product.sum(), "Shows where users are lost.", "-")
    A("Advanced", "Average order value on Mobile?", f'=SUMIF({dv},"Mobile",{ov})/SUMIF({dv},"Mobile",{pu})', df[df.device == "Mobile"].order_value.sum() / df[df.device == "Mobile"].purchased.sum(), "-", "-")
    A("Advanced", "Share of total revenue from Social Media?", f'=SUMIF({ch},"Social Media",{ov})/SUM({ov})', df[df.channel == "Social Media"].order_value.sum() / df.order_value.sum(), "-", "-")
    A("Advanced", "Correlation between pages_viewed and purchased?", f"=CORREL({pv},{pu})", float(df.pages_viewed.corr(df.purchased)), "Point-biserial correlation (CORREL works on 0/1).", "-")
    return b.items


DATASET_DEFS = {
    # name: (file prefix, title, questions fn, columns that need Lists sheet [(col, label)])
    "Employee": ("01_Employee", "Employee dataset", questions_employee),
    "Sales": ("02_Sales", "Sales dataset", questions_sales),
    "Customer": ("03_Customer", "Customer dataset", questions_customer),
    "Retail": ("04_Retail", "Retail store dataset", questions_retail),
    "HR": ("05_HR", "HR attrition dataset", questions_hr),
    "Financial": ("06_Financial", "Financial (monthly P&L) dataset", questions_financial),
    "Ecommerce": ("07_Ecommerce", "E-commerce sessions dataset", questions_ecommerce),
}
