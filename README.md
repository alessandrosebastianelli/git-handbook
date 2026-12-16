# Git & GitHub Handbook

A practical guide to versioning **code, documents and anything else worth keeping**.
Written for research teams and units, useful to anyone.

**No prior knowledge needed.** If you can type a command in a terminal, you can follow this handbook.
Experts: look for the collapsible 🔬 *Going deeper* boxes.

![The four places a file travels through in Git](assets/four-places.svg)

## Pick your path

| I want to… | Go to |
|---|---|
| Understand what Git and GitHub are (and the difference) | [00 · Start here](00-start-here/README.md) |
| Install and configure everything on Windows, macOS or Ubuntu | [01 · Setup](01-setup/README.md) |
| Make my first repository, step by step | [02 · First steps](02-first-steps/README.md) |
| Work alone: history, branches, undo | [03 · Working solo](03-working-solo/README.md) |
| Work with others: branches, pull requests, forks, conflicts | [04 · Working in a team](04-working-in-a-team/README.md) |
| Follow two colleagues from start to finish | [05 · Two colleagues example](05-two-colleagues-example/README.md) |
| Avoid common mistakes | [06 · Good practices](06-good-practices/README.md) |
| Version Word/Excel/PDF files, notes, papers (not only code) | [07 · Versioning documents](07-versioning-documents/README.md) |
| A one-page command list | [Cheat sheet](cheatsheet.md) |
| Practise right now, nothing to install | [Colab notebooks](notebooks/README.md) |

## Try it for real

Click, wait a few seconds, run the cells. Each notebook is a safe sandbox: nothing you do there can touch your own files or GitHub.

| Notebook | You will practise | |
|---|---|---|
| 01 · First repository | `init`, `add`, `commit`, `diff`, `log`, `.gitignore`, undo | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/01_first_repo.ipynb) |
| 02 · Branches and merge | `switch -c`, parallel work, `merge` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/02_branches_and_merge.ipynb) |
| 03 · Two colleagues | Alice and Bob sharing a repository: `clone`, `push`, `pull`, rejected push | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/03_two_colleagues.ipynb) |
| 04 · Merge conflict | Cause a conflict on purpose and resolve it | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/04_merge_conflict.ipynb) |

Notebooks are for *learning the commands*. If you only version documents, do the same steps on your own computer, as explained in every section: the commands are identical.

Also on your own machine: after the [setup](01-setup/README.md), run the [setup checker](01-setup/verify-setup/README.md); it tells you what is missing.

## How this handbook is written

- Plain text and tables: for everybody.
- 📄 **For documents**: notes for people who version reports, slides, spreadsheets rather than code.
- 🔬 **Going deeper**: collapsible boxes (click the triangle) with optional details for experts. You can skip all of them.
- Commands are in grey blocks and can be copied as they are. Text in `<angle brackets>` is something you replace with your own value.
- The Git commands are tested automatically in a clean environment (see [MAINTAINERS](MAINTAINERS.md)). Install steps follow each tool's official instructions.

## Maintainers

See [MAINTAINERS.md](MAINTAINERS.md) for how to publish, customise and update this handbook.
