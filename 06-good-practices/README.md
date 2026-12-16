# 06 · Good practices

Ten habits that prevent 90% of Git problems.

| # | Habit | Details |
|---|---|---|
| 1 | Commit small, often, one topic at a time | [Commit messages](commit-messages.md) |
| 2 | Write messages that explain *what* and *why* | [Commit messages](commit-messages.md) |
| 3 | Pull before you start; push before you leave | [Habits](habits.md) |
| 4 | Work on branches; keep `main` working | [Habits](habits.md) |
| 5 | Never commit passwords, tokens or private keys | [What not to commit](what-not-to-commit.md) |
| 6 | Don't commit large data or generated files | [What not to commit](what-not-to-commit.md) |
| 7 | Every repository has a README | [Repository structure](repository-structure.md) |
| 8 | Choose a licence before making anything public | [Repository structure](repository-structure.md) |
| 9 | Make results reproducible (versions, environment) | [Repository structure](repository-structure.md) |
| 10 | Ask before force-pushing or rewriting shared history: the answer is almost always "don't" | [Habits](habits.md) |

## Before you make a repository public

> ⚠️ **To be confirmed with the organisation:** the policy on open-source code, licences and intellectual property. Until it is clarified, create repositories as **Private** and ask the unit coordinator before changing visibility.

Checklist before going public:

- [ ] Permission obtained
- [ ] No secrets in the **whole history** (not just the latest version)
- [ ] No unpublished data or third-party data you may not share
- [ ] README explains what it is, how to install and run it
- [ ] A LICENSE file is present
- [ ] Authors and affiliation are stated (see `CITATION.cff` in [Repository structure](repository-structure.md))

Back to [handbook index](../README.md).
