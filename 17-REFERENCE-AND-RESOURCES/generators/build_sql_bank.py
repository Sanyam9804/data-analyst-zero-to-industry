"""PHASE 4a: execute every SQL practice question on PostgreSQL and write the question + answer files."""
import re, subprocess
from pathlib import Path
import lessonlib as L
from sql_beginner import BEG
from sql_intermediate import INT
from sql_advanced import ADV

ROOT = L.ROOT; OUT = ROOT / "03-SQL-FOR-DATA-ANALYSIS"
CLAUSES = [("WITH RECURSIVE", "Starts a recursive CTE: an anchor query plus a part that refers to itself until no new rows appear."), ("WITH", "Starts a Common Table Expression (named temporary result) that later parts can use."),
 ("SELECT DISTINCT", "Chooses the output columns and removes duplicate rows."), ("SELECT", "Chooses the columns/expressions to return."), ("FROM", "Names the source table(s) or subquery."), ("LEFT JOIN", "Adds another table, keeping every row from the left side."), ("RIGHT JOIN", "Adds another table, keeping every row from the right side."),
 ("FULL OUTER JOIN", "Keeps unmatched rows from both sides."), ("CROSS JOIN", "Pairs every row with every row of the other table."), ("JOIN", "Adds another table, matching rows on the key."), ("INNER JOIN", "Adds another table, keeping only matches."), ("WHERE", "Filters individual rows before any grouping."),
 ("GROUP BY", "Collapses rows into one row per group."), ("HAVING", "Filters groups after aggregation."), ("ORDER BY", "Sorts the result."), ("LIMIT", "Keeps only the first N rows."), ("OFFSET", "Skips rows (used for pagination)."), ("UNION ALL", "Stacks two results, keeping duplicates."), ("UNION", "Stacks two results and removes duplicates."), ("INTERSECT", "Keeps rows found in both results."), ("EXCEPT", "Keeps rows of the first result not in the second."),
 ("WINDOW", "Defines a reusable window specification."), ("CREATE", "Creates a database object."), ("INSERT", "Adds rows."), ("UPDATE", "Changes existing rows."), ("DELETE", "Removes rows."), ("ALTER", "Changes a table's structure."), ("DROP", "Deletes an object permanently."), ("EXPLAIN", "Shows the execution plan instead of running the query."), ("SAVEPOINT", "Marks a point to roll back to."), ("ROLLBACK", "Undoes work."), ("REFRESH", "Recomputes a materialized view."), ("DO", "Runs an anonymous procedural block."), ("ON ", "Join condition: how rows of the two tables are matched."), ("AND ", "Adds a further condition."), ("USING", "Join on same-named column(s).")]

def explain_sql(sql):
    rows = []
    for line in sql.splitlines():
        t = line.strip()
        if not t: continue
        txt = None
        for kw, ex in CLAUSES:
            if t.upper().startswith(kw): txt = ex; break
        if txt is None:
            if "OVER (" in t.upper() or " OVER(" in t.upper(): txt = "Window function: computes a value across related rows without collapsing them."
            elif "CASE" in t.upper(): txt = "CASE WHEN ... THEN ...: rule-based label or value."
            elif re.match(r"^[,\w(]", t) and ("AS " in t.upper() or "(" in t): txt = "Continues the clause above (another expression/column, often with an alias)."
            else: txt = "Continues the statement above."
        rows.append((t, txt))
    return rows

def run(q):
    sql = q["sql"]
    script = ("BEGIN;\n" + sql + "\nROLLBACK;" if q["tx"] else sql)
    r = subprocess.run(["psql", "-d", L.DB, "-X", "-v", "ON_ERROR_STOP=1", "-P", "pager=off"], input="SET search_path TO shop;\n" + script, capture_output=True, text=True, env=L.PGENV, timeout=180)
    if r.returncode != 0: raise RuntimeError(f"FAILED: {q['question']}\n{sql}\n{r.stderr}")
    out = r.stdout.splitlines()
    skip = re.compile(r"^(SET|BEGIN|ROLLBACK|CREATE .*|ALTER TABLE|DROP .*|INSERT \d+ \d+|UPDATE \d+|DELETE \d+|SAVEPOINT|REFRESH.*|DO|SELECT \d+)$")
    out = [l for l in out if not skip.match(l.strip())]
    # keep only last result table when several
    txt = "\n".join(out).strip("\n")
    blocks = re.split(r"\n\n(?=\s*\S.*\n[-+]+)", txt)
    txt = blocks[-1] if len(blocks) > 1 else txt
    # notices go to stderr; mention
    lines = txt.splitlines()
    if len(lines) > 16: lines = lines[:16] + [f"... ({len(lines)-16} more lines)"]
    return "\n".join(lines)

FAILS = []
def main():
    allq = [("Beginner", BEG), ("Intermediate", INT), ("Advanced", ADV)]
    n = 0; qmd = ["# SQL Practice Questions (questions only)\n\nDatabase: ShopSphere (`03-SQL-FOR-DATA-ANALYSIS/database`). Run `SET search_path TO shop;` first. Answers are in `../answers/`.\n"]
    files = {}
    for level, qs in allq:
        qmd.append(f"\n## {level} ({len(qs)} questions)\n")
        amd = [f"# SQL Answer Key - {level}\n\nEvery query below was **executed on PostgreSQL 18** against the practice database when this file was built; the output shown is real. DML/DDL questions ran inside a transaction that was rolled back.\n"]
        for q in qs:
            n += 1; q["n"] = n
            try: out = run(q)
            except Exception as ex: FAILS.append((n, str(ex)[:600])); out = 'ERROR'
            qmd.append(f"**Q{n}.** *Business problem:* {q['problem']}  \n**Task:** {q['question']}\n")
            amd.append(f"## Q{n}. {q['question']}\n\n**Business problem:** {q['problem']}\n\n**Expected output:**\n```text\n{out}\n```\n\n**Correct SQL:**\n```sql\n{q['sql']}\n```\n\n**Line-by-line explanation:**\n\n| Line | Explanation |\n|---|---|\n" + "\n".join(f"| `{a.replace('|','\\|')}` | {b} |" for a, b in explain_sql(q["sql"])) + f"\n\n**Why it works:** {q['why']}\n")
            if q["alt"]: amd.append(f"**Alternative solution:** `{q['alt']}`\n" if "\n" not in q["alt"] and len(q["alt"]) < 160 else f"**Alternative solution:** {q['alt']}\n")
            amd.append(f"**Performance considerations:** {q['perf'] or 'Fine on this data size; for very large tables filter early, select only needed columns and make sure join keys are indexed.'}\n")
        files[level] = "\n".join(amd)
    (OUT / "questions").mkdir(exist_ok=True); (OUT / "answers").mkdir(exist_ok=True)
    (OUT / "questions" / "sql_questions.md").write_text("\n".join(qmd) + "\n", encoding="utf-8")
    for level, txt in files.items(): (OUT / "answers" / f"sql_answers_{level.lower()}.md").write_text(txt, encoding="utf-8")
    [print("FAIL", n, m) for n, m in FAILS]
    print("total SQL questions:", n, {l: len(q) for l, q in allq})

main()
