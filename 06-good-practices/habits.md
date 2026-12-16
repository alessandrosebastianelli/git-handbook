# Everyday habits

## Rhythm

| When | Do |
|---|---|
| Start of the day | `git switch main && git pull` |
| New task | New branch: `git switch -c <type>/<topic>` |
| Every logical step | `git add` + `git commit` |
| Before lunch / leaving | `git push` |
| Task finished | Pull request → review → merge → delete branch |
| Before every commit | `git status`, and `git diff` if in doubt |

## Branch names

Pattern `<type>/<short-topic>` in lowercase with hyphens:

| Type | Use for | Example |
|---|---|---|
| `feature/` | new capability | `feature/add-qc-plot` |
| `fix/` | bug fix | `fix/date-parsing` |
| `docs/` | documentation only | `docs/update-install-guide` |
| `exp/` | experiment, may be thrown away | `exp/smaller-network` |
| `<name>/` | personal work area, if the team prefers | `bob/introduction` |

## Pull requests

- Small, one topic, with a description.
- Say how you tested it.
- Ask for review from someone who knows the area.
- Don't merge your own PR without agreement in the team.

## Never

| Don't | Because | Do instead |
|---|---|---|
| Commit to `main` directly | Breaks others' work, no review | Branch + pull request |
| `git push --force` on shared branches | Erases colleagues' commits | `git revert`; ask the team |
| `git add .` without `git status` | You may add junk or secrets | Look first, add specific files |
| Copy-paste commands you don't understand (especially `reset --hard`, `clean -fd`) | They delete work | Ask, or try in a sandbox repo |
| Keep a branch open for weeks | Painful conflicts | Merge small pieces often |
| Leave a repository unexplained | Nobody can use it | README |

## When something goes wrong

1. **Don't panic and don't close the terminal.**
2. Run `git status` and read it: Git usually tells you the next step.
3. Nothing committed is easily lost: see `git reflog` in [03](../03-working-solo/README.md).
4. Ask a colleague **before** trying random fixes. Paste the exact error.

## Teams: agree these once

- Which branch is "the truth" (`main`).
- Who may merge, and how many approvals are needed.
- Merge method (merge commit / squash / rebase).
- Naming of branches and repositories.
- Where documentation lives.

Write the decisions in a `CONTRIBUTING.md` so newcomers find them.

Back to [Good practices](README.md).
