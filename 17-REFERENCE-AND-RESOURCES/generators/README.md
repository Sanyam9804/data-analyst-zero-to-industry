# Generators and build scripts

Everything in this repo that is data, a workbook, a notebook or an answer key was produced by code here so it can be reproduced and re-validated.

| Script | Produces |
|---|---|
| `phase1_skeleton.py` | folder skeleton, trackers (never overwrites existing files) |
| `datagen.py` (+ `datadict.py`) | all CSVs in `15-PRACTICE-LAB/datasets` |
| `build_excel.py`, `build_dashboards.py`, `excel_bank.py` | Excel practice/answer workbooks (formulas validated with the `formulas` engine), dashboards, markdown banks |
| `build_sql_bank.py` (+ `sql_*.py`), `build_sql_cases.py` | 236 SQL questions executed on PostgreSQL, case studies |
| `lessonlib.py` + `lessons_*.py` + `build_phase*.py` | the 18-part lessons, executing SQL/Python demos |
| `build_pbi_data.py`, `build_pbi.py` | Power BI star schema CSVs, M/DAX files, project guides, exercises |
| `build_phase5.py`, `build_phase7.py` | statistics and Python banks, notebooks (executed) |
| `build_projects_1_2.py`, `build_projects_3_8.py` | the 8 projects |
| `build_phase12.py` | interview bank + mock interview tool |
| `audit_repo.py` | final audit (structure, lesson format, links, counts) |

Re-run requirements: Python venv with `requirements.txt`, PostgreSQL with the `shopsphere` database (see `ACADEMY_DB`, `PGHOST`, `PGPORT`, `PGUSER` environment variables used by `lessonlib.py`).
