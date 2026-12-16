# Install Git on Ubuntu (and other Debian-based Linux)

## 1. Install

```bash
sudo apt update
sudo apt install git
git --version
```

## 2. Tell Git who you are

Use your own name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.org"
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --global core.autocrlf input
git config --global core.editor "nano"
```

What they do: your name and email are written in every commit; new repositories start on `main`; `git pull` merges (the simple behaviour this handbook uses); line endings stay Unix-style; `nano` is used if Git opens an editor (easier than the default, Vim).

> **Privacy tip.** Commits are public in public repositories. On GitHub you can hide your real email: *Settings → Emails → "Keep my email addresses private"*, then use the `…@users.noreply.github.com` address shown there as `user.email`.

## 3. Check

```bash
git --version
git config --global --list
```

<details>
<summary>🔬 Going deeper</summary>

- Ubuntu's packaged Git can be a few releases old. For the latest: `sudo add-apt-repository ppa:git-core/ppa && sudo apt update && sudo apt install git`.
- Other distributions: `sudo dnf install git` (Fedora), `sudo pacman -S git` (Arch).
- If Git opens **Vim** by mistake: press `Esc`, type `:q!`, press Enter.

</details>

Next: [Authentication](authentication.md).
