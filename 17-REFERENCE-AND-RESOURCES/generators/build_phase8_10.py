import json, subprocess, lessonlib as L
from lessons_l7_9 import LESSONS
meta = {
 "07-DATA-CLEANING-AND-EDA": ("Level 7 - Data Cleaning and EDA", "A professional cleaning workflow, three intentionally messy datasets with an answer key, and EDA/communication skills."),
 "08-BUSINESS-INTELLIGENCE": ("Level 8 - Business Intelligence and Storytelling", "KPIs, requirements, business analyses and turning numbers into recommendations."),
 "09-ADVANCED-ANALYTICS": ("Level 9 - Advanced Analytics", "Cohorts, RFM, churn modelling, forecasting, regression and experimentation. Machine learning stays optional; see the analyst vs data scientist section."),
 "10-DATA-ANALYST-TOOLS": ("Level 10 - Industry Tools", "Which tools are essential or optional and how to set up Git/GitHub, Jupyter, Colab, VS Code, DBeaver and Kaggle."),
}
for mod, specs in LESSONS.items():
    made = L.build_module(specs); t, b = meta[mod]; L.write_index(mod, t, b, made); print(mod, len(made))
