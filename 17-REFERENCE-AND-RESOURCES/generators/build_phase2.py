"""PHASE 2: render Level 1 lessons (runs the SQL/Python demos)."""
import lessonlib as L
from lessons_l1 import LESSONS
made = L.build_module(LESSONS)
L.write_index("01-DATA-ANALYTICS-FUNDAMENTALS", "Level 1 - Data Analytics Fundamentals",
    "What data is, what analysts do, the analytics lifecycle, the four types of analytics, BI, role comparison and analyst thinking. Covers all 23 Level-1 topics.", made,
    extra="## Topic coverage map\n| Topic | Lesson |\n|---|---|\n| 1 data, 4-7 data types | Lesson 1 |\n| 2-3 analytics and analyst role | Lesson 2 |\n| 8-14 lifecycle stages | Lesson 3 |\n| 15-18 descriptive/diagnostic/predictive/prescriptive | Lesson 4 |\n| 19-20 BI, data-driven decisions | Lesson 5 |\n| 21-23 role comparisons | Lesson 6 |\n| lifecycle in practice, analyst thinking | Lesson 7 |\n")
print(len(made), "lessons")
