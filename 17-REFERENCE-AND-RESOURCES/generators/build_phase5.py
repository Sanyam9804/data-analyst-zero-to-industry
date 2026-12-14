import lessonlib as L
from lessons_stats import LESSONS
from stats_bank import Q
made = L.build_module(LESSONS)
OUT = L.ROOT / "04-STATISTICS-AND-PROBABILITY"; (OUT/"exercises").mkdir(exist_ok=True); (OUT/"answers").mkdir(exist_ok=True)
qs = ["# Statistics Questions (questions only)\n\nUse Python (pandas, scipy) or Excel. Datasets: `15-PRACTICE-LAB/datasets/` (hr_attrition, churn, sales_flat). Answers: `../answers/statistics_answers.md`.\n"]
an = ["# Statistics Answer Key\n\nEvery numeric answer below was produced by running the shown code.\n"]
lvl = None
for n, (level, question, code, note) in enumerate(Q, 1):
    if level != lvl: qs.append(f"\n## {level}\n"); an.append(f"\n## {level}\n"); lvl = level
    out = L.run_py("from scipy import stats\n" + code)
    qs.append(f"{n}. {question}")
    an.append(f"**Q{n}. {question}**\n\n```python\n{code.strip()}\n```\nResult:\n```text\n{out}\n```\nInterpretation: {note}\n")
(OUT/"exercises"/"statistics_questions.md").write_text("\n".join(qs)+"\n"); (OUT/"answers"/"statistics_answers.md").write_text("\n".join(an))
L.write_index("04-STATISTICS-AND-PROBABILITY", "Level 4 - Statistics and Probability", f"Eight lessons covering descriptive statistics, probability, distributions, sampling, hypothesis testing, regression and A/B testing, plus {len(Q)} questions with executed answers.", made,
 extra=f"## Practice\n- [Questions](exercises/statistics_questions.md) ({len(Q)})\n- [Answer key](answers/statistics_answers.md)\n")
L.update_tracker("STATISTICS_TRACKER.md", "Statistics Tracker", made, extra_rows=f"\n- [ ] Question bank Q1-Q{len(Q)}: ___ / {len(Q)} correct\n")
print(len(made), "lessons", len(Q), "questions")
