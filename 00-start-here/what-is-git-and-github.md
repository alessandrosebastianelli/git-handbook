# What are Git and GitHub?

## The problem

You know this folder:

```
report.docx
report_v2.docx
report_final.docx
report_final_REVIEWED.docx
report_final_REVIEWED_really_final.docx
```

Which one is the latest? What did a colleague change last Tuesday? Why did the script work last month and not today?

## Git in one sentence

**Git is a program on your computer that remembers every saved version of a folder** (what changed, when, who did it, and why) and lets you go back, or work on alternative versions in parallel.

## GitHub in one sentence

**GitHub is a website that stores copies of Git folders online** and adds tools for working together: permissions, reviews, issue tracking, and a place to publish.

> Git is the camera. GitHub is the photo-sharing site.
> You can take photos without the site; the site is useless without photos.

| | Git | GitHub |
|---|---|---|
| What is it | A version-control program | A web platform built around Git |
| Where it runs | On your computer, in a terminal | In the browser, on GitHub's servers |
| Internet needed | No | Yes |
| Gives you | History, branches, undo | Backup, sharing, pull requests, issues, access control |
| Alternatives | (older: SVN, Mercurial) | GitLab, Bitbucket, Codeberg |

You can use Git with no GitHub at all. You cannot use GitHub without Git.

## The mental model: four places

![Animated: a file moves from working folder to staging to local repository to GitHub](../assets/four-places.svg)

| Place | What it is | Moves there with |
|---|---|---|
| **Working folder** | The files you see and edit | (you edit them) |
| **Staging area** | A waiting room: "these changes go into the next snapshot" | `git add` |
| **Local repository** | The history of snapshots (commits), stored on your computer | `git commit` |
| **Remote** (e.g. GitHub) | A copy of the history online, shared with others | `git push` (up) / `git pull` (down) |

Why a waiting room? Because you choose *what* goes in each snapshot. If you changed three files but only two belong together, you add those two now and the third later. Think of packing a box before sealing it.

```mermaid
flowchart LR
  W[Working folder] -- git add --> S[Staging area]
  S -- git commit --> R[Local repository]
  R -- git push --> G[(GitHub)]
  G -- git pull --> W
```

## What is a commit?

A **commit** is a snapshot of your whole folder plus a note. Each one has:

- a short **message** you write ("Fix unit conversion in step 3")
- an **author** and **date**
- a unique **ID** (like `3f2a9c1`)
- a link to the **previous commit**, forming a chain: the *history*

Commits are cheap and permanent. Make many small ones.

## What is a repository?

A **repository** ("repo") is just a normal folder that contains one hidden subfolder called `.git`. That hidden folder *is* the history. Delete it and the folder goes back to being ordinary files (your files stay; the history is gone).

## 📄 For documents

Everything above applies to any file. A report written in Markdown, a LaTeX paper, a CSV, meeting notes, a configuration: Git tracks them the same way. Word and Excel files are tracked too, with limits explained in [07 · Versioning documents](../07-versioning-documents/README.md).

<details>
<summary>🔬 Going deeper: how Git stores things</summary>

- Git stores **snapshots**, not differences. Unchanged files are shared between snapshots, so it stays small. Differences are computed when you ask (`git diff`).
- Every object (file content, folder, commit) is named by a hash of its content (SHA-1 today; SHA-256 is supported experimentally). That is why IDs look random and why history cannot be silently altered.
- A **branch** is only a movable label pointing to a commit. Creating one costs almost nothing, which is why Git encourages many branches.
- `HEAD` is the label for "where you are now".

</details>

Next: [Glossary](glossary.md), then [01 · Setup](../01-setup/README.md).
