# 02 · Your first repository

Time: 30 minutes. You need [the setup](../01-setup/README.md) done, or use the notebook instead:
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/01_first_repo.ipynb)

![Terminal recording: first commit](../assets/first-commit.gif)

Hashes such as `3f2a9c1` will differ on your computer. That is normal.

## 1. Create a project and turn it into a repository

```bash
mkdir my-first-repo
cd my-first-repo
git init
```

`git init` creates the hidden `.git` folder. Your folder is now a repository.

## 2. Create a file and look at the situation

```bash
echo "# My notes" > notes.md
git status
```

```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	notes.md

nothing added to commit but untracked files present (use "git add" to track)
```

*Untracked* = Git sees the file but is not tracking it yet. **`git status` is your best friend: run it all the time.**

## 3. Stage and commit

```bash
git add notes.md
git commit -m "Add first notes"
```

```
[main (root-commit) 3f2a9c1] Add first notes
 1 file changed, 1 insertion(+)
 create mode 100644 notes.md
```

- `git add <file>` puts the file in the waiting room (staging area).
- `git commit -m "<message>"` takes the snapshot. The message says **what and why**, in a few words.
- `git add .` adds everything that changed in this folder.

## 4. Change something and see exactly what changed

```bash
echo "First idea: compare two datasets." >> notes.md
git status
git diff
```

`git diff` shows added lines with `+` and removed lines with `-`. Happy with it?

```bash
git add notes.md
git commit -m "Add first idea"
```

## 5. Read the history

```bash
git log --oneline
```

```
a81b4de Add first idea
3f2a9c1 Add first notes
```

Newest first. Each line is a snapshot you can return to.

## 6. Tell Git what to ignore

Some files must never be tracked: temporary files, huge data, passwords. List them in a file named `.gitignore`:

```bash
printf "*.tmp\n*.nc\n.DS_Store\n" > .gitignore
echo "scratch" > scratch.tmp
git status
```

`scratch.tmp` does not appear: Git ignores it. Commit the `.gitignore` itself:

```bash
git add .gitignore
git commit -m "Add .gitignore"
```

More in [what not to commit](../06-good-practices/what-not-to-commit.md).

## 7. Undo small mistakes

| Situation | Command |
|---|---|
| I changed a file and want it back as in the last commit | `git restore <file>` ⚠️ the changes are lost |
| I staged a file by mistake | `git restore --staged <file>` |
| I want to see an old version | `git log --oneline`, then `git show <hash>` |

More undo options in [03 · Working solo](../03-working-solo/README.md).

## 8. Put it on GitHub

1. On GitHub: **New repository**. Name it e.g. `my-first-repo`, choose **Private**, and **do not** tick "Add a README" (your folder already has history). Click *Create*.
2. GitHub shows the repository address. Connect and upload:

```bash
git remote add origin https://github.com/<your-user>/my-first-repo.git
git push -u origin main
```

Refresh the page: your files and history are online. From now on, `git push` uploads new commits.

**Shortcut with the GitHub CLI:** `gh repo create my-first-repo --private --source=. --push`

## 9. Get a repository that already exists

```bash
git clone https://github.com/<owner>/<repo>.git
cd <repo>
```

You get all files and the full history, and `origin` already points to GitHub.

## 📄 For documents

Replace `notes.md` with your report, minutes, a CSV. Commit when you finish a writing session or reach a milestone ("Add results section", "Incorporate reviewer comments"). See [07](../07-versioning-documents/README.md).

## Check yourself

- [ ] I can explain the difference between `add` and `commit`.
- [ ] I run `git status` before and after each step.
- [ ] My repository is on GitHub and I can see my commits there.

<details>
<summary>🔬 Going deeper</summary>

- `git commit -am "<msg>"` stages all *tracked* modified files and commits in one step (it does not add new files).
- `git add -p` lets you choose individual pieces of a file to stage: useful to keep commits focused.
- `git log --graph --oneline --all` draws the history, including all branches.
- `git show <hash>` shows one commit; `git diff <hash1> <hash2>` compares two.

</details>

Next: [03 · Working solo](../03-working-solo/README.md)
