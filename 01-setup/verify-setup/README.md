# Setup checker

A small script that checks your installation and tells you exactly what to fix. It changes nothing on your computer except creating (and deleting) a temporary test repository.

## What it checks

| Check | Meaning |
|---|---|
| Git installed, version ≥ 2.28 | `git --version` works and is recent enough |
| `user.name`, `user.email` | Your commits will carry your identity |
| Default branch is `main` | New repositories start with the standard name |
| Login to GitHub | `gh` is logged in, **or** an SSH key is accepted by GitHub |
| Test commit | Git can really create a repository and a commit |

Results: `[ OK ]` fine · `[WARN]` works but you should look · `[FAIL]` must be fixed.

## Run it

Download the file, then open a terminal in the folder that contains it.

**Git Bash (Windows), macOS Terminal, Ubuntu Terminal:**

```bash
bash check_setup.sh
```

**Windows PowerShell** (alternative):

```powershell
powershell -ExecutionPolicy Bypass -File .\check_setup.ps1
```

The login check needs internet. Offline, it reports a warning and carries on.

Scripts: [`check_setup.sh`](check_setup.sh) · [`check_setup.ps1`](check_setup.ps1)

## Example output

```
Git & GitHub setup check
------------------------
  [ OK ]  Git 2.43.0 is installed
  [ OK ]  user.name = Anna Rossi
  [ OK ]  user.email = anna@example.org
  [ OK ]  default branch is main
  [ OK ]  logged in to GitHub with the GitHub CLI
  [ OK ]  can create a repository and a commit

Summary: 6 OK, 0 warnings, 0 failures
```

Back to [Setup](../README.md).
