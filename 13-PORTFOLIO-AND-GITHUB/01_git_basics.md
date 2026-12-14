# 1. Git Basics

Git records snapshots of your project so you can go back, compare and collaborate. GitHub hosts Git repositories online.

## Setup (once)
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```
## The daily loop
```bash
git init                      # start tracking a folder (once)
git status                    # what changed?
git add notebooks/ README.md  # stage specific files (avoid 'git add .' until .gitignore is set)
git commit -m "Clean sales data and add cleaning log"
git log --oneline             # history
git diff                      # unstaged changes
```
## Branches
```bash
git switch -c add-churn-analysis   # create and move to a branch
git switch main
git merge add-churn-analysis
```
## Remote
```bash
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main       # first push
git pull                      # get changes
```
## Good commit messages
Imperative, specific: "Add RFM segmentation notebook", not "update". One logical change per commit.
## .gitignore
```
.venv/
__pycache__/
.ipynb_checkpoints/
.DS_Store
.env
*.pbix.bak
```
Never commit passwords, API keys, personal data or very large files (>50 MB). Use sample data and link to the source.
## Practice (assessment)
1. Create a repo `data-analyst-portfolio`. 2. Add one project folder with README. 3. Make three commits with clear messages. 4. Push. 5. Open the repo in a private browser window and check what a recruiter sees.
