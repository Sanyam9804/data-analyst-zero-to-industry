import json, re
import lessonlib as L
from interview_bank import IB
OUT = L.ROOT / "12-INTERVIEW-PREPARATION"; (OUT / "question-bank").mkdir(parents=True, exist_ok=True); (OUT / "mock-interview").mkdir(exist_ok=True)
STOP = set("the a an and or of to in on for with is are be by as it that this from at your you can use used when how what which into than then them they their".split())
areas = {}
for q in IB:
    run = q.pop("run")
    q["practical"] = q["example"]
    if run:
        out = L.run_sql(run[1]) if run[0] == "sql" else L.run_py(run[1])
        q["practical"] += f"\n\n```{'sql' if run[0]=='sql' else 'python'}\n{run[1]}\n```\nResult (executed):\n```text\n{out}\n```"
    words = [w for w in re.findall(r"[a-zA-Z_]{5,}", q["ideal"].lower()) if w not in STOP]
    q["keywords"] = list(dict.fromkeys(words))[:8]
    areas.setdefault(q["area"], []).append(q)
fnames = {"Excel": "excel", "SQL": "sql", "Power BI": "powerbi", "Python": "python", "Statistics": "statistics", "Business & HR": "business_hr"}
n = 0
for area, qs in areas.items():
    md = [f"# {area} Interview Questions ({len(qs)})\n\nFor each question: difficulty, ideal answer, simple explanation, practical example, follow-ups, common mistakes. Practise answering OUT LOUD first. Code results were produced by running the code on the practice data.\n"]
    for k, q in enumerate(qs, 1):
        n += 1; q["id"] = f"{fnames[area]}-{k:02d}"
        md.append(f"## {area} Q{k}. {q['q']}\n**Difficulty:** {q['difficulty']}\n\n**Ideal answer:** {q['ideal']}\n\n**Simple explanation:** {q['simple']}\n\n**Practical example:** {q['practical']}\n\n**Follow-up questions:**\n" + "\n".join(f"- {f}" for f in q["follow"]) + f"\n\n**Common mistakes:** {q['mistakes']}\n")
    (OUT / "question-bank" / f"{fnames[area]}_interview.md").write_text("\n".join(md), encoding="utf-8")
(OUT / "question-bank" / "interview_bank.json").write_text(json.dumps([q for qs in areas.values() for q in qs], indent=1), encoding="utf-8")
# SQL interview file in the SQL module as promised
sql = (OUT / "question-bank" / "sql_interview.md").read_text(); (L.ROOT / "03-SQL-FOR-DATA-ANALYSIS" / "interview").mkdir(exist_ok=True)
(L.ROOT / "03-SQL-FOR-DATA-ANALYSIS" / "interview" / "sql_interview_questions.md").write_text(sql, encoding="utf-8")
(OUT / "mock-interview" / "SCORING_RUBRIC.md").write_text("""# Mock interview scoring (out of 10)

| Score | Meaning |
|---|---|
| 9-10 | Correct, structured, concise; includes an example or number; handles a follow-up |
| 7-8 | Correct and clear, minor gaps; no example or missed one key point |
| 5-6 | Partly correct; vague or disorganised; needs prompting |
| 3-4 | Significant gaps or misunderstandings |
| 0-2 | Incorrect or no answer |

Score on four criteria (2.5 points each): **Correctness**, **Structure** (answer first, then reasoning), **Example/evidence**, **Communication** (plain language, time under 2 minutes).
Interview readiness: average >= 7 in every area over at least 10 questions each.
""")
(OUT / "mock-interview" / "mock_interview.py").write_text('''"""One-question-at-a-time mock interview with scoring out of 10.
Usage:  python mock_interview.py [area]     areas: excel sql powerbi python statistics business_hr (default: mixed)
Flow: question -> you answer (type or just think) -> ideal answer revealed -> keyword hint score -> YOU enter a score 0-10
Results are appended to ../../15-PRACTICE-LAB/tracker/interview_log.csv (read by progress.py to refresh INTERVIEW_TRACKER.md)."""
import csv, json, random, sys, datetime
from pathlib import Path
HERE = Path(__file__).resolve().parent
bank = json.loads((HERE.parent / "question-bank" / "interview_bank.json").read_text())
log = HERE.parents[1] / "15-PRACTICE-LAB" / "tracker" / "interview_log.csv"
area = sys.argv[1] if len(sys.argv) > 1 else "mixed"
pool = [q for q in bank if area == "mixed" or q["id"].startswith(area)]
if not pool: sys.exit("Unknown area. Use: excel sql powerbi python statistics business_hr")
random.shuffle(pool); scores = []
print(f"Mock interview: {len(pool)} questions available. Type q to quit.\\n")
for k, q in enumerate(pool, 1):
    print(f"--- Question {k} [{q['area']} | {q['difficulty']}] ---\\n{q['q']}\\n")
    ans = input("Your answer (type, or press Enter after answering out loud): ")
    if ans.strip().lower() == "q": break
    hit = [w for w in q["keywords"] if w in ans.lower()]
    print("\\nIDEAL ANSWER:", q["ideal"], "\\nSimple:", q["simple"], "\\nFollow-ups to prepare:", "; ".join(q["follow"]), "\\nCommon mistakes:", q["mistakes"])
    if ans.strip(): print(f"Keyword hint: you used {len(hit)}/{len(q['keywords'])} key terms {hit}. (A hint only: score yourself honestly.)")
    s = input("Score yourself 0-10 (Correctness, Structure, Example, Communication; see SCORING_RUBRIC.md): ").strip()
    if s.lower() == "q": break
    try: sc = max(0, min(10, float(s)))
    except ValueError: sc = 0
    scores.append(sc); log.parent.mkdir(parents=True, exist_ok=True); new = not log.exists()
    with open(log, "a", newline="") as f:
        w = csv.writer(f); new and w.writerow(["date", "area", "id", "difficulty", "question", "score"])
        w.writerow([datetime.date.today(), q["area"], q["id"], q["difficulty"], q["q"], sc])
    print(f"Running average: {sum(scores)/len(scores):.1f}/10\\n")
if scores: print(f"Session average: {sum(scores)/len(scores):.1f}/10 over {len(scores)} questions")
''')
(OUT / "mock-interview" / "MOCK_INTERVIEW_SCRIPT.md").write_text("""# Mock interview with a friend or an AI assistant (one question at a time)

**Instruction to give an AI assistant:** "Act as a data analyst interviewer. Ask me ONE question at a time from the area I name. Wait for my answer. Then give a score out of 10 using the rubric (correctness, structure, example, communication), the ideal answer in 3 lines, and one follow-up question. Do not move on until I say 'next'. After 10 questions give my average and my 3 weakest topics."

## 45-minute full mock structure
1. 3 min: Tell me about yourself  2. 10 min: Excel (3 questions)  3. 15 min: SQL (live queries on the practice DB)  4. 7 min: Power BI/Python (2)  5. 5 min: Statistics (1)  6. 5 min: Project walkthrough and HR (2)
Log every score in `INTERVIEW_TRACKER.md` (or run `python mock_interview.py`).
""")
(OUT / "README.md").write_text(f"""# Interview Preparation

{n} interview questions with difficulty, ideal answer, simple explanation, practical example (code executed where relevant), follow-ups and common mistakes.

| Area | Questions | File |
|---|---|---|
""" + "\n".join(f"| {a} | {len(q)} | [question-bank/{fnames[a]}_interview.md](question-bank/{fnames[a]}_interview.md) |" for a, q in areas.items()) + """

## Mock interviews (one question at a time, scored /10)
- CLI: `python mock-interview/mock_interview.py sql` (areas: excel, sql, powerbi, python, statistics, business_hr; no argument = mixed)
- With a friend or an AI: [MOCK_INTERVIEW_SCRIPT.md](mock-interview/MOCK_INTERVIEW_SCRIPT.md)
- Rubric: [SCORING_RUBRIC.md](mock-interview/SCORING_RUBRIC.md)

Also see the SQL practice interview-style questions in `03-SQL-FOR-DATA-ANALYSIS/answers/` and project discussion questions in each project README.
""")
print(n, "interview questions")
