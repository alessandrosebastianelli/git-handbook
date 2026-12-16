# Colab notebooks

Practise Git in a sandbox. Nothing here touches your computer, your files or your GitHub account.

| Notebook | Topic | Linked from |
|---|---|---|
| [`01_first_repo.ipynb`](01_first_repo.ipynb) | init, add, commit, diff, log, .gitignore, restore | [02 · First steps](../02-first-steps/README.md) |
| [`02_branches_and_merge.ipynb`](02_branches_and_merge.ipynb) | branches, fast-forward and merge commits | [03 · Working solo](../03-working-solo/README.md) |
| [`03_two_colleagues.ipynb`](03_two_colleagues.ipynb) | Alice and Bob, shared repository, push/pull, rejected push | [05 · Two colleagues](../05-two-colleagues-example/README.md) |
| [`04_merge_conflict.ipynb`](04_merge_conflict.ipynb) | cause and resolve a merge conflict | [04 · Merge conflicts](../04-working-in-a-team/merge-conflicts.md) |

## How to use

1. Open the notebook with its **Open in Colab** button (in the [main README](../README.md)).
2. Run each cell with `Shift + Enter` (or the ▶ button), top to bottom. Read the text between cells.
3. Cells can be re-run: they start by cleaning their own sandbox folder.
4. Experiment: change a message, add a file, run `git status` and `git log` again.

## Good to know

- Colab sessions are temporary: when the session ends, the sandbox disappears. That's the point.
- The commands in the cells are the **same you type in a terminal** on Windows (Git Bash), macOS and Ubuntu. In Colab a cell starting with `%%bash` runs a terminal script.
- Notebooks cover Git itself. GitHub features (pull requests, forks, reviews) need the website: follow [04](../04-working-in-a-team/README.md) and [05](../05-two-colleagues-example/README.md) with a real private repository.
- If you only version documents: do the same commands on your computer with your own files.
