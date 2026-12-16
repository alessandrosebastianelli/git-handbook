# 04 · Working in a team

The golden rule: **nobody works directly on `main`.** Everyone works on their own branch, then proposes the change through a *pull request* (PR) that a colleague reviews.

## Two ways to collaborate

| | **Shared repository** (our default) | **Fork** |
|---|---|---|
| Who | People with write access: unit members | Anyone without write access: other teams, external contributors |
| Where your work lives | A branch in the *same* repository | A personal copy (fork) of the repository |
| Proposing changes | Pull request: branch → `main` | Pull request: fork → original repository |
| Setup effort | None | One extra step (fork) + keeping it in sync |
| Read | [Shared repository workflow](shared-repo-workflow.md) | [Fork workflow](fork-workflow.md) |

```mermaid
flowchart LR
  subgraph shared [Shared repository]
    direction LR
    M1[main] --> B1[your branch] --> PR1{{Pull request}} --> M1
  end
  subgraph fork [Fork]
    direction LR
    U[original repo] -- Fork --> F[your fork] --> PR2{{Pull request}} --> U
  end
```

Not sure? Inside the organisation use **shared repository**. Use **fork** to contribute to a repository you cannot write to (including open-source projects).

## The pages of this section

1. [Shared repository workflow](shared-repo-workflow.md): branch, push, pull request, merge, clean up
2. [Fork workflow](fork-workflow.md): fork, sync, propose
3. [Merge conflicts](merge-conflicts.md): what they are and how to fix them calmly
4. [Issues and reviews](issues-and-reviews.md): tracking work and reviewing each other

Want to see it with real people? [05 · Two colleagues example](../05-two-colleagues-example/README.md) goes through it end to end, and notebook 03 lets you rehearse it in a sandbox:
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/03_two_colleagues.ipynb)

![Animated: Alice pushes, Bob pulls](../assets/two-colleagues.svg)
