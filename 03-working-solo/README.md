# 03 · Working solo

Even alone, Git gives you a safety net, a lab notebook, and a backup.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/02_branches_and_merge.ipynb) *Branches and merge, in a sandbox.*

## The daily loop

```bash
git status                       # where am I, what changed?
# ...edit files...
git add <files>                  # choose what goes in
git commit -m "Describe the change"
git push                         # back up to GitHub
```

Two computers? **Start** the day with `git pull`, **end** it with `git push`.

## Branches: experiment without fear

A **branch** is a parallel line of work. `main` stays safe while you try things.

![Animated: branch created, commits on it, merged back](../assets/branch-and-merge.svg)

```bash
git switch -c experiment/new-model     # create AND move to a new branch
# ...edit, commit as usual...
git commit -am "Try a smaller network"
```

Two endings:

**It worked → merge it into `main`:**

```bash
git switch main
git merge experiment/new-model
git branch -d experiment/new-model     # tidy up (optional)
```

**It didn't → throw it away; `main` never knew:**

```bash
git switch main
git branch -D experiment/new-model     # capital D = delete even if not merged
```

Useful: `git branch` lists branches (the current one has `*`); `git switch <name>` moves between them. Commit or stash changes before switching.

```mermaid
gitGraph
   commit id: "A"
   commit id: "B"
   branch experiment
   checkout experiment
   commit id: "C: try model"
   commit id: "D: tune it"
   checkout main
   merge experiment
```

## Undo, from mild to serious

| I want to… | Command | Safe? |
|---|---|---|
| Discard edits to a file (not committed) | `git restore <file>` | ⚠️ edits are lost |
| Unstage a file | `git restore --staged <file>` | ✅ |
| Fix the **last commit's message** (not pushed yet) | `git commit --amend -m "New message"` | ✅ if not pushed |
| Undo a commit **already pushed**, keeping history | `git revert <hash>` | ✅ makes a new "undo" commit |
| Look at an old version without changing anything | `git switch --detach <hash>`, then `git switch -` to come back | ✅ |

Rule of thumb: **if it has been pushed, add a new commit (`revert`); don't rewrite history.**

<details>
<summary>🔬 Going deeper: reset, reflog, stash</summary>

- `git reset --soft HEAD~1` undoes the last commit but keeps the changes staged.
- `git reset --hard <hash>` moves the branch to `<hash>` **and throws away** all later work in the folder. Use only on local commits you really want gone.
- **"I lost my commit!"** Git rarely loses anything: `git reflog` lists where HEAD has been; `git switch -c rescue <hash>` brings it back.
- `git stash` puts uncommitted changes on a shelf so you can switch branch; `git stash pop` brings them back.

</details>

## Tags: mark important versions

```bash
git tag -a v1.0 -m "Version submitted to the journal"
git push origin v1.0
```

Now "the exact code of the paper" is one name, forever.

## 📄 For documents

- One branch for a risky rewrite of a chapter: `git switch -c rewrite/discussion`; merge only if you like it.
- Tag `submitted-2026-03` and `revision-1` on a paper so you always find them.
- `git log --oneline -- report.md` shows the history of just that file.

## Check yourself

- [ ] I created a branch, committed on it, and merged it.
- [ ] I deleted a branch I didn't need.
- [ ] I know the difference between `restore` and `revert`.

Next: [04 · Working in a team](../04-working-in-a-team/README.md)
