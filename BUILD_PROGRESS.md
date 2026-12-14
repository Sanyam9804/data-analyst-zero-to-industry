# Build Progress

Each phase is updated here after it is finished. If a session is interrupted, resume
from the first phase that is not marked DONE.

| Phase | Name | Status |
|---|---|---|
| 1 | Repository setup | DONE |
| 2 | Data analytics fundamentals | DONE |
| 3 | Excel | DONE |
| 4 | SQL | DONE |
| 5 | Statistics | DONE |
| 6 | Power BI | DONE |
| 7 | Python | DONE |
| 8 | Data cleaning and EDA | DONE |
| 9 | Business intelligence | DONE |
| 10 | Advanced analytics | DONE |
| 11 | Industry projects | DONE |
| 12 | Interview preparation | DONE |
| 13 | Portfolio and job preparation | DONE |
| 14 | Final audit | DONE |

## Phase notes

- **Phase 2 (DONE)**: 7 lessons in the 18-part format; SQL/Python demo outputs are real executions. Datasets: 19 CSV files from datagen.py (seed 42).
- **Phase 3 (DONE)**: 12 lessons; 7 practice + 7 answer workbooks (216 exercises, all formulas evaluated on 300-row samples and matched pandas); 3 formula-driven dashboards with charts (KPIs matched pandas, 0 errors). Not validated in desktop Excel: pivots/slicers/dynamic arrays/chart looks.
- **Phase 4 (DONE)**: 9 lessons; practice database (build_db.sh + verify checks pass); 236 SQL questions (90/86/60) executed on PostgreSQL 18 with real outputs; 3 case studies. SQL interview file is created in Phase 12.
- **Phase 5 (DONE)**: 8 lessons; 59 statistics questions with executed answers and interpretations (scipy/pandas).
- **Phase 6 (DONE)**: 8 lessons; 56 exercises (numeric answers computed in Python); 4 project guides with python-computed checksums; star-schema CSVs; M and DAX files. NOT validated in Power BI Desktop (unavailable); no .pbix produced.
- **Phase 7 (DONE)**: 10 lessons; 111 Python exercises with executed answers; 7 notebooks executed top-to-bottom with no errors (nbconvert).
- **Phase 8 (DONE)**: 5 lessons; 3 messy datasets with injected-issue log; reference cleaning solutions (cleaning_solutions.py) produce clean CSVs and a cleaning log.
- **Phase 9 (DONE)**: 4 BI lessons (KPIs, business analyses, retention/marketing/funnel analytics, storytelling) with executed demos.
- **Phase 10 (DONE)**: 5 advanced-analytics lessons (cohort, RFM, churn + logistic regression, forecasting, regression/experiments/analyst-vs-scientist); executed with scikit-learn/statsmodels.
- **Phase 8 (DONE)**: Assignments + check_cleaning.py + answer key README added.
- **Phase 11 (DONE)**: 8 projects. Notebooks (4,5,6,7,8) executed; Project 1 Excel solution workbook built; Project 2: 34 SQL queries executed; Project 8 SQL pipeline executed and its clean table matched the independent pandas cleaning (1,449 rows). Power BI .pbix files NOT produced (guides + checksums only).
- **Phase 12 (DONE)**: 85 interview questions across 6 areas (code examples executed), JSON bank, mock_interview.py CLI, rubric and script.
- **Phase 13 (DONE)**: Portfolio/GitHub module (6 guides + templates) and 14-JOB-PREPARATION (13 modules, JD analyzer tool tested, application tracker, templates).

- **Phase 14 (DONE)**: `audit_repo.py` passes all checks (structure, 70 lessons x 18 sections, links, counts, 19 workbooks open, 12 notebooks executed without errors, 41 Python files compile). Report: `17-REFERENCE-AND-RESOURCES/AUDIT_REPORT.md`.

## Known gaps and honest limits (pending work)
1. **Power BI:** no `.pbix` files and no Power BI Desktop validation. Guides, M scripts, DAX files and Python-computed checksums are provided. Screenshots of Power BI/Excel dashboards are not included (Python chart images are).
2. **Excel:** all 216 formulas were evaluated with a Python spreadsheet engine on 300-row samples and matched pandas; they were **not** opened in desktop Excel. Pivot tables, slicers, dynamic-array (365) steps and chart appearance are instructions only. Dashboards are formula-driven (SUMIFS) with openpyxl charts.
3. **Lessons are grouped:** 70 lessons cover the ~300 topics in the brief (e.g., all text functions in one lesson). Each lesson has the full 18-part format, but a few topics (Tableau, Google Sheets) are short practical notes without executed output.
4. **Datasets are synthetic** (no public dataset redistributed); some relationships are intentionally simple (e.g., customer names and gender are independent random draws).
5. **Validation environment:** SQL ran on PostgreSQL 18; Python 3.14 with pandas 3.x. Other versions may print slightly different formats.
6. Interview answers and job-prep advice are general guidance, not guarantees of employment or salary.
