# Cheat sheet

Print it or pin it. `<…>` = replace with your own value.

## Set up (once)

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.org"
git config --global init.defaultBranch main
git config --global pull.rebase false
gh auth login
```

## Start

| Command | Does |
|---|---|
| `git init` | Make the current folder a repository |
| `git clone <url>` | Download a repository with its history |

## Daily loop

| Command | Does |
|---|---|
| `git status` | What changed? What's staged? (run it all the time) |
| `git diff` | Show unstaged changes line by line |
| `git add <file>` / `git add .` | Stage a file / everything |
| `git commit -m "<message>"` | Save a snapshot |
| `git log --oneline` | Short history |
| `git log --oneline --graph --all` | History with branches drawn |
| `git show <hash>` | One commit in detail |

## Share

| Command | Does |
|---|---|
| `git remote -v` | Show remotes |
| `git push` | Upload your commits (`git push -u origin <branch>` the first time) |
| `git pull` | Download and merge new commits |
| `git fetch` | Download without merging |

## Branches

| Command | Does |
|---|---|
| `git branch` | List branches |
| `git switch <branch>` | Move to a branch |
| `git switch -c <branch>` | Create and move |
| `git merge <branch>` | Merge `<branch>` into the current one |
| `git branch -d <branch>` | Delete a merged branch |
| `git tag -a v1.0 -m "<message>"` | Mark an important version |

## Undo

| I want to… | Command |
|---|---|
| Discard edits in a file | `git restore <file>` ⚠️ |
| Unstage a file | `git restore --staged <file>` |
| Change the last commit message (not pushed) | `git commit --amend -m "<message>"` |
| Undo a pushed commit safely | `git revert <hash>` |
| Abort a merge | `git merge --abort` |
| Find "lost" commits | `git reflog` |
| Stop tracking a file but keep it | `git rm --cached <file>` |

## Teamwork

```
git switch main && git pull
git switch -c <type>/<topic>
...edit, add, commit...
git push -u origin <type>/<topic>
→ open pull request on GitHub → review → merge → delete branch
git switch main && git pull
```

## Fork

```
git remote add upstream <original-url>
git fetch upstream && git merge upstream/main
```

## Conflict

1. `git status` → find the files.
2. Edit: keep what you want, delete `<<<<<<<`, `=======`, `>>>>>>>`.
3. `git add <file>` → `git commit`.
4. Stuck? `git merge --abort`.

## Never

`git push --force` on shared branches · committing secrets · `git reset --hard` without understanding it · working directly on `main`.
