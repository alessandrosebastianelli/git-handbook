# Issues and reviews

## Issues: one place for "what needs doing"

An **issue** is a task, bug, question or idea attached to the repository.

Good issue = good title + enough context:

```
Title: Missing-pixel mask fails for tiles over the poles

What happens: the script stops with "IndexError" on tile T32TQM.
Expected: the tile is skipped with a warning.
How to reproduce: python run.py --tile T32TQM
```

Tips:
- **Labels** (`bug`, `documentation`, `question`) and **assignees** make work visible.
- Mention a person with `@username`; refer to another issue/PR with `#12`.
- Write `Closes #12` in a pull request description: merging the PR closes the issue automatically.

## Reviewing a pull request

On the PR page: **Files changed** → click the `+` on a line to comment → **Review changes** → *Comment*, *Approve* or *Request changes*.

What to look for:

| Check | Question |
|---|---|
| Purpose | Does the description say what and why? Does the change do that? |
| Correctness | Do results look right? Can I run it? |
| Clarity | Could a new colleague understand it? Are names and comments clear? |
| Hygiene | No secrets, no large data, no stray files? |
| Size | Is it one topic? If huge, ask to split. |

Etiquette that keeps teams friendly:

- Review the **work**, not the person: "What do you think about…?" instead of "You should…".
- Say what is good, too.
- Mark optional suggestions ("nit:") versus things that must change.
- The author answers every comment, then pushes fixes to the same branch.
- Reply within a working day or two; small PRs make this realistic.

**Suggested changes:** reviewers can propose an exact edit (the `±` button in a comment); the author applies it with one click.

## 📄 For documents

Reviews work on text documents too: comment on a Markdown paragraph in *Files changed*, and use **Display the rich diff** (the page icon) to read prose changes as formatted text.

<details>
<summary>🔬 Going deeper</summary>

- **CODEOWNERS** file: automatically requests review from the right people for given folders.
- **Draft pull requests** (`gh pr create --draft`): share work-in-progress without asking for a merge.
- **Projects** boards give a Kanban view over issues and PRs.
- **Templates** for issues and PRs live in `.github/ISSUE_TEMPLATE/` and `.github/pull_request_template.md`.

</details>

Back to [Working in a team](README.md).
