# 5. Publishing Dashboards and Presenting Business Insights

## What you can publish where
| Asset | How | Notes |
|---|---|---|
| Power BI | Screenshots + PDF export in the repo; the .pbix in Releases; "Publish to web" only for non-sensitive synthetic data (it makes the report public) | Check your organisation's policy before publishing anything |
| Excel | .xlsx in the repo + screenshots | Do not include confidential data |
| Jupyter | `jupyter nbconvert --to html notebook.ipynb`, host with GitHub Pages | |
| Tableau Public | Free public hosting | Data becomes public |
| Looker Studio | Free, shareable link | Good for Google Sheets/CSV |
## Presenting insights (10-minute walkthrough)
1. Problem and decision (1 min)  2. Data and quality issues (1 min)  3. Method in one slide (1 min)  4. Three findings with charts (4 min)  5. Recommendation, impact, risks (2 min)  6. Questions (1 min).
Practice out loud, time yourself, and prepare answers for: "How did you validate this?", "What are the limits?", "What would you do next?".
## Screenshot tips
Hide personal info; use a 1920x1080 view; capture each page; name files `01_overview.png`; add short captions.
