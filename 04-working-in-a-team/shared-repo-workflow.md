# Shared repository workflow

Everyone has write access to one repository. Work happens on branches; `main` only receives reviewed changes.

## The 8 steps

**1. Start from an up-to-date `main`**

```bash
git switch main
git pull
```

**2. Create your branch.** Name = who/what: `<type>/<short-topic>` (see [habits](../06-good-practices/habits.md)).

```bash
git switch -c feature/add-qc-plot
```

**3. Work and commit often**

```bash
git add <files>
git commit -m "Add QC plot for missing pixels"
```

**4. Push your branch** (first time needs `-u`, afterwards just `git push`)

```bash
git push -u origin feature/add-qc-plot
```

**5. Open a pull request.** On GitHub a yellow banner appears: **Compare & pull request**. Or from the terminal: `gh pr create --fill`.

Write a title and a short description: *what* changed, *why*, and *how to check it*. Pick a reviewer.

**6. Review and discuss.** Reviewers comment on lines. To answer, just commit and push on the same branch: the PR updates itself.

**7. Merge.** When approved, click **Merge pull request** (see merge options below).

**8. Clean up**

```bash
git switch main
git pull
git branch -d feature/add-qc-plot
```

On GitHub, click **Delete branch** after merging.

```mermaid
sequenceDiagram
  participant You
  participant GitHub
  participant Colleague
  You->>You: git switch -c feature/x, edit, commit
  You->>GitHub: git push -u origin feature/x
  You->>GitHub: Open pull request
  Colleague->>GitHub: Review, comment, approve
  You->>GitHub: Merge
  You->>You: git switch main, git pull
```

## Keep your branch up to date

If `main` moved while you worked (others merged their PRs), bring it into your branch before merging:

```bash
git switch feature/add-qc-plot
git fetch origin
git merge origin/main
```

If Git reports a conflict, see [Merge conflicts](merge-conflicts.md).

## Rules that prevent most problems

- One branch = one topic. Small pull requests get reviewed faster.
- Pull before you start, push before you leave.
- Never commit directly to `main`. Never `git push --force` on a shared branch.
- Talk to the person who is editing the same file as you.

<details>
<summary>🔬 Going deeper: merge methods and branch protection</summary>

GitHub offers three buttons for merging a PR:

| Method | Result | Use when |
|---|---|---|
| **Merge commit** | Keeps every commit + one merge commit | You want the full story |
| **Squash and merge** | All commits of the branch become one | Messy commits ("fix", "fix2"); clean history |
| **Rebase and merge** | Commits replayed on top of `main`, no merge commit | Linear history |

Pick one per repository and stick to it. Repository owners can **protect `main`**: *Settings → Branches* (or *Rules → Rulesets*) lets you require a pull request and an approval before merging, and block force-pushes. (On private repositories some protection features need a paid plan: check your organisation's plan.)

</details>

Back to [Working in a team](README.md).
