import lessonlib as L
from lessons_sql import LESSONS
made = L.build_module(LESSONS)
L.write_index("03-SQL-FOR-DATA-ANALYSIS", "Level 3 - SQL for Data Analysis (PostgreSQL)",
 "SQL from zero to advanced on a realistic retail database. 9 lessons plus 236 executed practice questions (90 beginner, 86 intermediate, 60 advanced), interview questions and case studies.", made,
 extra="""## Practice database
```bash
cd 03-SQL-FOR-DATA-ANALYSIS/database
./build_db.sh shopsphere      # needs a running PostgreSQL and permission to create a database
psql -d shopsphere -c "SET search_path TO shop; SELECT COUNT(*) FROM orders;"
```
Tables: `departments, employees, customers, products, orders, sales, payments, inventory` plus view `sales_detail`. See `15-PRACTICE-LAB/datasets/DATA_DICTIONARY.md`.

## Question bank (separate files)
- Questions only: [questions/sql_questions.md](questions/sql_questions.md)
- Answer keys: [beginner](answers/sql_answers_beginner.md) | [intermediate](answers/sql_answers_intermediate.md) | [advanced](answers/sql_answers_advanced.md)
- Interview questions: [interview/sql_interview_questions.md](interview/sql_interview_questions.md)
- Business case studies: [case-studies/](case-studies/)

Every answer-key query was executed on PostgreSQL 18 when the repo was built and the displayed output is the real result.
""")
L.update_tracker("SQL_TRACKER.md", "SQL Tracker", made, extra_rows="\n**Question bank progress**\n\n- [ ] Beginner Q1-Q90: ___ / 90 correct\n- [ ] Intermediate Q91-Q176: ___ / 86 correct\n- [ ] Advanced Q177-Q236: ___ / 60 correct\n- [ ] Case studies 1-3\n")
print(len(made))
