"""PHASE 14: final audit. Exit code 1 if any check fails.  python audit_repo.py"""
import json, re, py_compile, sys
from pathlib import Path
import nbformat
from openpyxl import load_workbook
ROOT = Path(__file__).resolve().parents[2]; res = []; bad = []
def check(name, ok, detail=""): res.append((name, ok, detail)); (not ok) and bad.append(name)
# structure
req = ["README.md", "ROADMAP.md", "BUILD_PROGRESS.md", "DAILY_PROGRESS.md", "PROJECT_TRACKER.md", "INTERVIEW_TRACKER.md", "LICENSE", "EXCEL_TRACKER.md", "SQL_TRACKER.md", "POWERBI_TRACKER.md", "PYTHON_TRACKER.md", "STATISTICS_TRACKER.md", "REVISION_TRACKER.md"]
mods = ["00-START-HERE", "01-DATA-ANALYTICS-FUNDAMENTALS", "02-EXCEL-FOR-DATA-ANALYSIS", "03-SQL-FOR-DATA-ANALYSIS", "04-STATISTICS-AND-PROBABILITY", "05-POWER-BI", "06-PYTHON-FOR-DATA-ANALYSIS", "07-DATA-CLEANING-AND-EDA", "08-BUSINESS-INTELLIGENCE", "09-ADVANCED-ANALYTICS", "10-DATA-ANALYST-TOOLS", "11-INDUSTRY-PROJECTS", "12-INTERVIEW-PREPARATION", "13-PORTFOLIO-AND-GITHUB", "14-JOB-PREPARATION", "15-PRACTICE-LAB", "16-CHEAT-SHEETS", "17-REFERENCE-AND-RESOURCES"]
check("top-level files", all((ROOT / f).exists() for f in req), str([f for f in req if not (ROOT / f).exists()]))
check("module folders", all((ROOT / m).is_dir() for m in mods), str([m for m in mods if not (ROOT / m).is_dir()]))
# lesson format
lessons = [p for p in ROOT.glob("*/lessons/*.md")]; badl = []
for p in lessons:
    t = p.read_text(); heads = re.findall(r"^## (\d+)\. ", t, re.M)
    if heads != [str(i) for i in range(1, 19)] or len(t) < 3000: badl.append(p.name)
check(f"{len(lessons)} lessons follow the 18-part format and are substantial", not badl, str(badl))
# empty files / placeholders
small = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and p.suffix in (".md", ".py", ".sql") and p.stat().st_size < 40 and ".git" not in p.parts]
check("no empty placeholder files", not small, str(small))
ph = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*.md") if re.search(r"\bTODO\b|lorem ipsum|coming soon|\bTBD\b", p.read_text(), re.I) and "audit" not in p.name.lower()]
check("no TODO/placeholder text in markdown", not ph, str(ph[:5]))
# links
broken = []
for p in ROOT.rglob("*.md"):
    if ".git" in p.parts: continue
    if "templates" in p.parts: continue
    for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", p.read_text()):
        l = m.group(1).split("#")[0]
        if not l or re.match(r"^(https?:|mailto:)", l) or l.startswith("<") : continue
        if not (p.parent / l).exists(): broken.append(f"{p.relative_to(ROOT)} -> {l}")
check("relative markdown links resolve", not broken, str(broken[:8]) + (f" (+{len(broken)-8} more)" if len(broken) > 8 else ""))
# counts
cnt = lambda f, pat: len(re.findall(pat, (ROOT / f).read_text(), re.M))
sqlq = sum(cnt(f"03-SQL-FOR-DATA-ANALYSIS/answers/sql_answers_{l}.md", r"^## Q\d+\.") for l in ("beginner", "intermediate", "advanced"))
check("SQL questions >= 200", sqlq >= 200, str(sqlq))
xl = sum(len(re.findall(r"^\d+\. ", p.read_text(), re.M)) for p in (ROOT / "02-EXCEL-FOR-DATA-ANALYSIS/exercises").glob("*.md"))
check("Excel exercises >= 100 (30-50 per dataset target: see detail)", xl >= 100, f"{xl} total; per dataset " + str([len(re.findall(r'^\d+\. ', p.read_text(), re.M)) for p in sorted((ROOT / '02-EXCEL-FOR-DATA-ANALYSIS/exercises').glob('*.md'))]))
py_n = cnt("06-PYTHON-FOR-DATA-ANALYSIS/exercises/python_exercises.md", r"^\d+\. "); check("Python exercises >= 100", py_n >= 100, str(py_n))
st_n = cnt("04-STATISTICS-AND-PROBABILITY/exercises/statistics_questions.md", r"^\d+\. "); check("Statistics questions >= 50", st_n >= 50, str(st_n))
pb_n = cnt("05-POWER-BI/exercises/powerbi_exercises.md", r"^\d+\. "); check("Power BI exercises >= 50", pb_n >= 50, str(pb_n))
projs = sorted((ROOT / "11-INDUSTRY-PROJECTS").glob("project-0*")); check("8 projects with README", len(projs) == 8 and all((p / "README.md").exists() for p in projs), str(len(projs)))
secs = ["Problem statement", "Dataset", "Business requirements", "Data dictionary", "Data cleaning steps", "SQL scripts", "Python notebooks", "Excel workbook", "Dashboard", "Business insights", "Final report", "Interview discussion questions"]
check("every project README has the 12 required sections", all(all(s in (p / "README.md").read_text() for s in secs) for p in projs))
ib = json.loads((ROOT / "12-INTERVIEW-PREPARATION/question-bank/interview_bank.json").read_text()); check("interview bank complete fields", all(q["ideal"] and q["simple"] and q["follow"] and q["mistakes"] and q["difficulty"] for q in ib), f"{len(ib)} questions")
# workbooks
wbs = list((ROOT / "02-EXCEL-FOR-DATA-ANALYSIS").rglob("*.xlsx")) + list((ROOT / "11-INDUSTRY-PROJECTS").rglob("*.xlsx")); okw = 0
for w in wbs:
    try: load_workbook(w, read_only=True).sheetnames; okw += 1
    except Exception as e: check(f"workbook opens {w.name}", False, str(e))
check(f"{len(wbs)} workbooks open", okw == len(wbs))
# notebooks
nbs = list(ROOT.rglob("*.ipynb")); errs = []
for n in nbs:
    nb = nbformat.read(n, 4)
    if any(o.get("output_type") == "error" for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", [])): errs.append(n.name)
    if not any(c.cell_type == "code" and c.get("outputs") for c in nb.cells): errs.append(n.name + " (no outputs)")
check(f"{len(nbs)} notebooks executed without errors", not errs, str(errs))
# python compiles
pyf = [p for p in ROOT.rglob("*.py") if ".venv" not in p.parts]; ce = []
for p in pyf:
    try: compile(p.read_text(), str(p), "exec")
    except Exception as e: ce.append(p.name)
check(f"{len(pyf)} python files compile", not ce, str(ce))
out = ["# Audit report\n", "Run: `python 17-REFERENCE-AND-RESOURCES/generators/audit_repo.py`\n", "| Check | Result | Detail |", "|---|---|---|"] + [f"| {n} | {'PASS' if ok else 'FAIL'} | {d} |" for n, ok, d in res]
(ROOT / "17-REFERENCE-AND-RESOURCES" / "AUDIT_REPORT.md").write_text("\n".join(out) + "\n")
print("\n".join(f"{'PASS' if ok else 'FAIL'}  {n}  {d}" for n, ok, d in res)); sys.exit(1 if bad else 0)
