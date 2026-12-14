"""Learning tracker. Keeps progress in progress.json and updates the tracker .md files.
Commands (run from anywhere):
  python progress.py status                         overall counts from all tracker files
  python progress.py done EXCEL "Lesson 4"          mark the lesson row complete (needs the practical exercise done!) and schedule revisions
  python progress.py score SQL 90 72                record exercises done / correct for a module (SQL, EXCEL, PYTHON, POWERBI, STATISTICS)
  python progress.py day "SQL joins" 2 10 8 "window functions"   add a DAILY_PROGRESS row: topic hours done correct weak-spot
  python progress.py interview                      rebuild INTERVIEW_TRACKER.md from interview_log.csv
  python progress.py revise                         list revisions due today
A topic is complete only when its practical assessment is done: `done` asks you to confirm."""
import csv, datetime as dt, json, re, sys
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; DB = Path(__file__).with_name("progress.json")
FILES = {"EXCEL": "EXCEL_TRACKER.md", "SQL": "SQL_TRACKER.md", "POWERBI": "POWERBI_TRACKER.md", "PYTHON": "PYTHON_TRACKER.md", "STATISTICS": "STATISTICS_TRACKER.md"}
def load(): return json.loads(DB.read_text()) if DB.exists() else {"done": {}, "scores": {}, "revisions": []}
def save(d): DB.write_text(json.dumps(d, indent=1))
def status():
    print(f"{'Tracker':12}{'ticked':>8}{'total':>8}")
    for k, f in FILES.items():
        t = (ROOT / f).read_text(); on = len(re.findall(r"\[x\]", t)); off = len(re.findall(r"\[ \]", t)); print(f"{k:12}{on:>8}{on+off:>8}")
    d = load(); print("Scores:", d["scores"] or "none yet"); print("Completed topics:", sum(len(v) for v in d["done"].values()))
def done(key, topic):
    key = key.upper(); p = ROOT / FILES[key]; lines = p.read_text().splitlines(); hit = False
    for i, l in enumerate(lines):
        if l.startswith("|") and topic.lower() in l.lower() and "[ ]" in l:
            if input(f"Row: {l[:80]}...\nDid you COMPLETE the practical exercise/assessment for this topic? (yes/no) ").strip().lower() != "yes": print("Not marked. Finish the practical assessment first."); return
            lines[i] = l.replace("[ ]", "[x]"); hit = True; break
    if not hit: print("No matching open row."); return
    p.write_text("\n".join(lines) + "\n"); d = load(); d["done"].setdefault(key, []).append(topic)
    today = dt.date.today(); due = [str(today + dt.timedelta(days=n)) for n in (1, 3, 7, 14, 30)]
    d["revisions"] += [{"date": x, "topic": f"{key}: {topic}"} for x in due]; save(d)
    r = ROOT / "REVISION_TRACKER.md"; txt = r.read_text().rstrip() + "\n" + f"- {topic} ({key}): revise on " + ", ".join(due) + "\n"; r.write_text(txt); print("Marked complete; revision dates added to REVISION_TRACKER.md")
def score(key, n, c):
    d = load(); d["scores"][key.upper()] = {"exercises_done": int(n), "correct": int(c), "accuracy_%": round(100 * int(c) / max(1, int(n)), 1)}; save(d); print(d["scores"][key.upper()])
def day(topic, hrs, n, c, weak="", tomorrow=""):
    p = ROOT / "DAILY_PROGRESS.md"; p.write_text(p.read_text().rstrip() + f"\n| {dt.date.today()} | {topic} | {hrs} | {n} | {c} | {weak} | {tomorrow} |\n"); print("Added to DAILY_PROGRESS.md")
def interview():
    f = Path(__file__).with_name("interview_log.csv")
    if not f.exists(): print("No interview_log.csv yet. Run the mock interview first."); return
    rows = list(csv.DictReader(f.open())); by = defaultdict(list)
    for r in rows: by[r["area"]].append(float(r["score"]))
    t = ["# Interview Tracker\n", "Interview readiness = average mock score by area. Target: 7/10 or more in every area over at least 10 questions.\n", "| Area | Questions practised | Avg score /10 | Ready? |", "|---|---|---|---|"]
    for a in ["Excel", "SQL", "Power BI", "Python", "Statistics", "Business & HR"]:
        s = by.get(a, []); avg = round(sum(s) / len(s), 1) if s else "-"; t.append(f"| {a} | {len(s)} | {avg} | {'yes' if s and len(s) >= 10 and sum(s)/len(s) >= 7 else 'not yet'} |")
    weak = sorted(rows, key=lambda r: float(r["score"]))[:5]; t += ["", "## Weakest questions (revise these)"] + [f"- [{r['area']}] {r['question']} ({r['score']})" for r in weak]
    t += ["", "## Mock interview log", "| Date | Area | Question | Score |", "|---|---|---|---|"] + [f"| {r['date']} | {r['area']} | {r['question']} | {r['score']} |" for r in rows[-30:]]
    (ROOT / "INTERVIEW_TRACKER.md").write_text("\n".join(t) + "\n"); print("INTERVIEW_TRACKER.md updated")
def revise():
    d = load(); today = str(dt.date.today()); due = [r for r in d["revisions"] if r["date"] <= today]
    print("Due for revision:" if due else "Nothing due today."); [print(" -", r["topic"], "(", r["date"], ")") for r in due]
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__)
    elif a[0] == "status": status()
    elif a[0] == "done": done(a[1], a[2])
    elif a[0] == "score": score(a[1], a[2], a[3])
    elif a[0] == "day": day(*a[1:])
    elif a[0] == "interview": interview()
    elif a[0] == "revise": revise()
    else: print(__doc__)
