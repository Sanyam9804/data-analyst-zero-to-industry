"""One-question-at-a-time mock interview with scoring out of 10.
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
print(f"Mock interview: {len(pool)} questions available. Type q to quit.\n")
for k, q in enumerate(pool, 1):
    print(f"--- Question {k} [{q['area']} | {q['difficulty']}] ---\n{q['q']}\n")
    ans = input("Your answer (type, or press Enter after answering out loud): ")
    if ans.strip().lower() == "q": break
    hit = [w for w in q["keywords"] if w in ans.lower()]
    print("\nIDEAL ANSWER:", q["ideal"], "\nSimple:", q["simple"], "\nFollow-ups to prepare:", "; ".join(q["follow"]), "\nCommon mistakes:", q["mistakes"])
    if ans.strip(): print(f"Keyword hint: you used {len(hit)}/{len(q['keywords'])} key terms {hit}. (A hint only: score yourself honestly.)")
    s = input("Score yourself 0-10 (Correctness, Structure, Example, Communication; see SCORING_RUBRIC.md): ").strip()
    if s.lower() == "q": break
    try: sc = max(0, min(10, float(s)))
    except ValueError: sc = 0
    scores.append(sc); log.parent.mkdir(parents=True, exist_ok=True); new = not log.exists()
    with open(log, "a", newline="") as f:
        w = csv.writer(f); new and w.writerow(["date", "area", "id", "difficulty", "question", "score"])
        w.writerow([datetime.date.today(), q["area"], q["id"], q["difficulty"], q["q"], sc])
    print(f"Running average: {sum(scores)/len(scores):.1f}/10\n")
if scores: print(f"Session average: {sum(scores)/len(scores):.1f}/10 over {len(scores)} questions")
