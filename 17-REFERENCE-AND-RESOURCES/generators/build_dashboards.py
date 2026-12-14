"""PHASE 3b: three formula-driven Excel dashboards (KPI cards + 4 charts each) and Markdown exercise banks."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import DataBarRule, CellIsRule
from openpyxl.utils import get_column_letter as GL
import excel_bank as EB
import build_excel as BE

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "02-EXCEL-FOR-DATA-ANALYSIS" / "dashboards"
DARK = "1F3864"; ACC = "2E75B6"

def data_sheet(wb, name, df):
    BE.write_data(wb, name, df)

def rng(df, col):
    i = list(df.columns).index(col) + 1
    return f"Data!${GL(i)}$2:${GL(i)}${len(df)+1}"

def kpi(ws, cell, label, formula, fmt):
    ws[cell] = label; ws[cell].font = Font(color="FFFFFF", size=10); ws[cell].fill = PatternFill("solid", fgColor=DARK)
    r, c = ws[cell].row, ws[cell].column
    v = ws.cell(r + 1, c, formula); v.number_format = fmt; v.font = Font(bold=True, size=18, color=DARK)
    v.fill = PatternFill("solid", fgColor="DDEBF7"); v.alignment = Alignment(horizontal="center")
    ws[cell].alignment = Alignment(horizontal="center")
    ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + 1); ws.merge_cells(start_row=r + 1, start_column=c, end_row=r + 1, end_column=c + 1)

def table(calc, top, left, title, headers, rows):
    calc.cell(top, left, title).font = Font(bold=True)
    for j, h in enumerate(headers): 
        c = calc.cell(top + 1, left + j, h); c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=ACC)
    for i, row in enumerate(rows):
        for j, v in enumerate(row): calc.cell(top + 2 + i, left + j, v)
    return top + 1, top + 1 + len(rows)  # header row, last row

def chart(kind, calc, hdr, last, col_lab, cols_val, title, anchor, dash, w=15, h=7.5):
    ch = {"bar": BarChart, "line": LineChart, "pie": PieChart}[kind]()
    if kind == "bar": ch.type = "col"
    ch.title = title; ch.width, ch.height = w, h
    for cv in cols_val: ch.add_data(Reference(calc, min_col=cv, min_row=hdr, max_row=last), titles_from_data=True)
    ch.set_categories(Reference(calc, min_col=col_lab, min_row=hdr + 1, max_row=last))
    dash.add_chart(ch, anchor)

def new(name, df, title, subtitle):
    wb = Workbook(); dash = wb.active; dash.title = "Dashboard"; calc = wb.create_sheet("Calc"); data_sheet(wb, name, df)
    dash.sheet_view.showGridLines = False
    dash["A1"] = title; dash["A1"].font = Font(bold=True, size=20, color=DARK); dash["A2"] = subtitle; dash["A2"].font = Font(italic=True, color="595959")
    for col in range(1, 20): dash.column_dimensions[GL(col)].width = 11
    return wb, dash, calc

def notes(wb, lines):
    ws = wb.create_sheet("How-to-extend")
    for l in lines: ws.append([l])
    ws.column_dimensions["A"].width = 130

def sales_dash():
    df = EB.load("Sales"); df["month"] = df.order_date.dt.to_period("M").dt.to_timestamp()
    wb, dash, calc = new("Sales", df, "Sales Performance Dashboard", "Source: ShopSphere sales lines 2023-2025 (5,000-line sample). All numbers are live formulas on the Data sheet.")
    R = lambda c: rng(df, c)
    kpi(dash, "A4", "Total revenue (Rs.)", f"=SUM({R('revenue')})", "#,##0"); kpi(dash, "D4", "Total profit (Rs.)", f"=SUM({R('profit')})", "#,##0")
    kpi(dash, "G4", "Profit margin", f"=SUM({R('profit')})/SUM({R('revenue')})", "0.0%"); kpi(dash, "J4", "Units sold", f"=SUM({R('quantity')})", "#,##0")
    kpi(dash, "M4", "Avg revenue / line", f"=AVERAGE({R('revenue')})", "#,##0")
    months = pd.period_range("2023-01", "2025-12", freq="M")
    rows = [(m.to_timestamp().to_pydatetime(), f'=SUMIFS({R("revenue")},{R("month")},A{3+i})') for i, m in enumerate(months)]
    h, l = table(calc, 1, 1, "Monthly revenue", ["Month", "Revenue"], rows)
    for r in range(h + 1, l + 1): calc.cell(r, 1).number_format = "mmm-yy"
    chart("line", calc, h, l, 1, [2], "Monthly revenue", "A8", dash, 30, 7.5)
    regs = sorted(df.region.unique()); h2, l2 = table(calc, 1, 4, "By region", ["Region", "Revenue", "Profit"], [(r, f'=SUMIFS({R("revenue")},{R("region")},D{3+i})', f'=SUMIFS({R("profit")},{R("region")},D{3+i})') for i, r in enumerate(regs)])
    chart("bar", calc, h2, l2, 4, [5, 6], "Revenue and profit by region", "A24", dash)
    cats = sorted(df.category.unique()); h3, l3 = table(calc, 1, 8, "By category", ["Category", "Revenue"], [(r, f'=SUMIFS({R("revenue")},{R("category")},H{3+i})') for i, r in enumerate(cats)])
    chart("pie", calc, h3, l3, 8, [9], "Revenue share by category", "J24", dash)
    chs = sorted(df.channel.unique()); h4, l4 = table(calc, 1, 11, "By channel", ["Channel", "Revenue"], [(r, f'=SUMIFS({R("revenue")},{R("channel")},K{3+i})') for i, r in enumerate(chs)])
    chart("bar", calc, h4, l4, 11, [12], "Revenue by channel", "S24", dash, 12)
    calc.conditional_formatting.add(f"B{h+1}:B{l}", DataBarRule(start_type="min", end_type="max", color="5B9BD5"))
    notes(wb, ["Add interactivity: select the Data table > Insert > PivotTable > new sheet. Drag region/category to Rows, revenue to Values.",
               "Insert > Slicer on Region, Category and Channel; right-click each slicer > Report Connections to link all pivots.",
               "Insert > Timeline on order_date for date filtering.", "Pivot tables and slicers cannot be created by the file generator, so this is a manual 10-minute exercise (see Lesson 'Dashboards').",
               "The Calc sheet SUMIFS tables reference the helper column 'month' (first day of month) which is the last column of the Data sheet."])
    wb.save(OUT / "Dashboard_1_Sales.xlsx"); return df

def hr_dash():
    df = EB.load("HR"); df["left"] = (df.attrition == "Yes").astype(int); df["age_band"] = pd.cut(df.age, [0, 29, 39, 49, 120], labels=["<30", "30-39", "40-49", "50+"]).astype(str)
    wb, dash, calc = new("HR", df, "HR Analytics Dashboard", "Source: HR attrition dataset (1,500 employees, synthetic). Live formulas.")
    R = lambda c: rng(df, c)
    kpi(dash, "A4", "Headcount", f"=COUNTA({R('employee_id')})", "#,##0"); kpi(dash, "D4", "Attrition rate", f"=SUM({R('left')})/COUNTA({R('employee_id')})", "0.0%")
    kpi(dash, "G4", "Avg monthly income", f"=AVERAGE({R('monthly_income')})", "#,##0"); kpi(dash, "J4", "Avg tenure (yrs)", f"=AVERAGE({R('years_at_company')})", "0.0")
    kpi(dash, "M4", "Overtime share", f'=COUNTIF({R("overtime")},"Yes")/COUNTA({R("overtime")})', "0.0%")
    deps = sorted(df.department.unique())
    h, l = table(calc, 1, 1, "Attrition by department", ["Department", "Headcount", "Leavers", "Attrition %"], [(d, f'=COUNTIF({R("department")},A{3+i})', f'=SUMIFS({R("left")},{R("department")},A{3+i})', f"=C{3+i}/B{3+i}") for i, d in enumerate(deps)])
    for r in range(h + 1, l + 1): calc.cell(r, 4).number_format = "0.0%"
    chart("bar", calc, h, l, 1, [4], "Attrition rate by department", "A8", dash)
    h2, l2 = table(calc, 1, 6, "Overtime vs attrition", ["Overtime", "Headcount", "Attrition %"], [(o, f'=COUNTIF({R("overtime")},F{3+i})', f'=SUMIFS({R("left")},{R("overtime")},F{3+i})/G{3+i}') for i, o in enumerate(["No", "Yes"])])
    chart("bar", calc, h2, l2, 6, [8], "Attrition: overtime vs not", "J8", dash, 12)
    h3, l3 = table(calc, 1, 10, "Headcount by age band", ["Age band", "Headcount"], [(b, f'=COUNTIF({R("age_band")},J{3+i})') for i, b in enumerate(["<30", "30-39", "40-49", "50+"])])
    chart("pie", calc, h3, l3, 10, [11], "Age mix", "A24", dash, 11)
    h4, l4 = table(calc, 1, 13, "Avg income by department", ["Department", "Avg income"], [(d, f'=AVERAGEIFS({R("monthly_income")},{R("department")},M{3+i})') for i, d in enumerate(deps)])
    chart("bar", calc, h4, l4, 13, [14], "Average monthly income by department", "H24", dash, 17)
    calc.conditional_formatting.add(f"D3:D{l}", CellIsRule(operator="greaterThan", formula=["0.2"], fill=PatternFill("solid", bgColor="F8CBAD")))
    notes(wb, ["Extension tasks: add a gender split, a satisfaction (1-4) attrition table, and a PivotTable with a Department slicer.",
               "Helper columns 'left' (1/0) and 'age_band' are the last columns of the Data sheet."])
    wb.save(OUT / "Dashboard_2_HR.xlsx"); return df

def fin_dash():
    df = EB.load("Financial"); df["year"] = df.month.dt.year
    wb, dash, calc = new("Financial", df, "Financial Performance Dashboard", "Source: monthly P&L by business unit 2023-2025 (synthetic, INR). Live formulas.")
    R = lambda c: rng(df, c)
    kpi(dash, "A4", "Revenue (Rs.)", f"=SUM({R('revenue')})", "#,##0"); kpi(dash, "D4", "Gross margin", f"=SUM({R('gross_profit')})/SUM({R('revenue')})", "0.0%")
    kpi(dash, "G4", "Operating margin", f"=SUM({R('operating_profit')})/SUM({R('revenue')})", "0.0%"); kpi(dash, "J4", "Budget attainment", f"=SUM({R('revenue')})/SUM({R('budget_revenue')})", "0.0%")
    kpi(dash, "M4", "Marketing % revenue", f"=SUM({R('marketing')})/SUM({R('revenue')})", "0.0%")
    months = sorted(df.month.unique())
    h, l = table(calc, 1, 1, "Revenue vs budget", ["Month", "Revenue", "Budget"], [(pd.Timestamp(m).to_pydatetime(), f'=SUMIFS({R("revenue")},{R("month")},A{3+i})', f'=SUMIFS({R("budget_revenue")},{R("month")},A{3+i})') for i, m in enumerate(months)])
    for r in range(h + 1, l + 1): calc.cell(r, 1).number_format = "mmm-yy"
    chart("line", calc, h, l, 1, [2, 3], "Monthly revenue vs budget", "A8", dash, 30)
    bus = sorted(df.business_unit.unique())
    h2, l2 = table(calc, 1, 6, "Operating margin by unit", ["Unit", "Revenue", "Operating profit", "Op margin"], [(b, f'=SUMIFS({R("revenue")},{R("business_unit")},F{3+i})', f'=SUMIFS({R("operating_profit")},{R("business_unit")},F{3+i})', f"=H{3+i}/G{3+i}") for i, b in enumerate(bus)])
    for r in range(h2 + 1, l2 + 1): calc.cell(r, 9).number_format = "0.0%"
    chart("bar", calc, h2, l2, 6, [9], "Operating margin by business unit", "A24", dash)
    h3, l3 = table(calc, 1, 11, "Revenue by year", ["Year", "Revenue"], [(y, f'=SUMIFS({R("revenue")},{R("year")},K{3+i})') for i, y in enumerate([2023, 2024, 2025])])
    chart("bar", calc, h3, l3, 11, [12], "Revenue by year", "J24", dash, 11)
    h4, l4 = table(calc, 1, 14, "Revenue by unit", ["Unit", "Revenue"], [(b, f'=SUMIFS({R("revenue")},{R("business_unit")},N{3+i})') for i, b in enumerate(bus)])
    chart("pie", calc, h4, l4, 14, [15], "Revenue mix", "Q24", dash, 11)
    notes(wb, ["Extension tasks: add a variance (actual - budget) column and highlight negative months in red with conditional formatting.",
               "Add a Pivot with Year in Columns and Business Unit in Rows; add a slicer for Business Unit."])
    wb.save(OUT / "Dashboard_3_Financial.xlsx"); return df

def md_banks():
    qd = ROOT / "02-EXCEL-FOR-DATA-ANALYSIS" / "exercises"; ad = ROOT / "02-EXCEL-FOR-DATA-ANALYSIS" / "answers"
    qd.mkdir(parents=True, exist_ok=True); ad.mkdir(parents=True, exist_ok=True)
    total = 0
    for name, (prefix, title, fn) in EB.DATASET_DEFS.items():
        df = EB.load(name); items = fn(BE.make_c(df), df); total += len(items)
        q = [f"# {title}: {len(items)} Excel exercises\n\nWorkbook: `../workbooks/{prefix}_Practice.xlsx` (sheet `Data`; helper lists on `Lists`).\nAnswers are in `../answers/{prefix}_answers.md` and `../workbooks/{prefix}_Answers.xlsx`. Try first!\n"]
        a = [f"# {title}: answer key\n\nFormulas use ranges on the `Data` sheet exactly as in the practice workbook. Expected values were computed independently in pandas and every formula was evaluated by a spreadsheet engine on a 300-row sample and matched.\n"]
        for lvl in ("Beginner", "Intermediate", "Advanced"):
            q.append(f"\n## {lvl}\n"); a.append(f"\n## {lvl}\n")
            for i, it in enumerate(items, 1):
                if it["level"] != lvl: continue
                q.append(f"{i}. {it['q']}")
                ev = it["e"]; ev = f"{ev:,.4f}".rstrip("0").rstrip(".") if isinstance(ev, float) else (ev.strftime("%Y-%m-%d") if hasattr(ev, "strftime") else ev)
                a.append(f"**Q{i}. {it['q']}**\n\n- Formula: `{it['f']}`\n- Expected result: **{ev}**\n- Why it works: {it['why']}\n- Common mistake: {it['mist']}\n")
        (qd / f"{prefix}_questions.md").write_text("\n".join(q) + "\n", encoding="utf-8")
        (ad / f"{prefix}_answers.md").write_text("\n".join(a), encoding="utf-8")
    return total

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sales_dash(); hr_dash(); fin_dash()
    print("dashboards built;", md_banks(), "exercise questions exported")
