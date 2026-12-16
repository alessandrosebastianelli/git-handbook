# Fork workflow

Use it when you **cannot write** to the original repository (the *upstream*): another team, an external collaborator, an open-source project.

```mermaid
flowchart LR
  U[(upstream<br/>org/repo)] -- "Fork button" --> F[(your fork<br/>you/repo)]
  F -- git clone --> L[your computer]
  L -- git push --> F
  F -- "Pull request" --> U
  U -- "git fetch upstream" --> L
```

## 1. Fork

On the repository page click **Fork** → *Create fork*. GitHub makes `you/repo`, a full copy you control.

## 2. Clone *your* fork

```bash
git clone https://github.com/<you>/<repo>.git
cd <repo>
```

## 3. Add the original as `upstream` (once)

```bash
git remote add upstream https://github.com/<org>/<repo>.git
git remote -v
```

You now have two remotes: `origin` (your fork, you can push) and `upstream` (the original, read-only for you).

## 4. Work on a branch, push to your fork

```bash
git switch -c fix/typo-in-install
# ...edit, commit...
git push -u origin fix/typo-in-install
```

## 5. Open a pull request

On *your* fork's page click **Compare & pull request**. The base is the upstream `main`; the head is your branch. Explain the change. The maintainers review it.

## 6. Keep your fork in sync

Before starting new work:

```bash
git switch main
git fetch upstream
git merge upstream/main
git push origin main
```

Or, on GitHub, press **Sync fork** on your fork's page, then `git pull` locally.

## Fork or branch?

- Same organisation, you have write access → [shared repository workflow](shared-repo-workflow.md).
- No write access → fork.
- Experimenting with someone's project with no intention to contribute → fork (or just clone).

<details>
<summary>🔬 Going deeper</summary>

- A fork of a **private** repository stays private and inside the same organisation rules; check what your organisation allows.
- `gh repo fork --clone` does steps 1–3 in one command.
- Pull requests from forks cannot access repository secrets in CI by default: this is intentional.

</details>

Back to [Working in a team](README.md).
