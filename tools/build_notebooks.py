#!/usr/bin/env python3
"""Generates the Colab notebooks in ../notebooks/ (plain JSON, no dependencies).

Every code cell is a `%%bash` cell: exactly the commands you would type in a terminal.
Each bash cell starts with `cd` because Colab runs every %%bash cell in a fresh shell.
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "notebooks"
REPO = "alessandrosebastianelli/git-handbook"


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(True)}


def sh(text):
    body = "%%bash\n" + text.strip("\n")
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": body.splitlines(True)}


def notebook(cells):
    return {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": []},
            "kernelspec": {"name": "python3", "display_name": "Python 3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def save(name, cells):
    for i, c in enumerate(cells):
        c["id"] = "c%02d" % i
    (OUT / name).write_text(json.dumps(notebook(cells), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


BADGE = ("[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]"
         "(https://colab.research.google.com/github/%s/blob/main/notebooks/%%s)" % REPO)

HOWTO = """
**How to use:** run each cell with `Shift + Enter`, from top to bottom, and read the text in between.
Cells starting with `%%bash` are *terminal commands*: the same ones you type on your own computer.
Everything happens in a temporary sandbox: your files and your GitHub account are untouched.
You can re-run any cell; each exercise starts by cleaning its own sandbox folder.
"""

SETUP = sh("""
# Tell Git who you are (stored only on this temporary machine)
git config --global user.name "Colab Learner"
git config --global user.email "learner@example.org"
git config --global init.defaultBranch main
git config --global pull.rebase false
git --version
""")

# ---------------------------------------------------------------- 01
save("01_first_repo.ipynb", [
    md("# 01 · Your first repository\n\n" + BADGE % "01_first_repo.ipynb" + "\n" + HOWTO +
       "\nGuide: [02 · First steps](../02-first-steps/README.md)"),
    md("## 0. Introduce yourself to Git"),
    SETUP,
    md("## 1. Create a project folder and turn it into a repository\n\n`git init` creates the hidden `.git` folder, where the history lives."),
    sh("""
rm -rf ~/sandbox/first-repo
mkdir -p ~/sandbox/first-repo
cd ~/sandbox/first-repo
git init
ls -a
"""),
    md("## 2. Create a file and look at the situation\n\n`git status` is your best friend. *Untracked* means Git sees the file but doesn't track it yet."),
    sh("""
cd ~/sandbox/first-repo
echo "# My notes" > notes.md
git status
"""),
    md("## 3. Stage, then commit\n\n`git add` puts the file in the waiting room (staging area). Look at how `git status` changes."),
    sh("""
cd ~/sandbox/first-repo
git add notes.md
git status
"""),
    sh("""
cd ~/sandbox/first-repo
git commit -m "Add first notes"
git log --oneline
"""),
    md("## 4. Change something and see exactly what changed\n\n`+` = added line, `-` = removed line."),
    sh("""
cd ~/sandbox/first-repo
echo "First idea: compare two datasets." >> notes.md
git status --short
git diff
"""),
    sh("""
cd ~/sandbox/first-repo
git add notes.md
git commit -m "Add first idea"
git log --oneline
"""),
    md("## 5. Tell Git what to ignore\n\nTemporary files, huge data and secrets must not be tracked. List them in `.gitignore`."),
    sh("""
cd ~/sandbox/first-repo
printf "*.tmp\\n*.nc\\n.DS_Store\\n" > .gitignore
echo "scratch" > scratch.tmp
git status --short
echo "--- scratch.tmp is not listed: Git ignores it ---"
git add .gitignore
git commit -m "Add .gitignore"
"""),
    md("## 6. Undo a mistake\n\nWe ruin the file on purpose, then bring it back as in the last commit.\n⚠️ `git restore` throws the edits away for good."),
    sh("""
cd ~/sandbox/first-repo
echo "OOPS, I deleted everything" > notes.md
echo "--- file now: ---"
cat notes.md
git restore notes.md
echo "--- after git restore: ---"
cat notes.md
"""),
    md("## 7. Read the history"),
    sh("""
cd ~/sandbox/first-repo
git log --oneline --stat
"""),
    md("## Your turn\n\nCreate a file `todo.md` with three lines, add it, commit it with a message of your own, then check the history with `git log --oneline`. Write your commands below."),
    sh("""
cd ~/sandbox/first-repo
# your commands here
"""),
    md("Next: [02 · Branches and merge](02_branches_and_merge.ipynb)"),
])

# ---------------------------------------------------------------- 02
save("02_branches_and_merge.ipynb", [
    md("# 02 · Branches and merge\n\n" + BADGE % "02_branches_and_merge.ipynb" + "\n" + HOWTO +
       "\nGuide: [03 · Working solo](../03-working-solo/README.md)"),
    md("## 0. Setup and a starting repository"),
    SETUP,
    sh("""
rm -rf ~/sandbox/branches
mkdir -p ~/sandbox/branches
cd ~/sandbox/branches
git init
echo "# Report" > report.md
git add report.md
git commit -m "Start report"
echo "Draft title" >> report.md
git commit -am "Add draft title"
git log --oneline
"""),
    md("## 1. Create a branch and work on it\n\n`git switch -c <name>` creates a branch **and** moves to it. The commit below lands on the branch only."),
    sh("""
cd ~/sandbox/branches
git switch -c feature/intro
echo "## Introduction" >> report.md
git commit -am "Add introduction"
git log --oneline --graph --all
"""),
    md("## 2. `main` didn't notice\n\nSwitch back: the introduction disappears from the file (it lives on the branch)."),
    sh("""
cd ~/sandbox/branches
git switch main
echo "--- report.md on main: ---"
cat report.md
git switch feature/intro
echo "--- report.md on feature/intro: ---"
cat report.md
git switch main
"""),
    md("## 3. Merge (the easy case)\n\nNobody touched `main` meanwhile, so Git just moves the label forward: a *fast-forward*."),
    sh("""
cd ~/sandbox/branches
git merge feature/intro
git log --oneline --graph --all
"""),
    md("## 4. Merge when both lines of work moved\n\nNow `feature/methods` gets a commit, **and** `main` gets a commit on another file. Git must join them with a *merge commit*.\n(`--no-edit` accepts the default message; a notebook can't open an editor.)"),
    sh("""
cd ~/sandbox/branches
git switch -c feature/methods
echo "## Methods" >> report.md
git commit -am "Add methods"
git switch main
echo "Meeting on Friday" > notes.md
git add notes.md
git commit -m "Add meeting note"
git merge --no-edit feature/methods
git log --oneline --graph --all
"""),
    md("## 5. Tidy up merged branches"),
    sh("""
cd ~/sandbox/branches
git branch -d feature/intro feature/methods
git branch
"""),
    md("## 6. An experiment that failed\n\nBranches are free: try something, throw it away. `main` never knew."),
    sh("""
cd ~/sandbox/branches
git switch -c exp/bad-idea
echo "nonsense" >> report.md
git commit -am "Try a bad idea"
git switch main
git branch -D exp/bad-idea
git branch
echo "--- report.md on main has no nonsense: ---"
cat report.md
"""),
    md("## Your turn\n\nCreate a branch `feature/results`, add a line `## Results` to `report.md`, commit, switch to `main`, merge, and look at `git log --oneline --graph --all`."),
    sh("""
cd ~/sandbox/branches
# your commands here
"""),
    md("Next: [03 · Two colleagues](03_two_colleagues.ipynb)"),
])

# ---------------------------------------------------------------- 03
save("03_two_colleagues.ipynb", [
    md("# 03 · Two colleagues, one shared repository\n\n" + BADGE % "03_two_colleagues.ipynb" + "\n" + HOWTO +
       "\nGuide: [05 · Two colleagues example](../05-two-colleagues-example/README.md)\n\n"
       "In this sandbox, a folder called `shared.git` plays the role of **GitHub**. Alice and Bob each have their own clone, "
       "as if they were on two different computers."),
    md("## 0. Setup: the shared repository (our \"GitHub\")"),
    sh("""
git config --global init.defaultBranch main
git config --global pull.rebase false
rm -rf ~/sandbox/team
mkdir -p ~/sandbox/team
cd ~/sandbox/team
git init --bare --initial-branch=main shared.git
"""),
    md("## 1. Alice clones, creates the README and pushes\n\nNote `git config user.name` **without** `--global`: identity of *this* clone only."),
    sh("""
cd ~/sandbox/team
git clone shared.git alice
cd alice
git config user.name "Alice"
git config user.email "alice@example.org"
echo "# LST report" > README.md
git add README.md
git commit -m "Add README"
git push -u origin main
"""),
    md("## 2. Bob clones and sees Alice's work"),
    sh("""
cd ~/sandbox/team
git clone shared.git bob
cd bob
git config user.name "Bob"
git config user.email "bob@example.org"
git log --oneline
cat README.md
"""),
    md("## 3. Bob works on his own branch and pushes it\n\nHe does **not** touch `main`."),
    sh("""
cd ~/sandbox/team/bob
git switch -c bob/introduction
printf "\\n## Introduction\\nWe study land-surface temperature.\\n" >> README.md
git add README.md
git commit -m "Add introduction"
git push -u origin bob/introduction
"""),
    md("## 4. Alice reviews and merges\n\nOn GitHub this is a **pull request** and the green *Merge* button. Here we do the same by hand: Alice fetches Bob's branch, looks at it, merges it into `main` and pushes."),
    sh("""
cd ~/sandbox/team/alice
git fetch origin
echo "--- what Bob did: ---"
git log --oneline main..origin/bob/introduction
git merge --no-edit origin/bob/introduction
git push
"""),
    md("## 5. Bob catches up\n\n`git pull` = download + merge. Now both have the same `main`."),
    sh("""
cd ~/sandbox/team/bob
git switch main
git pull
git log --oneline --graph --all
"""),
    md("## 6. A rejected push (and how to fix it)\n\nBoth work on `main` at the same time. Alice pushes first. When Bob tries, Git refuses: he is *behind*. This is normal."),
    sh("""
cd ~/sandbox/team/alice
echo "Authors: Alice and Bob" >> README.md
git commit -am "Add authors"
git push
"""),
    sh("""
cd ~/sandbox/team/bob
echo "Methods: coming soon." > methods.md
git add methods.md
git commit -m "Add methods placeholder"
git push || echo "⚠️  Push rejected: expected! Bob must pull first."
"""),
    md("**Fix:** `git pull` (brings Alice's commit and merges it with Bob's; no conflict, they touched different files), then push again."),
    sh("""
cd ~/sandbox/team/bob
git pull --no-edit
git push
git log --oneline --graph --all
"""),
    sh("""
cd ~/sandbox/team/alice
git pull
ls
git log --oneline --graph --all
"""),
    md("## Your turn\n\nMake Alice add a file `figures.md` and push it; make Bob pull it. Then check that `git log --oneline` is the same in both folders."),
    sh("""
cd ~/sandbox/team
# your commands here (cd alice, ..., cd ../bob, ...)
"""),
    md("Next: [04 · Merge conflict](04_merge_conflict.ipynb)"),
])

# ---------------------------------------------------------------- 04
save("04_merge_conflict.ipynb", [
    md("# 04 · Merge conflict\n\n" + BADGE % "04_merge_conflict.ipynb" + "\n" + HOWTO +
       "\nGuide: [Merge conflicts](../04-working-in-a-team/merge-conflicts.md)\n\n"
       "A conflict is not an error: Git simply can't guess which of two versions of the **same line** you want."),
    md("## 0. Setup: one file, one line"),
    SETUP,
    sh("""
rm -rf ~/sandbox/conflict
mkdir -p ~/sandbox/conflict
cd ~/sandbox/conflict
git init
printf "# Project\\nData source: Sentinel-2\\nEnd\\n" > README.md
git add README.md
git commit -m "Add README"
git log --oneline
"""),
    md("## 1. Two people change the same line, on two branches"),
    sh("""
cd ~/sandbox/conflict
git switch -c alice-version
sed -i.bak 's/Data source: Sentinel-2/Data source: Landsat 8/' README.md && rm README.md.bak
git commit -am "Alice: use Landsat 8"
git switch main
sed -i.bak 's/Data source: Sentinel-2/Data source: Sentinel-2 (10 m)/' README.md && rm README.md.bak
git commit -am "Use Sentinel-2 at 10 m"
git log --oneline --graph --all
"""),
    md("## 2. Merge: Git stops\n\n(We add `|| echo ...` only so that the notebook doesn't show a red error: the conflict is expected.)"),
    sh("""
cd ~/sandbox/conflict
git merge alice-version || echo "⚠️  Conflict! Expected. Let's look."
echo
git status
"""),
    md("## 3. Look at the file\n\nBetween `<<<<<<<` and `=======` is **your** version (`main`); between `=======` and `>>>>>>>` is **theirs** (`alice-version`)."),
    sh("""
cd ~/sandbox/conflict
cat README.md
"""),
    md("## 4. Resolve it\n\nWe decide to keep both sources. Write the final text (no markers!), then `git add` and `git commit`."),
    sh("""
cd ~/sandbox/conflict
cat > README.md <<'EOF'
# Project
Data source: Sentinel-2 (10 m) and Landsat 8
End
EOF
cat README.md
git add README.md
git commit -m "Merge alice-version: use both data sources"
git status
git log --oneline --graph --all
"""),
    md("## 5. Bonus: the panic button\n\nIf you start a merge and get scared, `git merge --abort` brings everything back as before. Let's try with a second conflict."),
    sh("""
cd ~/sandbox/conflict
git switch -c bob-version
sed -i.bak 's/Data source: .*/Data source: MODIS/' README.md && rm README.md.bak
git commit -am "Bob: use MODIS"
git switch main
sed -i.bak 's/Data source: .*/Data source: ERA5/' README.md && rm README.md.bak
git commit -am "Use ERA5"
git merge bob-version || echo "⚠️  Conflict again!"
echo "--- now abort: ---"
git merge --abort
git status
cat README.md
"""),
    md("## Your turn\n\nCause a conflict in a different line (e.g. the title), then resolve it by writing a new title. Remember: **delete the three marker lines**."),
    sh("""
cd ~/sandbox/conflict
# your commands here
"""),
    md("You've finished the notebooks. Next: try the real thing on GitHub with a colleague: [05 · Two colleagues example](../05-two-colleagues-example/README.md)."),
])

print("notebooks written to", OUT)
