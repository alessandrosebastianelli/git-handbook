# Commit messages and commit size

## A good commit

- **One topic.** If you need the word "and" to describe it, consider two commits.
- **Works.** Not necessarily perfect, but not broken.
- **Message tells the reader what and why.**

## Message format

```
Short summary in the imperative, about 50 characters

Optional longer explanation after a blank line: why the change
was needed, what alternatives were considered, links to issues.
```

On the command line:

```bash
git commit -m "Fix cloud mask threshold for winter scenes"
```

For a longer message add a second `-m`:

```bash
git commit -m "Fix cloud mask threshold for winter scenes" -m "The old value removed valid snow pixels. Closes #14."
```

## Examples

| Bad | Good |
|---|---|
| `update` | `Add NDVI computation to preprocessing` |
| `fix` | `Fix off-by-one error in date range` |
| `changes to report` | `Rewrite discussion after reviewer comments` |
| `final version!!!` | `Add final figures` (and tag `v1.0`) |
| `asdf` | *(write it properly, future you will thank you)* |

Imperative mood ("Add", "Fix", "Remove") matches Git's own messages ("Merge branch…").

## How big?

Ask: *if this turned out wrong, could I undo it without losing other work?* If not, the commit is too big.

| Too big | Better |
|---|---|
| "Project work Monday" (40 files) | 5 commits, one per topic |
| Reformatting whole file + real change | Commit 1: formatting. Commit 2: real change |

<details>
<summary>🔬 Going deeper</summary>

- Conventional Commits (`feat:`, `fix:`, `docs:`) give messages a machine-readable prefix; useful if you generate changelogs.
- `git add -p` stages parts of a file, so one messy editing session can become several clean commits.
- Fix the last commit with `git commit --amend` (before pushing). Squash a series of messy commits with an interactive rebase or "Squash and merge" on GitHub.

</details>

Back to [Good practices](README.md).
