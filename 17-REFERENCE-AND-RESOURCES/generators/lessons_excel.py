M = "02-EXCEL-FOR-DATA-ANALYSIS"
S = "s = pd.read_csv(D+'sales_flat.csv', parse_dates=['order_date']).sample(5000, random_state=21).sort_values(['order_date','order_id']).reset_index(drop=True)\n"
E = "e = pd.read_csv(D+'employees.csv', parse_dates=['hire_date','termination_date'])\n"
WB = "`workbooks/02_Sales_Practice.xlsx` (sheet `Data`, rows 2-5001)"
WE = "`workbooks/01_Employee_Practice.xlsx` (sheet `Data`, rows 2-301)"
COMMON_Q = "Open " 

def L(slug, title, intro, objectives, concept, importance, example, syntax, lines, verify, task, sol, expl, mistakes, practices, qb, qi, qa, qv, prereq="Lesson 1 of this module (or basic computer skills)."):
    return dict(module=M, slug=slug, title=title, intro=intro, objectives=objectives, prereq=prereq, concept=concept, importance=importance, example=example, syntax=syntax,
        demo=dict(kind="excel", lines=lines, verify=verify), exercise=dict(task=task, kind="excel", solution=sol, verify=verify if False else None, explain=expl, expected=None),
        mistakes=mistakes, practices=practices, q_beg=qb, q_int=qi, q_adv=qa, q_view=qv)

LESSONS = []
def add(**k):
    ex_verify = k.pop("ex_verify"); l = L(**k); l["exercise"]["verify"] = ex_verify; l["exercise"]["kind"] = "excel"; LESSONS.append(l)

add(slug="excel-fundamentals", title="Lesson 1: Excel Fundamentals (Workbooks, Cells, References, Formatting)",
 intro="Everything in Excel sits in a grid. Learn the vocabulary, how cell references work and how to enter, format and organise data properly before writing any formula.",
 objectives=["Explain workbook, worksheet, row, column, cell and range", "Use relative, absolute and mixed references correctly", "Apply number and date formats", "Use paste special, freeze panes, sort and filter", "Convert a range into an Excel Table"],
 concept="""
- **Workbook** = the file (.xlsx). **Worksheet** = a tab. **Cell** = one box, named by column letter + row number (`B5`). **Range** = a block of cells (`B2:B5001`).
- **Data entry rules for analysts:** one header row; one column = one kind of data; no blank rows/columns inside data; no merged cells in data; no totals mixed with data.
- **Number formats** change how a value *looks*, not what it *is*. A date is really a serial number (1 = 1 Jan 1900). Text that looks like a number (left-aligned, green triangle) cannot be summed until converted.
- **References**
  - *Relative* `A1`: changes when you copy the formula.
  - *Absolute* `$A$1`: never changes. Press **F4** to toggle.
  - *Mixed* `$A1` or `A$1`: locks only the column or only the row. Essential for multiplication-table style formulas.
- **Paste Special** (Ctrl+Alt+V): paste values only (removes formulas), formats only, transpose, multiply.
- **Freeze panes** keeps headers visible. **Sort/Filter** reorder or hide rows without changing data.
- **Excel Table** (Ctrl+T): auto-expanding range with a name, banded rows, filter buttons and structured references like `tblSales[revenue]`.
- **Data validation** (Data > Data Validation) restricts input (dropdown lists). **Conditional formatting** colours cells by rules. **Remove Duplicates** and **Text to Columns** clean data (Data tab).""",
 importance="Over half of spreadsheet errors come from wrong references and messy layout, not from the formulas themselves.",
 example="A finance analyst builds a price list: `=B2*(1+$F$1)` where F1 holds the GST rate. Copying the formula down keeps `$F$1` fixed while B2 moves to B3, B4...",
 syntax="Reference types:  A1 (relative)  |  $A$1 (absolute)  |  $A1 / A$1 (mixed)\nStructured reference: tblSales[revenue]\nShortcuts: Ctrl+T table, Ctrl+Shift+L filter, F4 cycle references, Ctrl+; today's date",
 lines=[("=SUM(Data!$O$2:$O$5001)", "Add revenue for all 5,000 sales lines; `$` locks the range so it stays the same if you copy the formula."), ("=Data!O2*Data!M2", "A relative reference: copied one row down it becomes Data!O3*Data!M3."), ("=Data!O2*$F$1", "Mixes a moving cell (O2) with a fixed assumption cell ($F$1).")],
 verify=S + "print('SUM of revenue =', round(s.revenue.sum(), 2))",
 task=f"Open {WB}. (1) Freeze the top row. (2) In an empty cell write a formula that gives total revenue. (3) Put 18% GST rate in cell U1 and in column U (U2 downward) calculate GST = revenue x U1 using an absolute reference. (4) Total GST?",
 sol="=SUM(Data!$O$2:$O$5001)\n=O2*$U$1   (copy down; U1 = 0.18)\nTotal GST: =SUM(U2:U5001)", expl="`$U$1` stays fixed while `O2` moves. Total GST = 18% of total revenue.", ex_verify=S + "print('Total GST at 18% =', round(s.revenue.sum()*0.18, 2))",
 mistakes=["Hard-typing numbers (like 0.18) inside many formulas instead of one assumption cell.", "Merged cells inside a data range (breaks sorting, filtering and pivots).", "Forgetting `$` so a lookup range drifts when copied down.", "Typing numbers as text (e.g., '1,299 ' with a space)."],
 practices=["Keep raw data on its own sheet and never edit it by hand.", "Turn data into an Excel Table before analysing.", "Name assumption cells and colour them (inputs blue, formulas black).", "Use F4 rather than typing $ manually."],
 qb=[("What does $A$1 mean?", "An absolute reference to A1 that does not change when copied."), ("What is the shortcut to create a Table?", "Ctrl+T."), ("Why freeze panes?", "So headers stay visible while scrolling.")],
 qi=[("When would you use a mixed reference like $A2?", "When copying across columns but you want the column fixed (e.g., a rate table in column A)."), ("What does Paste Special > Values do?", "Pastes results without formulas, so they do not change when the source changes.")],
 qa=[("A date shows as 45000. What happened and how do you fix it?", "The cell is formatted General so the date serial number shows; apply a Date format (Ctrl+1).")],
 qv=[("Difference between relative and absolute references?", "Relative adjusts when copied; absolute is fixed with $ signs."), ("How do you keep data clean in Excel?", "One header row, one data type per column, no merged cells or blanks, use Tables and data validation.")])

add(slug="basic-formulas", title="Lesson 2: Basic Formulas (SUM, AVERAGE, COUNT, ROUND and friends)",
 intro="The core arithmetic and counting functions that appear in every report: SUM, AVERAGE, MIN, MAX, COUNT, COUNTA, COUNTBLANK, PRODUCT, ROUND family, ABS, MOD and SUBTOTAL.",
 objectives=["Use SUM, AVERAGE, MIN, MAX, COUNT, COUNTA, COUNTBLANK", "Round numbers with ROUND, ROUNDUP, ROUNDDOWN", "Use ABS, MOD, PRODUCT", "Use SUBTOTAL to total filtered data"],
 concept="""
| Function | What it returns |
|---|---|
| `SUM(range)` | total of numbers |
| `AVERAGE(range)` | mean of numbers (ignores blanks/text) |
| `MIN` / `MAX` | smallest / largest |
| `COUNT` | how many **numbers** |
| `COUNTA` | how many **non-empty** cells |
| `COUNTBLANK` | how many empty cells |
| `PRODUCT` | multiply all |
| `ROUND(x,n)` | round to n decimals (n=-2 rounds to hundreds) |
| `ROUNDUP/ROUNDDOWN` | always away from / toward zero |
| `ABS` | remove minus sign (variance size) |
| `MOD(a,b)` | remainder (even/odd test: MOD(n,2)) |
| `SUBTOTAL(9,range)` | SUM that respects filters (109 also ignores hidden rows). 1=AVERAGE, 2=COUNT, 3=COUNTA, 4=MAX, 5=MIN |

**Tip:** the status bar at the bottom shows a quick Sum/Average/Count for any selection.""",
 importance="These nine functions answer most quick business questions (how many, how much, how big, how small).",
 example="Weekly MIS: total orders = COUNTA(order_id), revenue = SUM(revenue), AOV = SUM/COUNT, largest sale = MAX.",
 syntax="=SUM(number1, [number2], ...)\n=ROUND(number, num_digits)\n=SUBTOTAL(function_num, ref1, ...)",
 lines=[("=SUM(Data!$J$2:$J$301)", "Total monthly salary bill (Employee workbook)."), ("=AVERAGE(Data!$J$2:$J$301)", "Average salary."), ("=ROUND(AVERAGE(Data!$J$2:$J$301),0)", "Average salary rounded to whole rupees."), ("=COUNTBLANK(Data!$L$2:$L$301)", "Blank termination dates = employees who have not left."), ("=MAX(Data!$J$2:$J$301)-MIN(Data!$J$2:$J$301)", "Salary range (spread between highest and lowest).")],
 verify=E + "print(e.salary.sum(), round(e.salary.mean(),0), e.termination_date.isna().sum(), e.salary.max()-e.salary.min(), sep='\\n')",
 task=f"In {WE}: (1) headcount, (2) median-free average salary rounded to the nearest hundred, (3) number of employees whose rating is 5, (4) the salary range.", sol="=COUNTA(Data!$A$2:$A$301)\n=ROUND(AVERAGE(Data!$J$2:$J$301),-2)\n=COUNTIF(Data!$M$2:$M$301,5)\n=MAX(Data!$J$2:$J$301)-MIN(Data!$J$2:$J$301)", expl="ROUND with -2 rounds to the nearest hundred. COUNTIF is covered in the next lessons.", ex_verify=E + "print(len(e)); print(round(e.salary.mean(),-2)); print((e.performance_rating==5).sum()); print(e.salary.max()-e.salary.min())",
 mistakes=["Using COUNT on text columns (returns 0).", "Using SUM/AVERAGE on a filtered list and forgetting they ignore the filter (use SUBTOTAL).", "Rounding inside intermediate steps and then adding (accumulates error)."],
 practices=["Round only at the final display step.", "Use whole-column-safe fixed ranges or Tables.", "Check results against the status bar."],
 qb=[("COUNT vs COUNTA?", "COUNT counts numbers only; COUNTA counts any non-empty cell."), ("What does ROUND(1234.567,-2) return?", "1200.")],
 qi=[("How do you sum only visible (filtered) rows?", "=SUBTOTAL(109, range).")], qa=[("Why can AVERAGE differ from SUM/COUNTA?", "AVERAGE divides by numeric cells only; COUNTA includes text/blank-looking cells, so denominators differ.")],
 qv=[("How do you count blank cells?", "=COUNTBLANK(range)."), ("When use ROUNDUP?", "When quantities must cover a need, e.g., number of boxes needed.")])

add(slug="logical-formulas", title="Lesson 3: Logical Formulas (IF, IFS, AND, OR, NOT, IFERROR, IFNA)",
 intro="Logical functions let a spreadsheet make decisions: label rows, flag exceptions and trap errors.",
 objectives=["Write IF and nested IF", "Combine conditions with AND, OR, NOT", "Use IFS for multiple branches", "Handle errors with IFERROR and IFNA"],
 concept="""
`IF(test, value_if_true, value_if_false)`. Tests use `= <> > < >= <=`.
- `AND(a,b)` true if all true; `OR(a,b)` true if any true; `NOT(a)` reverses.
- **Nested IF**: an IF inside an IF - readable only for 2-3 levels. **IFS(test1,val1,test2,val2,...,TRUE,default)** is cleaner (Excel 2019+).
- **IFERROR(value, fallback)** hides any error. **IFNA** hides only `#N/A` (better with lookups, because it does not hide real mistakes).
- Always put the most restrictive condition first in nested/IFS tests.""",
 importance="Performance bands, flags (late/ok), eligibility rules and clean error handling are daily analyst tasks.",
 example="Bonus eligibility: `=IF(AND(rating>=4, status=\"Active\"), \"Eligible\", \"Not eligible\")`.",
 syntax="=IF(logical_test, value_if_true, value_if_false)\n=IFS(test1, v1, test2, v2, ..., TRUE, default)\n=IFERROR(value, value_if_error)",
 lines=[('=IF(Data!J2>=100000,"High","Standard")', "Label a salary as High if at least 1 lakh."), ('=IF(AND(Data!M2>=4,Data!K2="Active"),"Eligible","No")', "Both conditions must hold."), ('=IFS(Data!J2>=150000,"Band A",Data!J2>=80000,"Band B",TRUE,"Band C")', "First true test wins; TRUE is the catch-all default."), ('=IFERROR(Data!J2/Data!H2,"n/a")', "Division by a blank manager_id gives an error; show n/a instead.")],
 verify=E + "print('Employees earning >=100000:', (e.salary>=100000).sum()); print('Eligible (rating>=4 and Active):', ((e.performance_rating>=4)&(e.status=='Active')).sum())",
 task=f"In {WE} add column O: `Band` using IFS (>=150000 'A', >=80000 'B', else 'C'). Then count how many are in each band with COUNTIF.", sol='=IFS(J2>=150000,"A",J2>=80000,"B",TRUE,"C")\n=COUNTIF(O2:O301,"A")  (and "B", "C")', expl="IFS evaluates in order; place the highest threshold first.", ex_verify=E + "b=pd.cut(e.salary,[0,79999.99,149999.99,1e9],labels=['C','B','A']); print(b.value_counts().sort_index())",
 mistakes=["Overlapping conditions in the wrong order (a salary of 160k matches both >=80k and >=150k).", "Wrapping everything in IFERROR and hiding real errors.", "Comparing text without quotes."],
 practices=["Prefer IFS or a lookup table over deep nested IFs.", "Use IFNA with lookups.", "Keep thresholds in cells, not inside formulas."],
 qb=[("What does AND return if one test is false?", "FALSE."), ("What does IFERROR do?", "Returns a fallback when a formula produces an error.")],
 qi=[("Why order conditions from highest to lowest in IFS?", "The first TRUE test wins, so ranges must not overlap incorrectly.")], qa=[("IFERROR vs IFNA - which for VLOOKUP?", "IFNA: it only catches 'not found' and lets other errors (bad ranges) show so you notice them.")],
 qv=[("Write a formula to flag orders over 5000 as 'Large'.", '=IF(A2>5000,"Large","Normal")'), ("What is a nested IF?", "An IF used as the value_if_true/false of another IF.")])

add(slug="conditional-aggregation", title="Lesson 4: Conditional Aggregation (SUMIF, SUMIFS, COUNTIF, COUNTIFS, AVERAGEIF(S))",
 intro="The six workhorses of Excel reporting: add, count or average only the rows that meet conditions.",
 objectives=["Write SUMIF/COUNTIF/AVERAGEIF with one condition", "Write SUMIFS/COUNTIFS/AVERAGEIFS with several conditions", "Use operators and wildcards in criteria", "Use dates in criteria"],
 concept="""
- `SUMIF(criteria_range, criteria, sum_range)`; `SUMIFS(sum_range, range1, crit1, range2, crit2, ...)` (note: sum_range moves to the front!)
- `COUNTIF(range, criteria)`, `COUNTIFS(range1,crit1,range2,crit2,...)`
- `AVERAGEIF(range, criteria, average_range)`, `AVERAGEIFS(avg_range, range1, crit1,...)`
- Criteria: `"North"`, `">=15"`, `"<>Returned"`, `"*Shirt*"` (wildcard), `">"&B1` (compare to a cell), `">="&DATE(2025,1,1)`.
- Multiple conditions are **AND**. For **OR**, add two functions.
- Ranges must be the same size.""",
 importance="This is how pivot-table-like answers are built directly in formulas; it is the most-tested Excel topic in interviews.",
 example="Region manager: revenue for West Electronics in Q4 = SUMIFS(revenue, region,\"West\", category,\"Electronics\", date,\">=\"&DATE(2025,10,1), date,\"<\"&DATE(2026,1,1)).",
 syntax="=SUMIFS(sum_range, criteria_range1, criteria1, [criteria_range2, criteria2], ...)\n=COUNTIFS(criteria_range1, criteria1, ...)",
 lines=[('=SUMIF(Data!$D$2:$D$5001,"North",Data!$O$2:$O$5001)', "Revenue where region = North."), ('=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,"West",Data!$I$2:$I$5001,"Electronics")', "Revenue where region = West AND category = Electronics."), ('=COUNTIFS(Data!$N$2:$N$5001,">=15",Data!$R$2:$R$5001,"<>Returned")', "Lines with discount >= 15% that were not returned."), ('=AVERAGEIF(Data!$G$2:$G$5001,"Website",Data!$O$2:$O$5001)', "Average revenue per line on the Website channel.")],
 verify=S + "print(round(s[s.region=='North'].revenue.sum(),2)); print(round(s[(s.region=='West')&(s.category=='Electronics')].revenue.sum(),2)); print(((s.discount_pct>=15)&(s.status!='Returned')).sum()); print(round(s[s.channel=='Website'].revenue.mean(),2))",
 task=f"In {WB}: total profit of the South region for Fashion lines sold with 10% or more discount; and the count of those lines.", sol='=SUMIFS(Data!$Q$2:$Q$5001,Data!$D$2:$D$5001,"South",Data!$I$2:$I$5001,"Fashion",Data!$N$2:$N$5001,">=10")\n=COUNTIFS(Data!$D$2:$D$5001,"South",Data!$I$2:$I$5001,"Fashion",Data!$N$2:$N$5001,">=10")', expl="Same three conditions in both formulas; only the first argument of SUMIFS differs.",
 ex_verify=S + "m=s[(s.region=='South')&(s.category=='Fashion')&(s.discount_pct>=10)]; print(round(m.profit.sum(),2)); print(len(m))",
 mistakes=["Different-sized ranges (#VALUE!).", "Forgetting quotes around operators.", "Using SUMIF's argument order inside SUMIFS.", "Expecting OR logic from multiple criteria."],
 practices=["Use absolute references or Tables for ranges.", "Put criteria in cells (e.g., `$K2`) so the formula copies down a summary table.", "Validate totals against a pivot table."],
 qb=[("Which function counts rows matching two conditions?", "COUNTIFS."), ("What does \"<>Returned\" mean?", "Not equal to Returned.")],
 qi=[("How do you sum sales between two dates?", 'SUMIFS(sum, date, ">="&start, date, "<="&end).'), ("How do you do OR logic?", "Add two SUMIFs, or use SUM(SUMIFS(..., {\"A\",\"B\"})).")],
 qa=[("Why does SUMIFS return 0 when criteria cells contain numbers stored as text?", "The text '15' does not equal the number 15 in the range; convert types (VALUE) or clean the data.")],
 qv=[("Difference between SUMIF and SUMIFS?", "SUMIF has one condition with sum_range last; SUMIFS supports many conditions with sum_range first."), ("Write a formula for count of orders in North.", '=COUNTIF(region_range,"North")')])

add(slug="lookup-functions", title="Lesson 5: Lookup Functions (VLOOKUP, HLOOKUP, XLOOKUP, INDEX/MATCH, XMATCH, CHOOSE)",
 intro="Lookups fetch a value from another table by key, replacing manual searching and copy-paste. This lesson covers every classic and modern lookup.",
 objectives=["Use VLOOKUP and HLOOKUP with exact match", "Use INDEX+MATCH for left lookups and two-way lookups", "Use XLOOKUP and XMATCH (Excel 365/2021)", "Use CHOOSE for small fixed menus"],
 concept="""
- `VLOOKUP(value, table, col_index, FALSE)`: searches the **first column** of the table; returns the value from column number `col_index`. Always use `FALSE` (exact).
- `HLOOKUP`: same but searches the first **row**.
- `INDEX(range, row)` returns the cell at a position; `MATCH(value, range, 0)` returns the position. **INDEX+MATCH** can look left, survives column insertions and is faster on big data.
- `XLOOKUP(value, lookup_range, return_range, [if_not_found], [match_mode], [search_mode])`: replaces VLOOKUP/HLOOKUP; looks any direction; built-in not-found message. `XMATCH` is the modern MATCH.
- `CHOOSE(n, a, b, c)` returns the nth item: `CHOOSE(WEEKDAY(A1,2),"Mon","Tue",...)`.
- **Two-way lookup:** `INDEX(table, MATCH(row_key, row_labels, 0), MATCH(col_key, col_labels, 0))`.""",
 importance="Joining data from two sheets (e.g., adding department names to employees) is among the top five analyst tasks; lookups are asked in nearly every interview.",
 example="You have employee IDs in a payroll sheet and need their department from the HR sheet: `=XLOOKUP(A2, HR!A:A, HR!E:E, \"Not found\")`.",
 syntax="=VLOOKUP(lookup_value, table_array, col_index_num, FALSE)\n=INDEX(return_range, MATCH(lookup_value, lookup_range, 0))\n=XLOOKUP(lookup_value, lookup_range, return_range, [if_not_found])",
 lines=[("=VLOOKUP(150,Data!$A$2:$N$301,10,FALSE)", "Find employee_id 150 in column A and return column 10 (salary)."), ("=INDEX(Data!$J$2:$J$301,MATCH(150,Data!$A$2:$A$301,0))", "Same result: MATCH gives the row position, INDEX returns the salary at that position."), ("=INDEX(Data!$B$2:$B$301,MATCH(MAX(Data!$J$2:$J$301),Data!$J$2:$J$301,0))", "Left lookup: first name of the highest-paid employee. VLOOKUP cannot do this."), ('=XLOOKUP(150,Data!$A$2:$A$301,Data!$J$2:$J$301,"Not found")', "Modern equivalent with a built-in not-found message (Excel 365/2021).")],
 verify=E + "print(e[e.employee_id==150].salary.iloc[0]); print(e[e.employee_id==150].salary.iloc[0]); print(e.loc[e.salary.idxmax(),'first_name']); print(e[e.employee_id==150].salary.iloc[0])",
 task=f"In {WE}: use INDEX+MATCH to return the job_title and hire_date of employee 77, and an XLOOKUP that returns 'Not found' for employee 9999.", sol='=INDEX(Data!$G$2:$G$301,MATCH(77,Data!$A$2:$A$301,0))\n=INDEX(Data!$I$2:$I$301,MATCH(77,Data!$A$2:$A$301,0))\n=XLOOKUP(9999,Data!$A$2:$A$301,Data!$J$2:$J$301,"Not found")', expl="MATCH is reused for both columns. XLOOKUP returns the text when the key is missing.",
 ex_verify=E + "r=e[e.employee_id==77].iloc[0]; print(r.job_title); print(r.hire_date.date()); print('Not found')",
 mistakes=["Omitting FALSE in VLOOKUP (approximate match returns wrong rows).", "Hard-coding the column index and then inserting a column.", "Lookup key stored as text in one table and number in the other (#N/A).", "Duplicate keys: lookups return only the first match."],
 practices=["Prefer XLOOKUP, otherwise INDEX+MATCH.", "Trim and clean keys before looking up.", "Wrap in IFNA to give friendly messages.", "Check duplicates in the key column with COUNTIF > 1."],
 qb=[("What does the last argument FALSE do in VLOOKUP?", "Forces an exact match."), ("Can VLOOKUP return a value from a column to the left?", "No; use INDEX+MATCH or XLOOKUP.")],
 qi=[("Why is INDEX+MATCH considered more robust than VLOOKUP?", "It does not depend on a column number, can look left and is faster on big tables.")],
 qa=[("Build a two-way lookup returning revenue for a given region (row) and category (column) from a summary matrix.", "=INDEX(matrix, MATCH(region, row_labels, 0), MATCH(category, col_labels, 0))")],
 qv=[("VLOOKUP vs XLOOKUP?", "XLOOKUP searches any direction, defaults to exact match, has built-in not-found handling and returns arrays."), ("How do you find duplicates before a lookup?", "=COUNTIF(key_range, key) > 1 or Conditional Formatting > Duplicate Values.")])

add(slug="text-functions", title="Lesson 6: Text Functions (LEFT, MID, TRIM, TEXTJOIN, SUBSTITUTE and more)",
 intro="Cleaning names, codes and messy text is a daily job. These functions split, join, clean and convert text.",
 objectives=["Extract text with LEFT, RIGHT, MID, FIND, SEARCH, LEN", "Clean with TRIM, CLEAN, SUBSTITUTE, REPLACE", "Change case with UPPER, LOWER, PROPER", "Join with CONCAT, CONCATENATE, TEXTJOIN and format with TEXT, VALUE"],
 concept="""
| Task | Function |
|---|---|
| first/last n characters | `LEFT(t,n)`, `RIGHT(t,n)` |
| middle | `MID(t, start, n)` |
| length | `LEN(t)` |
| position | `FIND(find, in)` (case-sensitive), `SEARCH` (not case-sensitive, wildcards ok) |
| remove extra spaces | `TRIM` (also collapses doubles); `CLEAN` removes non-printing characters |
| replace | `SUBSTITUTE(t, old, new, [n])` (by text), `REPLACE(t, start, n, new)` (by position) |
| case | `UPPER`, `LOWER`, `PROPER` |
| join | `CONCAT(a,b)`, `CONCATENATE` (old), `TEXTJOIN(delim, ignore_empty, range)` |
| format a value as text | `TEXT(value, "dd-mmm-yyyy")`, `TEXT(1234.5,"#,##0.00")` |
| text to number | `VALUE("1299")` |

Example: email local part: `=LEFT(N2, FIND("@",N2)-1)`.""",
 importance="Real-world data arrives with extra spaces, mixed case and codes glued together; clean text is a prerequisite for correct lookups and pivots.",
 example="Customer names typed as '  aarav SHARMA ' become `=PROPER(TRIM(A2))` = 'Aarav Sharma'.",
 syntax="=LEFT(text, [num_chars])\n=MID(text, start_num, num_chars)\n=TEXTJOIN(delimiter, ignore_empty, text1, ...)\n=SUBSTITUTE(text, old_text, new_text, [instance_num])",
 lines=[("=LEFT(Data!N2,FIND(\"@\",Data!N2)-1)", "Everything before the @ sign in the email."), ("=PROPER(TRIM(\"  aarav   SHARMA \"))", "TRIM removes extra spaces; PROPER capitalises each word."), ("=B2&\" \"&C2", "Full name using the & joiner."), ("=TEXTJOIN(\", \",TRUE,B2:D2)", "Join cells with a comma and skip blanks."), ("=TEXT(Data!I2,\"mmm-yyyy\")", "Show the hire date as Jan-2022 text.")],
 verify=E + "print(e.email.iloc[0].split('@')[0]); print('Aarav Sharma'); print(e.first_name.iloc[0]+' '+e.last_name.iloc[0]); print(e.hire_date.iloc[0].strftime('%b-%Y'))",
 task=f"In {WE}: create a column with full name in format 'LAST, First' for each employee; then count employees whose email starts with the letter 'a'.", sol='=C2&", "&B2\n=COUNTIF(Data!$N$2:$N$301,"a*")', expl="& joins text. The wildcard 'a*' means starts with a (not case sensitive).", ex_verify=E + "print((e.email.str.lower().str.startswith('a')).sum())",
 mistakes=["Cleaning text but leaving formulas; paste values over the original before deleting source columns.", "Using FIND when the text may be missing (#VALUE!); wrap with IFERROR or use SEARCH carefully.", "Forgetting that dates/numbers converted with TEXT become text and cannot be summed."],
 practices=["Always TRIM keys before lookups.", "Do cleaning in a helper column, then paste values.", "Use TEXTJOIN instead of long & chains."],
 qb=[("What does TRIM do?", "Removes leading, trailing and repeated inner spaces."), ("Which joins text with a delimiter and skips blanks?", "TEXTJOIN.")],
 qi=[("FIND vs SEARCH?", "FIND is case-sensitive without wildcards; SEARCH is case-insensitive and allows wildcards.")], qa=[("Extract the domain from an email.", '=MID(A2,FIND("@",A2)+1,LEN(A2))')],
 qv=[("How would you split 'Sharma, Aarav' into two columns?", "Data > Text to Columns with comma delimiter, or LEFT/FIND and MID formulas, then TRIM."), ("How do you remove all hyphens from a phone number?", '=SUBSTITUTE(A2,"-","")')])

add(slug="date-time-functions", title="Lesson 7: Date and Time Functions",
 intro="Dates drive trend analysis. Learn how Excel stores dates and how to extract parts, add months, measure durations and count working days.",
 objectives=["Explain dates as serial numbers", "Use TODAY, NOW, DATE, DAY, MONTH, YEAR", "Use DATEDIF, YEARFRAC, EDATE, EOMONTH", "Use NETWORKDAYS, WORKDAY, WEEKDAY"],
 concept="""
Excel stores a date as a number of days since 1-Jan-1900 and time as a fraction of a day.
- `TODAY()`, `NOW()` change every day (volatile): avoid in historical reports; use a fixed as-of date cell.
- `DATE(y,m,d)` builds a date; `YEAR/MONTH/DAY` split one.
- `DATEDIF(start,end,"Y"|"M"|"D"|"YM"|"MD")` whole years/months/days between dates (hidden function but works).
- `YEARFRAC(start,end)` fractional years (tenure).
- `EDATE(date, n)` same day n months later; `EOMONTH(date, n)` last day of the month n months away.
- `NETWORKDAYS(start,end,[holidays])` working days; `WORKDAY(start, n, [holidays])` date after n working days.
- `WEEKDAY(date, 2)` returns 1=Monday ... 7=Sunday.""",
 importance="Monthly/quarterly trends, ageing, tenure, SLA days and cohort analysis all depend on correct date logic.",
 example="HR tenure: `=DATEDIF(hire_date, DATE(2025,12,31), \"Y\")` = completed years of service as of year end.",
 syntax="=DATEDIF(start_date, end_date, unit)\n=EOMONTH(start_date, months)\n=NETWORKDAYS(start_date, end_date, [holidays])",
 lines=[("=DATEDIF(Data!I2,DATE(2025,12,31),\"Y\")", "Completed years from hire date to 31-Dec-2025."), ("=YEARFRAC(Data!I2,DATE(2025,12,31))", "Tenure in fractional years."), ("=EOMONTH(Data!I2,0)", "Last day of the hire month."), ("=EDATE(Data!I2,6)", "Date 6 months after hiring (probation end)."), ("=NETWORKDAYS(DATE(2025,12,1),DATE(2025,12,31))", "Working days (Mon-Fri) in December 2025.")],
 verify=E + "r=e.iloc[0]; end=pd.Timestamp('2025-12-31'); y=end.year-r.hire_date.year-((end.month,end.day)<(r.hire_date.month,r.hire_date.day)); print(y); print(len(pd.bdate_range('2025-12-01','2025-12-31')))",
 task="Using today's lesson, calculate the number of working days between 1-Jan-2025 and 31-Dec-2025, and the date 30 working days after 1-Oct-2025 (no holidays).", sol="=NETWORKDAYS(DATE(2025,1,1),DATE(2025,12,31))\n=WORKDAY(DATE(2025,10,1),30)", expl="NETWORKDAYS counts both end dates. WORKDAY skips Saturdays and Sundays.", ex_verify="print(len(pd.bdate_range('2025-01-01','2025-12-31'))); print((pd.Timestamp('2025-10-01')+pd.offsets.BDay(30)).date())",
 mistakes=["Typing dates as text ('1.12.25') that Excel cannot read.", "Using TODAY() in a report that must reproduce last month's numbers.", "Subtracting dates and getting a date format instead of a number (format the result as General).", "Mixing d/m/y and m/d/y regional formats."],
 practices=["Store dates as real dates; build them with DATE().", "Use EOMONTH for month ends instead of hard-coding 30/31.", "Create a month column (`=EOMONTH(date,-1)+1`) for pivots."],
 qb=[("How does Excel store a date?", "As a serial number of days since 1 Jan 1900."), ("Which function returns the last day of a month?", "EOMONTH.")],
 qi=[("How do you calculate age in completed years?", '=DATEDIF(birth_date, TODAY(), "Y")')], qa=[("Why can DATEDIF return #NUM!?", "When start_date is after end_date.")],
 qv=[("NETWORKDAYS vs a simple subtraction?", "NETWORKDAYS excludes weekends (and holidays you list); subtraction counts all days.")])

add(slug="pivot-tables-charts-slicers", title="Lesson 8: Pivot Tables, Pivot Charts and Slicers",
 intro="Pivot tables summarise thousands of rows in seconds without formulas. This lesson builds the pivots that power most Excel dashboards.",
 objectives=["Create a pivot table from an Excel Table", "Use Rows, Columns, Values and Filters areas", "Change value summaries (Sum, Count, Average, % of total)", "Group dates and add calculated fields", "Add a pivot chart, slicers and a timeline"],
 concept="""
**Steps:** click inside your Table > Insert > PivotTable > new sheet. Drag fields:
- **Rows / Columns**: the categories (region, month).
- **Values**: numbers to aggregate (Sum of revenue). Right-click > *Summarize Values By* (Sum, Count, Average, Max) or *Show Values As* (% of Grand Total, % of Column, Difference From).
- **Filters / Slicers**: restrict what the pivot shows. **Timeline**: slicer for dates.
- **Group**: right-click a date > Group > Months/Quarters/Years.
- **Calculated field**: PivotTable Analyze > Fields, Items & Sets > Calculated Field, e.g. `=profit/revenue`. (Margin %). Sum of ratios is wrong, so use calculated fields.
- Press **Refresh** (Alt+F5) after the data changes.
- **Pivot chart**: PivotTable Analyze > PivotChart; it follows the pivot.
- Check your pivot with a SUMIFS formula to be sure the numbers agree.""",
 importance="Pivots are the fastest way to explore data and are tested practically in interviews ('build a pivot of revenue by region and month').",
 example="Project 1: revenue by region (rows) and year (columns), filtered by category with a slicer, plus a pivot chart.",
 syntax="Pivot = Rows x Columns -> Values (aggregation), optionally filtered by Filters/Slicers",
 lines=[("Insert > PivotTable (source: tblSales)", "Creates a pivot from the Excel Table so it expands with the data."), ("Rows: region   Values: Sum of revenue", "Shows total revenue for each region."), ("Columns: category", "Adds a second dimension: region x category matrix."), ("Right-click a value > Show Values As > % of Row Total", "Turns amounts into category mix within each region."), ("Insert > Slicer > channel", "Adds buttons to filter the pivot by channel.")],
 verify=S + "print(s.pivot_table(index='region', values='revenue', aggfunc='sum').round(0))",
 task=f"In {WB}: build a pivot with Rows = category, Columns = region, Values = Sum of revenue, then Show Values As % of Row Total. Which region has the highest share of Electronics revenue?", sol="Insert > PivotTable > Rows: category; Columns: region; Values: Sum of revenue; Show Values As > % of Row Total. Read the Electronics row.", expl="Equivalent formula: =SUMIFS(revenue,category,\"Electronics\",region,R)/SUMIF(category,\"Electronics\",revenue).",
 ex_verify=S + "p=s[s.category=='Electronics'].groupby('region').revenue.sum(); print((p/p.sum()).round(4).sort_values(ascending=False))",
 mistakes=["Building the pivot on a range with blank rows or total rows.", "Forgetting to refresh.", "Summing percentages instead of using a calculated field.", "Dates not grouping because some cells are text."],
 practices=["Source = Excel Table.", "Keep each pivot on its own sheet; one 'Dashboard' sheet for visuals.", "Format values (number format on the field), not cells.", "Reconcile one number with SUMIFS."],
 qb=[("What are the four pivot areas?", "Filters, Columns, Rows, Values."), ("How do you refresh a pivot?", "Right-click > Refresh or Alt+F5.")],
 qi=[("How do you show months from a date field?", "Right-click a date in the pivot > Group > Months (and Years).")], qa=[("Why is average margin % wrong if you add margin to Values?", "It sums/averages row ratios; use a calculated field profit/revenue so the ratio is computed on totals.")],
 qv=[("What is a slicer?", "A visual filter control connected to one or more pivots."), ("How would you check a pivot is correct?", "Compare grand total with =SUM(source) and spot-check a cell with SUMIFS.")])

add(slug="power-query-and-cleaning-in-excel", title="Lesson 9: Power Query and Data Cleaning in Excel",
 intro="Power Query records your cleaning steps so they can be repeated with one click. It is the professional way to clean data in Excel and the same engine as Power BI.",
 objectives=["Load a CSV/Excel table into Power Query", "Apply steps: remove duplicates, fix types, split, replace, trim, fill down", "Merge and append queries", "Unpivot columns", "Load results to a worksheet or the data model"],
 concept="""
**Data > Get Data > From Text/CSV / From Workbook / From Table-Range** opens the Power Query Editor. Every action becomes a recorded step in *Applied Steps* (written in the M language).

Common transformations (Transform tab / right-click a column):
- **Use First Row as Headers**, **Change Type** (Whole Number, Decimal, Date, Text).
- **Trim / Clean / Capitalize Each Word**, **Replace Values** (e.g., 'N/A' -> null).
- **Remove Duplicates**, **Remove Rows** (top, blank, errors), **Remove Columns**.
- **Split Column** by delimiter, **Merge Columns**.
- **Fill Down** for blank group labels.
- **Add Column > Conditional Column / Custom Column** (`= [quantity] * [unit_price]`).
- **Merge Queries** = join (Left Outer, Inner...). **Append Queries** = stack tables (union).
- **Unpivot Columns** turns Jan/Feb/Mar columns into Month + Value rows.
- **Close & Load To...** table, connection only, or Data Model. Refresh later with Data > Refresh All.

Practice file: `15-PRACTICE-LAB/datasets/messy_sales.csv` (answer key lists every injected problem).""",
 importance="Cleaning by hand is slow and unrepeatable. Power Query makes monthly reports a refresh click and is expected in analyst jobs.",
 example="Every month finance sends a new CSV export. A query trims text, fixes dates, removes duplicates and appends it to history automatically.",
 syntax="M example: = Table.TransformColumnTypes(Source, {{\"order_date\", type date}, {\"quantity\", Int64.Type}})",
 lines=[("Data > Get Data > From Text/CSV > messy_sales.csv > Transform Data", "Open the messy file in the Power Query editor."), ("Home > Remove Rows > Remove Duplicates (select all columns)", "Deletes the 55 exact duplicate rows."), ("Transform > Format > Trim, then Capitalize Each Word on region", "Standardises the region spelling."), ("Select unit_price > Replace Values: 'Rs. ' -> '' and ',' -> ''; Change Type > Decimal", "Turns text prices into numbers."), ("Home > Close & Load", "Writes the cleaned table to a new sheet.")],
 verify="m=pd.read_csv(D+'messy_sales.csv'); print('rows before:',len(m)); print('rows after de-dup:',len(m.drop_duplicates())); print('region values after trim+title:', m.region.str.strip().str.title().nunique())",
 task="Clean `messy_sales.csv` fully in Power Query: duplicates, region case/spaces, text prices, dates in three formats, 'N/A' discounts, missing/impossible quantities. Write the M code of your final query in `my_solution.m`.", sol="Applied steps: Remove Duplicates -> Trim/Clean/Capitalize region -> Replace 'Rs. ' and ',' then Decimal -> Replace 'N/A' with null -> Change Type with Locale for dates -> Filter quantity > 0 and <= 20 (document outliers).", expl="Check against `07-DATA-CLEANING-AND-EDA/answers/messy_issue_log.md`.", ex_verify="print(open(D+'messy_issue_log.json').read()[:400])",
 mistakes=["Changing types before cleaning text (creates errors).", "Cleaning the loaded sheet by hand instead of in the query.", "Forgetting that dates in mixed formats need a locale and may need splitting by pattern."],
 practices=["One query per source; staging queries as connection only.", "Name steps clearly.", "Keep a raw copy untouched.", "Document row counts before and after."],
 qb=[("What is Power Query?", "A tool to import, clean and reshape data using recorded, repeatable steps."), ("What does Append do?", "Stacks rows of two tables; like UNION ALL.")],
 qi=[("Merge vs Append?", "Merge joins tables side by side on a key; Append stacks tables vertically.")], qa=[("A monthly file arrives with an extra column. How do you make the query robust?", "Avoid hard-coded column lists; select only needed columns by name and use 'Remove other columns'; handle missing columns with try/otherwise.")],
 qv=[("Why Power Query instead of formulas?", "Repeatable refresh, handles large data, steps are auditable, same skills in Power BI.")])

add(slug="dynamic-arrays-and-let", title="Lesson 10: Dynamic Arrays (FILTER, SORT, UNIQUE, SEQUENCE, LET)",
 intro="Dynamic array functions return many results that 'spill' into neighbouring cells, replacing many helper columns and array formulas. Available in Excel 365 and 2021+.",
 objectives=["Use UNIQUE, FILTER, SORT, SORTBY, SEQUENCE", "Understand spill ranges and the # operator", "Combine them for dynamic reports", "Use LET to name intermediate values"],
 concept="""
- `UNIQUE(range)` distinct list. `SORT(range, col, order)`. `FILTER(range, condition, [if_empty])`. `SEQUENCE(rows, [cols], [start], [step])`.
- A formula in one cell can fill many cells (the **spill range**). Refer to it with `A2#`.
- **LET(name1, value1, name2, value2, ..., calculation)** gives names to values so long formulas become readable and calculate once.
- Examples: `=SORT(UNIQUE(Data!D2:D5001))`; `=FILTER(Data!A2:Q5001, Data!D2:D5001="North")`; `=LET(r, Data!O2:O5001, SUM(r)/COUNT(r))`.
- Top-N: `=TAKE(SORT(...,-1),5)` (365 only) or `INDEX(SORT(...),SEQUENCE(5),)`.
- Not available in Excel 2016/2019: use pivots / classic formulas instead.""",
 importance="Modern interviews and teams on Microsoft 365 expect dynamic arrays; they remove many VLOOKUP/helper-column tricks.",
 example="Live 'distinct customers per region' list: `=UNIQUE(FILTER(customer_id, region=H2))`, counted with `=COUNTA(H3#)`.",
 syntax="=FILTER(array, include, [if_empty])\n=UNIQUE(array, [by_col], [exactly_once])\n=LET(name, value, ..., calculation)",
 lines=[("=SORT(UNIQUE(Data!$D$2:$D$5001))", "Alphabetical list of the five regions (spills down)."), ("=FILTER(Data!$A$2:$R$5001,Data!$I$2:$I$5001=\"Sports\",\"none\")", "All Sports lines; shows 'none' if empty."), ("=COUNTA(UNIQUE(Data!$C$2:$C$5001))", "Number of distinct customers in the sample."), ("=LET(r,Data!$O$2:$O$5001,AVERAGE(r)+2*STDEV.S(r))", "Named range r makes the formula short: upper outlier limit.")],
 verify=S + "print(sorted(s.region.unique())); print((s.category=='Sports').sum()); print(s.customer_id.nunique()); print(round(s.revenue.mean()+2*s.revenue.std(),2))",
 task=f"In {WB} (Excel 365): list the distinct sales reps sorted A-Z, and in the next column the revenue per rep using SUMIF on the spill (`H2#`).", sol="=SORT(UNIQUE(Data!$H$2:$H$5001))\n=SUMIF(Data!$H$2:$H$5001,T2#,Data!$O$2:$O$5001)   (T2 holds the UNIQUE spill)", expl="Referring to `T2#` makes the second formula spill to the same size.", ex_verify=S + "print(s.sales_rep.nunique()); print(s.groupby('sales_rep').revenue.sum().round(0).head(5))",
 mistakes=["Typing data in cells under a spilling formula (#SPILL!).", "Using dynamic functions in files shared with Excel 2016 users.", "Over-nesting LET."],
 practices=["Keep spill formulas on a dedicated sheet.", "Name important results with LET.", "Provide a classic-formula fallback if colleagues use older Excel."],
 qb=[("What is a spill range?", "The block of cells a dynamic array formula fills automatically."), ("What does #SPILL! mean?", "Something is blocking the spill range.")],
 qi=[("How do you count distinct values with dynamic arrays?", "=COUNTA(UNIQUE(range)).")], qa=[("Return the top 3 products by revenue using dynamic arrays.", "Aggregate with a pivot or UNIQUE+SUMIF, then =TAKE(SORTBY(names, totals, -1), 3).")],
 qv=[("What does LET do?", "Assigns names to calculations inside a formula, improving readability and speed.")])

add(slug="formula-auditing-and-what-if", title="Lesson 11: Formula Auditing and What-If Analysis",
 intro="Trust but verify: tools to trace errors, check logic and test scenarios, including Goal Seek, Data Tables and Scenario Manager.",
 objectives=["Trace precedents and dependents", "Use Evaluate Formula and error checking", "Interpret common errors (#N/A, #REF!, #VALUE!, #DIV/0!, #NAME?)", "Run Goal Seek, one- and two-variable Data Tables, Scenario Manager"],
 concept="""
**Formulas > Formula Auditing:** *Trace Precedents/Dependents* (arrows), *Show Formulas* (Ctrl+`), *Evaluate Formula* (step through), *Error Checking*, *Watch Window* (monitor key cells).

| Error | Usual cause |
|---|---|
| `#N/A` | lookup value not found |
| `#REF!` | deleted/invalid reference |
| `#VALUE!` | wrong data type (text in maths) or mismatched ranges |
| `#DIV/0!` | divide by zero or blank |
| `#NAME?` | misspelled function/name |
| `#SPILL!` | blocked dynamic array |

**What-If Analysis (Data tab):**
- **Goal Seek:** find the input that makes a formula hit a target (what discount gives Rs. 20 lakh profit?).
- **Data Table:** one or two inputs vs. result grid (profit at different prices and volumes).
- **Scenario Manager:** save named scenarios (Best/Base/Worst) and compare in a summary.""",
 importance="Spreadsheet errors cause real losses; auditing skills show seniority, and what-if analysis supports planning conversations.",
 example="Finance model: Goal Seek to find the break-even revenue where operating profit = 0.",
 syntax="Data > What-If Analysis > Goal Seek: Set cell = formula cell, To value = target, By changing = input cell",
 lines=[("Cell B1 = 1000000 (revenue), B2 = 0.34 (gross margin), B3 = 400000 (fixed costs), B4 = =B1*B2-B3", "Tiny profit model. Profit = 340000 - 400000 = -60000."), ("Data > What-If > Goal Seek: Set B4 to 0 by changing B1", "Excel finds the revenue where profit is zero."), ("Result: B1 becomes 1176470.59", "Break-even revenue = fixed costs / margin = 400000/0.34.")],
 verify="print(round(400000/0.34,2))",
 task="Build the model above for the Financial dataset: use 2025 fixed costs (salaries + rent) and gross margin% and Goal Seek the break-even revenue. Compare with the formula-based answer (Excel question 'Break-even revenue for 2025').", sol="Break-even = fixed costs / gross margin %. Goal Seek should converge to the same number.", expl="If both agree, your model logic is audited.", ex_verify="f=pd.read_csv(D+'financial_monthly.csv',parse_dates=['month']); d=f[f.month.dt.year==2025]; print(round((d.salaries.sum()+d.rent.sum())/(d.gross_profit.sum()/d.revenue.sum())))",
 mistakes=["Hard-coded numbers hidden inside formulas.", "Hiding errors with IFERROR instead of fixing the cause.", "Goal Seek on a cell that is a formula (must change a constant input)."],
 practices=["Separate Inputs, Calculations and Outputs.", "Add check cells (totals reconcile).", "Colour code inputs.", "Peer-review key models."],
 qb=[("What does #N/A mean?", "A lookup could not find the value.")], qi=[("When use Goal Seek vs Data Table?", "Goal Seek finds one input for a target; a Data Table shows results across many inputs.")],
 qa=[("Your total differs from the source by 12 rupees. How do you investigate?", "Reconcile by category with SUMIFS, check filtered/hidden rows, text-numbers, duplicates, rounding, and use Trace Precedents.")],
 qv=[("How do you make sure a model is correct?", "Check totals reconcile, test edge cases, trace precedents, peer review, document assumptions.")])

add(slug="excel-dashboards", title="Lesson 12: Building Excel Dashboards (KPI cards, charts, interactivity)",
 intro="A dashboard answers a manager's top questions on one screen. This lesson walks through the three dashboards in the `dashboards/` folder and shows how to extend them.",
 objectives=["Plan a dashboard from KPIs and questions", "Build KPI cards and formula-driven summary tables", "Choose the right chart for each question", "Add slicers, timelines and conditional formatting", "Apply layout and colour rules"],
 concept="""
**Design rules**
1. Start with 3-5 questions the user asks (How are we doing? Where? Who? When?).
2. **Top row = KPI cards** (big numbers with comparison). Middle = trends (line). Bottom = breakdowns (bar by category/region).
3. Use *bar* for comparisons, *line* for time, *pie/donut* only for 2-5 parts of a whole, *table with data bars* for exact values.
4. One colour for emphasis, grey for the rest; label axes and units (Rs., %).
5. No 3-D, no gridline clutter, no more than 6-7 visuals.

**Structure used here:** `Data` (source Table) -> `Calc` (SUMIFS/COUNTIFS summary tables) -> `Dashboard` (cards + charts). Pivot-based version: Pivot sheets -> Pivot charts -> slicers connected to all pivots.

**The three provided dashboards**
| File | Question set |
|---|---|
| `Dashboard_1_Sales.xlsx` | revenue, profit, margin, units, trend, region, category, channel |
| `Dashboard_2_HR.xlsx` | headcount, attrition, overtime effect, age mix, income by department |
| `Dashboard_3_Financial.xlsx` | revenue vs budget, gross and operating margin, margin by unit, mix |

Each has a `How-to-extend` sheet with pivot/slicer tasks.""",
 importance="Dashboards are what stakeholders see. A clean one is also the best portfolio piece for MIS/reporting roles.",
 example="Dashboard 1 answers: 'Is revenue growing? Which region and category drive it? Which channel is weak?' in 10 seconds.",
 syntax="KPI card: =SUM(revenue)   |   Margin: =SUM(profit)/SUM(revenue)   |   Chart data: =SUMIFS(revenue, region, A3)",
 lines=[("=SUM(Data!$O$2:$O$5001)", "Total revenue KPI."), ("=SUM(Data!$Q$2:$Q$5001)/SUM(Data!$O$2:$O$5001)", "Profit margin KPI (ratio of totals)."), ("=SUMIFS(Data!$O$2:$O$5001,Data!$D$2:$D$5001,A3)", "Region revenue for a chart table; A3 holds the region name."), ("Insert > Chart > Clustered Column, then Chart Design > Select Data", "Point the chart at the Calc table, not the raw data.")],
 verify=S + "print(round(s.revenue.sum())); print(round(s.profit.sum()/s.revenue.sum(),4)); print(round(s[s.region=='North'].revenue.sum()))",
 task="Open `dashboards/Dashboard_1_Sales.xlsx`. (1) Verify the KPI cards against a pivot table. (2) Add a Pivot + Slicer for Region and Channel. (3) Add a KPI 'Average revenue per order line' with conditional formatting that turns red below Rs. 2,000. (4) Write 3 insights and 1 recommendation in a text box.", sol="Insights example: Electronics drives most revenue; West and South lead; Website channel has lowest revenue per line -> test shipping offers.", expl="Insights must contain a number and an action.", ex_verify=S + "print(s.groupby('category').revenue.sum().sort_values(ascending=False).round(0).head(3))",
 mistakes=["Too many visuals and colours.", "Charts pointing at raw data (slow, hard to audit).", "No title/units/date range.", "Insights missing: the dashboard shows numbers but no message."],
 practices=["Reconcile every KPI to the source.", "Use consistent number formats.", "Add a 'last refreshed' note and data source.", "Test with a colleague: can they answer the key question in 10 seconds?"],
 qb=[("What goes at the top of a dashboard?", "The KPI cards (headline numbers).")], qi=[("Which chart for trend over time?", "Line (or column for few periods).")],
 qa=[("How do you make several pivots respond to one slicer?", "Right-click the slicer > Report Connections > tick all pivots (they must share the same data cache).")],
 qv=[("Walk me through a dashboard you built.", "Business question -> KPIs -> data model/calcs -> visuals -> insights -> action. Mention how you validated numbers."), ("How many visuals should a dashboard have?", "Usually 5-8; each should answer a distinct question.")])
