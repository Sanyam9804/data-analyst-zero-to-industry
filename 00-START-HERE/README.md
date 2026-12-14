# Start Here

Welcome. This academy takes you from zero to a job-ready junior Data Analyst through practice, not theory.

## How the repo works
1. Each module folder has `lessons/` (every lesson uses the same 18-part format: introduction, objectives, prerequisites, concept, why it matters, business example, syntax, step-by-step demo, exercise, expected output, common mistakes, best practices, beginner/intermediate/advanced/interview questions, detailed solutions, completion checklist).
2. **Questions and answers are in separate files.** Try first, then check.
3. A topic is complete **only after its practical exercise is done**. Track it with `15-PRACTICE-LAB/tracker/progress.py`.
4. Build the 8 projects in `11-INDUSTRY-PROJECTS` in order and publish them (module 13).

## Study plan (about 2 hours a day, ~6 months; adjust to your pace)
| Weeks | Focus |
|---|---|
| 1-3 | Level 1 fundamentals; Excel basics, formulas, lookups |
| 4-6 | Excel pivots, Power Query, dashboards; Project 1 |
| 7-12 | SQL (setup the DB, 90 beginner questions, joins, aggregates); statistics basics; Project 2 |
| 13-16 | SQL intermediate/advanced (CTEs, windows); Power BI; Project 3 |
| 17-20 | Python, pandas, visualisation; cleaning and EDA; Projects 4-5 |
| 21-24 | BI storytelling, advanced analytics; Projects 6-8 |
| 25-26+ | Interview practice, portfolio, resume, applications |

Daily routine: 30 min review (revision tracker) + 60 min new topic + 30 min practice. Weekly: one mock interview and one tracker review.

## Setup (all free)
1. **Python 3.10+** and packages: `python -m venv .venv`, activate, `pip install -r 17-REFERENCE-AND-RESOURCES/requirements.txt`, `jupyter lab`.
2. **PostgreSQL 13+** and a client (psql or DBeaver): `cd 03-SQL-FOR-DATA-ANALYSIS/database && ./build_db.sh shopsphere` (needs permission to create a database; if your server needs a password set `PGPASSWORD`/use `~/.pgpass`).
3. **Excel** (desktop 2019+ recommended; 365 for dynamic arrays) or Google Sheets for most exercises.
4. **Power BI Desktop** (free, Windows only; Mac users: Windows VM, cloud PC or the Service in the browser).
5. **Git** and a GitHub account.
Regenerate any dataset exactly: `python 17-REFERENCE-AND-RESOURCES/generators/datagen.py`.

## What was validated and what was not
See [BUILD_PROGRESS.md](../BUILD_PROGRESS.md). In short: SQL answers, Python answers, notebooks, Excel formulas (spreadsheet engine) and the SQL project pipeline were executed; Power BI assets (guides, M, DAX) could **not** be opened in Power BI Desktop and are labelled as such.

## If you get stuck
Re-read the lesson's "Common mistakes", check the answer key for *one* hint, then re-attempt without copying. Write down what you learned in `DAILY_PROGRESS.md`.
