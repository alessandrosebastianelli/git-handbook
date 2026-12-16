# Install Git on macOS

## 1. Install

**Option A: Apple's tools** (nothing else to download). Open **Terminal** and run:

```bash
git --version
```

If Git is missing, macOS offers to install the "Command Line Tools". Accept and wait for it to finish.

**Option B: Homebrew** (newer Git, easy updates). If you use [Homebrew](https://brew.sh):

```bash
brew install git
```

## 2. Tell Git who you are

Use your own name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.org"
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --global core.autocrlf input
```

What they do: your name and email are written in every commit; new repositories start on `main`; `git pull` merges (the simple behaviour this handbook uses); line endings stay Unix-style.

> **Privacy tip.** Commits are public in public repositories. On GitHub you can hide your real email: *Settings → Emails → "Keep my email addresses private"*, then use the `…@users.noreply.github.com` address shown there as `user.email`.

## 3. Ignore macOS junk files everywhere

macOS creates `.DS_Store` files in folders. Tell Git once to ignore them in all repositories:

```bash
echo ".DS_Store" >> ~/.gitignore_global
git config --global core.excludesfile ~/.gitignore_global
```

## 4. Check

```bash
git --version
git config --global --list
```

<details>
<summary>🔬 Going deeper</summary>

- Credentials are stored in the macOS Keychain when you log in with the GitHub CLI or Git Credential Manager (see [Authentication](authentication.md)).
- Apple's Git reports e.g. `2.39.3 (Apple Git-145)`; that is fine.

</details>

Next: [Authentication](authentication.md).
