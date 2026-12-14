# 06. Job Description Analysis and Eligibility Checking

**Step 1 - Split the JD:** (a) must-have skills, (b) nice-to-have, (c) responsibilities, (d) eligibility (degree, years, location, notice period, graduation year), (e) company/domain.
**Step 2 - Match:** run `python tools/jd_analyzer.py my_skills.txt jd.txt` (one skill per line in my_skills.txt; paste the JD in jd.txt). It reports matched and missing keywords from a data-analyst skill vocabulary and a fit score.
**Step 3 - Eligibility checklist:** degree and stream acceptable? graduation year? experience band (0-1 yr OK?) location/relocation? work mode? language? bond/shift? CTC range stated? If you meet ~60-70% of the must-haves and all hard eligibility rules, apply.
**Step 4 - Decide and tailor:** fit >= 60%: apply with tailored bullets. 40-60%: apply if a referral exists or you can close the gap in 2 weeks. < 40%: skip and add the missing skills to your plan.
**Red flags:** payment requested; vague company; "data analyst" role that is actually sales/telecalling; unrealistic stack for a fresher; no company website.
