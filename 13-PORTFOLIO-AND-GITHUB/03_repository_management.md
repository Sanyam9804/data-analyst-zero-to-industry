# 3. Repository Management and Documenting Analytical Workflows

## Recommended structure (one repo per project, or one portfolio repo with folders)
```
project-name/
  README.md           <- start here
  data/               <- raw (read-only), processed
  sql/                <- numbered scripts: 01_staging.sql, 02_clean.sql ...
  notebooks/          <- 01_cleaning.ipynb, 02_eda.ipynb
  dashboards/         <- .pbix/.xlsx + exported PDF/PNG
  images/             <- screenshots used in README
  reports/            <- final report / slides
  docs/               <- data dictionary, assumptions, decisions
```
## Document the workflow
- **Data dictionary** (column, type, meaning).  - **Assumptions log** ("N/A discount treated as 0").  - **Cleaning log** (rule -> rows affected).  - **KPI definitions.**  - **How to reproduce** (install, run order).  - **Decision log** with dates.
## Hygiene checklist
- [ ] README renders correctly  - [ ] No secrets or personal data  - [ ] Notebooks run top to bottom (Restart & Run All)  - [ ] Outputs cleared or kept consistently  - [ ] Screenshots included  - [ ] Licence + data attribution  - [ ] Meaningful commits  - [ ] Folder and file names clear (no `final_v2_new.xlsx`)
## Notebook tips
Use Markdown headings and short explanations between cells; end with "Findings and recommendations". Export a clean HTML copy for people who will not run it.
