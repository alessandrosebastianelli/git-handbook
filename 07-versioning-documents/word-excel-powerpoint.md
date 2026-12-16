# Word, Excel, PowerPoint and PDF

Sometimes the format is not your choice. Git still helps, with realistic expectations.

## What you get

- ✅ Every saved version, with date, author and message, recoverable at any time.
- ✅ A single file instead of `final_v7`.
- ✅ A backup and a shared copy on GitHub.
- ❌ No line-by-line comparison inside the file (Word has its own *Track Changes* for that).
- ❌ Two people editing the same file separately cannot be merged automatically.

## Workflow that works

1. **Keep one copy in the repository.** Don't rename files with versions: the history *is* the version.
2. **Announce edits:** "I'm editing `budget.xlsx`". Use an issue, or a message in the team chat.
3. **Pull, edit, commit, push quickly.** Don't keep the file open and edited for days.
4. **Describe the change in the commit message:** `Update budget: add travel costs for WP3`.
5. **Use Word's Track Changes** to see *what* changed between versions inside the document.

```bash
git pull
# edit budget.xlsx in Excel, save, close
git add budget.xlsx
git commit -m "Update budget: add travel costs for WP3"
git push
```

## If two people edited the same binary file

Git will report a conflict and cannot combine them. Pick one file, then re-apply the other person's changes by hand:

```bash
git checkout --theirs budget.xlsx    # or --ours; keep one version
git add budget.xlsx
git commit -m "Keep Bob's version of budget, re-apply Alice's edits manually"
```

(Alternatively open both versions side by side and copy changes across; Word has *Review → Compare*.)

## PDF and images

Treat as **outputs**: commit the final ones (e.g. the submitted paper) and keep the **source** (Markdown, LaTeX, notebook, script) as the thing you edit. For figures, commit the script that makes them and, if useful, the PNG.

## Size

Binary files are stored whole each time they change, so a 20 MB PowerPoint edited 50 times adds up to a heavy repository. Keep such files few, or consider Git LFS (see [what not to commit](../06-good-practices/what-not-to-commit.md)).

<details>
<summary>🔬 Going deeper: readable diffs for .docx</summary>

With [Pandoc](https://pandoc.org) installed, Git can show text diffs of `.docx` files:

```bash
echo "*.docx diff=word" >> .gitattributes
git config diff.word.textconv "pandoc --to=plain"
git diff                    # now compares the text of Word files
```

Spreadsheets: save a `.csv` copy of important sheets and track that too. Presentations: keep the narrative in Markdown/Marp or similar if slides are heavily edited.

</details>

Back to [07 · Versioning documents](README.md).
