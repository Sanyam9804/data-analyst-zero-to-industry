# 2. GitHub Workflow

1. **Create a repository** on github.com (public for portfolio; add a README and licence).
2. **Clone:** `git clone https://github.com/<you>/<repo>.git`.
3. **Branch -> commit -> push -> Pull Request (PR) -> review -> merge.** Even working alone, using PRs shows professional habits.
4. **Issues** track tasks ("Add Power BI screenshots"); **Projects/Milestones** organise them.
5. **GitHub Pages** can publish an HTML report: put an `index.html` (e.g., exported notebook `jupyter nbconvert --to html`) in a `docs/` folder, then Settings -> Pages -> branch main /docs.
6. **Releases** can package a final dashboard (.pbix) or workbook.
7. **Profile README:** repo named exactly like your username with a README.md shows on your profile (see template).
8. **Pin** your 4-6 best repositories.
## Licences and data
Add a LICENSE (MIT for code). State the dataset source and licence in each README. Do not upload confidential employer data.
## Conflicts
If `git pull` reports a conflict, open the file, keep the right lines, remove `<<<<<<<` markers, `git add`, `git commit`.
