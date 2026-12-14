"""Compare your skills with a job description.
Usage: python jd_analyzer.py my_skills.txt jd.txt
my_skills.txt: one skill per line.  jd.txt: paste the job description text."""
import re, sys
from pathlib import Path
VOCAB = {"sql": ["sql", "postgresql", "mysql", "sql server", "joins", "window functions"], "excel": ["excel", "pivot", "vlookup", "xlookup", "power query", "macros", "vba"],
 "power bi": ["power bi", "dax", "power query"], "tableau": ["tableau"], "python": ["python", "pandas", "numpy", "matplotlib", "jupyter"], "statistics": ["statistics", "hypothesis", "a/b", "regression", "probability"],
 "etl": ["etl", "data pipeline", "data warehouse"], "cloud": ["aws", "azure", "gcp", "bigquery", "snowflake"], "communication": ["communication", "stakeholder", "presentation", "storytelling"],
 "reporting": ["mis", "reporting", "dashboard", "kpi", "reconciliation"], "git": ["git", "github"], "google sheets": ["google sheets", "gsheets"], "machine learning": ["machine learning", "scikit"]}
def found(text, terms): return any(t in f" {text.lower()} " for t in terms)
if len(sys.argv) < 3: sys.exit(__doc__)
mine = {l.strip().lower() for l in Path(sys.argv[1]).read_text().splitlines() if l.strip()}
jd = Path(sys.argv[2]).read_text()
need = [k for k, terms in VOCAB.items() if found(jd, terms)]
have = [k for k in need if any(k in m or m in k or found(m, VOCAB[k]) for m in mine)]
miss = [k for k in need if k not in have]
yrs = re.findall(r"(\d+)\s*(?:-|to)?\s*(\d+)?\s*\+?\s*years?", jd.lower())
print(f"Skills in JD: {need}\nYou match: {have}\nMissing: {miss}")
print(f"Fit score: {100*len(have)/max(1,len(need)):.0f}%")
if yrs: print("Experience mentions:", ["-".join(x for x in y if x) + " yrs" for y in yrs][:3], "(check the lower bound against your profile)")
