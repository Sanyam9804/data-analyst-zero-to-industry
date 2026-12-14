import lessonlib as L, excel_bank as EB, build_excel as BE
COUNTS = {n: len(fn(BE.make_c(EB.load(n)), EB.load(n))) for n, (_p, _t, fn) in EB.DATASET_DEFS.items()}
TOTAL = sum(COUNTS.values())
from lessons_excel import LESSONS
made = L.build_module(LESSONS)
L.write_index("02-EXCEL-FOR-DATA-ANALYSIS", "Level 2 - Excel for Data Analysis",
 f"Excel from absolute beginner to advanced analyst. 12 lessons, 7 practice workbooks ({TOTAL} exercises with separate answer workbooks), 3 dashboards.", made,
 extra=f"""## Practice files
| Dataset | Practice workbook | Answer workbook | Questions | Answer key (markdown) |
|---|---|---|---|---|
""" + "\n".join(f"| {n} | [workbook](workbooks/{p}_Practice.xlsx) | [workbook](workbooks/{p}_Answers.xlsx) | [list](exercises/{p}_questions.md) | [key](answers/{p}_answers.md) |" for n,(p,_,_) in __import__('excel_bank').DATASET_DEFS.items()) + """

## Dashboard projects
1. [Dashboard_1_Sales.xlsx](dashboards/Dashboard_1_Sales.xlsx)  2. [Dashboard_2_HR.xlsx](dashboards/Dashboard_2_HR.xlsx)  3. [Dashboard_3_Financial.xlsx](dashboards/Dashboard_3_Financial.xlsx)

## Validation status
- All {TOTAL} exercise formulas were evaluated with a spreadsheet engine on a 300-row sample of each dataset and matched pandas results exactly (build_excel.py).
- Dashboard KPIs were recalculated by the same engine with zero errors and matched pandas.
- Not validated in desktop Excel: pivot/slicer steps (instructions only), dynamic-array (365) lessons, chart appearance.
- The Answers workbooks contain live formulas plus a `Match?` column that turns OK/CHECK when you open them in Excel.
""")
L.update_tracker("EXCEL_TRACKER.md", "Excel Tracker", made, extra_rows="\n**Exercise banks (tick when done, record correct count)**\n\n" + "\n".join(f"- [ ] {n} dataset: ___ / {c} correct" for n,c in COUNTS.items()) + "\n- [ ] Dashboard 1   - [ ] Dashboard 2   - [ ] Dashboard 3\n")
print(len(made), "excel lessons")
