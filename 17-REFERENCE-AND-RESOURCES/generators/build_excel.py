"""PHASE 3a: build Excel practice + answer workbooks and validate formulas.
Usage: python build_excel.py [--validate-only]"""
import sys, datetime as dt
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as GL
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.formula import ArrayFormula
import excel_bank as EB
from datadict import DD

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "02-EXCEL-FOR-DATA-ANALYSIS"
HDR = PatternFill("solid", fgColor="1F4E78"); HF = Font(bold=True, color="FFFFFF")
DDKEY = {"Employee": "employees", "Sales": "sales_flat", "Customer": "customers_profile", "Retail": "retail_store_daily",
         "HR": "hr_attrition", "Financial": "financial_monthly", "Ecommerce": "ecommerce_sessions"}
LISTS = {"Customer": {"A": ("segment",)}, "Retail": {"A": ("category",)}, "HR": {"A": ("department",)}, "Financial": {"A": ("business_unit",), "C": ("month",)},
         "Ecommerce": {"A": ("channel",)}, "Sales": {"A": ("region",), "B": ("category",), "C": ("channel",)}, "Employee": {"A": ("department",)}}

def lists_for(name, df):
    out = {}
    for col, (field,) in LISTS[name].items():
        vals = sorted(df[field].unique()) if field != "month" else sorted(df[field].unique())
        out[col] = (field, list(vals))
    return out

def make_c(df):
    n = len(df); cols = list(df.columns)
    return lambda col: f"Data!${GL(cols.index(col)+1)}$2:${GL(cols.index(col)+1)}${n+1}"

def py(v):
    if isinstance(v, pd.Timestamp): return v.to_pydatetime()
    if pd.isna(v) if not isinstance(v, (list, str)) else False: return None
    if hasattr(v, "item"): return v.item()
    return v

def write_data(wb, name, df):
    ws = wb.create_sheet("Data")
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append([py(v) for v in row])
    for ci, col in enumerate(df.columns, 1):
        ws.column_dimensions[GL(ci)].width = max(12, min(28, len(col) + 4))
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            for r in range(2, len(df) + 2): ws.cell(r, ci).number_format = "yyyy-mm-dd"
    ws.freeze_panes = "A2"
    tab = Table(displayName=f"tbl{name}", ref=f"A1:{GL(len(df.columns))}{len(df)+1}")
    tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tab)

def write_lists(wb, name, df):
    ws = wb.create_sheet("Lists")
    for col, (field, vals) in lists_for(name, df).items():
        ws[f"{col}1"] = field; ws[f"{col}1"].font = Font(bold=True)
        for i, v in enumerate(vals, 2):
            ws[f"{col}{i}"] = py(pd.Timestamp(v)) if field == "month" else v
            if field == "month": ws[f"{col}{i}"].number_format = "yyyy-mm-dd"
        ws.column_dimensions[col].width = 22

def readme(wb, name, title, df, kind):
    ws = wb.active; ws.title = "README"
    desc, cols = DD[DDKEY[name]]
    lines = [f"{title} - {kind}", "", desc, f"Rows: {len(df):,}   Columns: {len(df.columns)}   Currency: INR   Synthetic, reproducible, CC0 licence.", "",
             "How to use: work in a COPY. Put your formula/answer in the Questions sheet (or next to the data). Do not look at the Answers workbook until you try.",
             "Sheets: Data (an Excel Table), Lists (helper lists used by array questions), " + ("Questions" if kind == "Practice" else "Answers"), "", "DATA DICTIONARY"]
    for l in lines: ws.append([l])
    ws.append(["Column", "Type", "Meaning"])
    for c in ws[ws.max_row]: c.font = HF; c.fill = HDR
    for col in df.columns:
        ws.append([col, str(df[col].dtype).replace("64", "").replace("datetime", "date"), cols.get(col, "Helper column added for practice" if col == "month_num" else "")])
    ws["A1"].font = Font(bold=True, size=14); ws.column_dimensions["A"].width = 28; ws.column_dimensions["B"].width = 12; ws.column_dimensions["C"].width = 70

def is_array(it): return "array" in it["q"].lower() or "Ctrl+Shift" in it["why"]

def fmt_expected(v):
    if isinstance(v, float): return round(v, 6)
    return v

def build(name, outdir=OUT / "workbooks"):
    prefix, title, fn = EB.DATASET_DEFS[name]
    df = EB.load(name); c = make_c(df); items = fn(c, df)
    outdir.mkdir(parents=True, exist_ok=True)
    # practice
    wb = Workbook(); readme(wb, name, title, df, "Practice"); write_data(wb, name, df); write_lists(wb, name, df)
    ws = wb.create_sheet("Questions"); ws.append(["#", "Level", "Question", "Your formula", "Your answer"])
    for x in ws[1]: x.font = HF; x.fill = HDR
    for i, it in enumerate(items, 1): ws.append([i, it["level"], it["q"], None, None])
    for col, w in zip("ABCDE", (5, 14, 90, 45, 20)): ws.column_dimensions[col].width = w
    for r in range(2, len(items) + 2): ws.cell(r, 3).alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    wb.save(outdir / f"{prefix}_Practice.xlsx")
    # answers
    wb = Workbook(); readme(wb, name, title, df, "Answers"); write_data(wb, name, df); write_lists(wb, name, df)
    ws = wb.create_sheet("Answers")
    ws.append(["#", "Level", "Question", "Formula", "Live result (recalculates)", "Expected (checked in Python)", "Match?", "Why it works", "Common mistake"])
    for x in ws[1]: x.font = HF; x.fill = HDR
    for i, it in enumerate(items, 1):
        r = i + 1
        ws.cell(r, 1, i); ws.cell(r, 2, it["level"]); ws.cell(r, 3, it["q"])
        fc = ws.cell(r, 4, it["f"]); fc.data_type = "s"
        if is_array(it): ws[f"E{r}"] = ArrayFormula(f"E{r}", it["f"])
        else: ws.cell(r, 5, it["f"])
        ev = py(pd.Timestamp(it["e"])) if isinstance(it["e"], (dt.datetime, pd.Timestamp)) else it["e"]
        ws.cell(r, 6, fmt_expected(ev))
        if isinstance(ev, dt.datetime):
            ws.cell(r, 5).number_format = ws.cell(r, 6).number_format = "yyyy-mm-dd"
        ws.cell(r, 7, f'=IF(ISNUMBER(F{r}),IF(ABS(E{r}-F{r})<=0.0001*MAX(1,ABS(F{r})),"OK","CHECK"),IF(E{r}=F{r},"OK","CHECK"))')
        ws.cell(r, 8, it["why"]); ws.cell(r, 9, it["mist"])
        for cc in (3, 4, 8, 9): ws.cell(r, cc).alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEFGHI", (5, 13, 55, 60, 20, 20, 9, 55, 45)): ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
    wb.save(outdir / f"{prefix}_Answers.xlsx")
    return items

def validate(name, n=300):
    """Evaluate every formula with the `formulas` engine on a 300-row sample and compare with pandas."""
    import formulas, tempfile, math
    prefix, title, fn = EB.DATASET_DEFS[name]
    df = EB.load(name)
    if len(df) > n: df = df.sample(n, random_state=1).sort_values(list(df.columns)[:2]).reset_index(drop=True) if name != "Financial" else df
    c = make_c(df); items = fn(c, df)
    wb = Workbook(); wb.active.title = "README"; write_data(wb, name, df); write_lists(wb, name, df)
    ws = wb.create_sheet("T")
    for i, it in enumerate(items, 1): ws.cell(i, 1, it["f"])
    tmp = Path(tempfile.mkdtemp()) / "v.xlsx"; wb.save(tmp)
    model = formulas.ExcelModel().loads(str(tmp)).finish(); sol = model.calculate()
    res = []
    for i, it in enumerate(items, 1):
        key = [k for k in sol if k.upper().endswith(f"'[V.XLSX]T'!A{i}")]
        got = None
        if key:
            v = sol[key[0]].value; got = v[0][0] if hasattr(v, "__len__") and len(v) else v
        exp = it["e"]; ok = False
        try:
            if isinstance(exp, (dt.datetime, pd.Timestamp)): exp = (pd.Timestamp(exp) - pd.Timestamp("1899-12-30")).days
            if isinstance(exp, str): ok = str(got) == exp
            else: ok = math.isclose(float(got), float(exp), rel_tol=1e-6, abs_tol=1e-6)
        except Exception: ok = False
        res.append((i, ok, got, exp, it["q"][:60]))
    return res

if __name__ == "__main__":
    only = "--validate-only" in sys.argv
    allbad = {}
    for name in EB.DATASET_DEFS:
        if not only:
            items = build(name); print(name, len(items), "questions written")
        r = validate(name); bad = [x for x in r if not x[1]]
        print(f"  validated {len(r)-len(bad)}/{len(r)}")
        for b in bad: print("   FAIL", b)
        allbad[name] = bad
