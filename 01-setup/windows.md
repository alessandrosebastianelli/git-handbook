# Install Git on Windows

## 1. Install

**Option A: installer (easiest).**
1. Download "Git for Windows" from <https://git-scm.com/download/win> and run it.
2. Click *Next* through the pages. Keep the defaults, with these notes:
   - *Default branch name*: choose **Override… `main`** if offered (otherwise we set it in step 2 below).
   - *Editor*: if unsure, pick *Notepad* or *Nano*. In this handbook we always write messages directly in the command, so you will rarely see the editor.
   - *PATH*: keep "Git from the command line and also from 3rd-party software".
3. Finish. You now have **Git Bash** in the Start menu.

**Option B: one command** (PowerShell or Command Prompt):

```powershell
winget install --id Git.Git -e --source winget
```

Close and reopen the terminal afterwards.

## 2. Tell Git who you are

Open **Git Bash** and run (use your own name and email):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.org"
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --global core.autocrlf true
```

What they do: your name and email are written in every commit you make; new repositories start on `main`; `git pull` merges (the simple behaviour this handbook uses); Windows line endings are handled automatically.

> **Privacy tip.** Commits are public in public repositories. On GitHub you can hide your real email: *Settings → Emails → "Keep my email addresses private"*, then use the `…@users.noreply.github.com` address shown there as `user.email`.

## 3. Check

```bash
git --version
git config --global --list
```

You should see a version (2.28 or newer) and the values you set.

<details>
<summary>🔬 Going deeper</summary>

- PowerShell also works (Git is on the PATH), but copy-paste of Linux-style commands from tutorials is easier in Git Bash.
- To use another editor for commit messages: `git config --global core.editor "code --wait"` (VS Code).
- Long paths: `git config --global core.longpaths true` avoids errors with deeply nested folders.

</details>

Next: [Authentication](authentication.md).
