# Lesson 2: Git and GitHub, Jupyter, Colab, VS Code, DBeaver and Kaggle (Practical Setup)

> Module: 10-DATA-ANALYST-TOOLS | Lesson file: `02-git-github-and-environments.md`

## 1. Topic introduction
Install and use the supporting tools. Detailed Git/GitHub teaching continues in module 13.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Initialise a repo and make commits
- Push to GitHub
- Run Jupyter or Colab
- Connect DBeaver/VS Code to PostgreSQL
- Find datasets and notebooks on Kaggle

## 3. Prerequisites
None.

## 4. Concept explanation
**Git basics:** `git init`, `git add .`, `git commit -m "message"`, `git status`, `git log --oneline`, `git branch`, `git switch -c feature`, `git remote add origin URL`, `git push -u origin main`, `git pull`. **.gitignore** keeps junk and secrets out (`.venv/`, `*.pbix` if large, `.env`).
**Jupyter:** `pip install jupyterlab; jupyter lab`. **Google Colab:** colab.research.google.com - upload CSVs or mount Drive; free, no install.
**VS Code:** install Python and Jupyter extensions; open the repo folder; select the interpreter (.venv).
**DBeaver (free):** New connection -> PostgreSQL -> host localhost, port 5432, database shopsphere, user/password -> Test Connection; run SQL scripts, view ER diagrams.
**PostgreSQL setup:** install PostgreSQL, `createdb shopsphere`, then `03-SQL-FOR-DATA-ANALYSIS/database/build_db.sh`.
**Kaggle:** datasets, notebooks, free courses; always read licences. **Google Sheets:** `=QUERY(range, "select A, sum(C) group by A")`, `=IMPORTRANGE(url, range)`, `=ARRAYFORMULA()`, `=XLOOKUP()` also exists.

## 5. Why it is important
Employers expect a GitHub link and basic comfort with these tools.

## 6. Real-world business example
Commit each project step with a clear message so your history tells the story.

## 7. Syntax or formula
git add . && git commit -m "Add sales cleaning notebook" && git push

## 8. Step-by-step demonstration
**The code**

```python
import subprocess, tempfile, os
d = tempfile.mkdtemp()
run = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True).stdout.strip()
run('git', 'init', '-q')
open(os.path.join(d, 'README.md'), 'w').write('# Demo')
run('git', 'add', '.')
run('git', '-c', 'user.name=Demo', '-c', 'user.email=demo@example.com', 'commit', '-qm', 'Initial commit')
print(run('git', 'log', '--oneline'))
```

**Line by line**

| Line | What it does |
|---|---|
| `import subprocess, tempfile, os` | Demonstrate Git safely in a temp folder. |
| `d = tempfile.mkdtemp()` | Create a throwaway directory. |
| `run = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True).stdout.strip()` | Helper to run commands. |
| `run('git', 'init', '-q')` | Initialise a repository. |
| `open(os.path.join(d, 'README.md'), 'w').write('# Demo')` | Create a file. |
| `run('git', 'add', '.')` | Stage it. |
| `run('git', '-c', 'user.name=Demo', '-c', 'user.email=demo@example.com', 'commit', '-qm', 'Initial commit')` | Commit it. |
| `print(run('git', 'log', '--oneline'))` | Show the history (one commit). |

## 9. Practical exercise
Create a GitHub account, a repository called `data-analyst-portfolio`, and push this academy's folder 11-INDUSTRY-PROJECTS to it.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
3562429 Initial commit
```

## 11. Common mistakes
- Committing secrets.
- Huge binary files.
- Vague commit messages.

## 12. Best practices
- Commit small and often.
- Write README first.

## 13. Beginner questions
1. What does git commit do?

## 14. Intermediate questions
1. What is .gitignore?

## 15. Advanced questions
1. What is a branch?

## 16. Interview questions
1. Have you used GitHub?

## 17. Detailed solutions
**Practical exercise**

```text
git init; git add 11-INDUSTRY-PROJECTS; git commit -m 'Add projects'; git remote add origin <your-url>; git push -u origin main
```
Never commit passwords or API keys.

**Beginner questions**

1. Saves a snapshot of staged changes with a message.

**Intermediate questions**

1. A list of files Git should not track.

**Advanced questions**

1. An independent line of development.

**Interview questions**

1. Yes - describe your portfolio repo and READMEs.

## 18. Completion checklist
- [ ] I can initialise a repo and make commits
- [ ] I can push to GitHub
- [ ] I can run Jupyter or Colab
- [ ] I can connect DBeaver/VS Code to PostgreSQL
- [ ] I can find datasets and notebooks on Kaggle
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
