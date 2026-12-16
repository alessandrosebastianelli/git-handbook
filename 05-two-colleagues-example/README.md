# 05 · Two colleagues, one repository

**Story.** Alice and Bob must write a short report on land-surface temperature, together. Alice owns the project; Bob joins. Same steps work for code, documents or both.

Want to rehearse first, without GitHub? [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/03_two_colleagues.ipynb)

![Animated: Alice pushes, Bob pulls](../assets/two-colleagues.svg)

```mermaid
gitGraph
   commit id: "Alice: README"
   branch bob-intro
   checkout bob-intro
   commit id: "Bob: introduction"
   checkout main
   branch alice-methods
   checkout alice-methods
   commit id: "Alice: methods"
   checkout main
   merge bob-intro
   merge alice-methods
   commit id: "Bob: results"
```

Each person's lines start with their name. Commands are the same on Windows (Git Bash), macOS and Ubuntu.

## Act 1: Alice creates the project

**Alice, on GitHub:** *New repository* → owner = the organisation → name `lst-report` → **Private** → tick *Add a README* → Create.
Then *Settings → Collaborators and teams → Add people* → Bob (organisation members may already have access).

**Alice, in her terminal:**

```bash
git clone https://github.com/YOUR-ORG/lst-report.git
cd lst-report
```

## Act 2: Bob joins and adds an introduction

**Bob, in his terminal:**

```bash
git clone https://github.com/YOUR-ORG/lst-report.git
cd lst-report
git switch -c bob/introduction
```

He edits `README.md` (adds a `## Introduction` section), then:

```bash
git status
git add README.md
git commit -m "Add introduction"
git push -u origin bob/introduction
```

**Bob, on GitHub:** banner *Compare & pull request* → title "Add introduction" → reviewer: Alice → *Create pull request*.

(Terminal alternative: `gh pr create --fill --reviewer alice-username`.)

## Act 3: Alice works in parallel

While Bob waits for review, Alice writes the methods on her own branch.

**Alice:**

```bash
git switch -c alice/methods
# edit README.md: add a "## Methods" section at the bottom
git add README.md
git commit -m "Add methods"
git push -u origin alice/methods
```

Nobody blocks anybody: two branches, two lines of work.

## Act 4: Review and merge

**Alice, on GitHub:** opens Bob's pull request → *Files changed* → comments "Could you add the study area?" → *Request changes*.

**Bob:** edits the file, then

```bash
git add README.md
git commit -m "Add study area to introduction"
git push
```

The PR updates by itself. **Alice** approves and clicks **Merge pull request**, then **Delete branch**.

## Act 5: everyone catches up

**Both**, in their terminals:

```bash
git switch main
git pull
```

Now `main` contains Bob's introduction. Alice's `alice/methods` branch doesn't have it yet:

**Alice:**

```bash
git switch alice/methods
git fetch origin
git merge origin/main
git push
```

Then she opens a pull request for `alice/methods`; **Bob reviews and merges** it. Alice and Bob run `git switch main && git pull` again. The report now has both parts.

## Act 6: the conflict

Both edit the **same line** of the title, on different branches (Alice: "Land Surface Temperature Report", Bob: "LST Summer 2026"). Alice merges first; when Bob updates his branch:

```bash
git fetch origin
git merge origin/main
```

```
CONFLICT (content): Merge conflict in README.md
```

Bob follows [Merge conflicts](../04-working-in-a-team/merge-conflicts.md): decides on "LST Report, Summer 2026", deletes the markers, then:

```bash
git add README.md
git commit -m "Merge main; combine title"
git push
```

(Better: Bob and Alice should have talked: "I'm changing the title, OK?")

## Act 7: tag the milestone

When the report is final, Alice marks it:

```bash
git switch main
git pull
git tag -a v1.0 -m "Report sent to the committee"
git push origin v1.0
```

## What each person has done

| Habit | Who | When |
|---|---|---|
| `git pull` before starting | both | every day |
| Own branch per topic | both | always |
| Pull request + review | both | before anything reaches `main` |
| Update branch from `main` | the one whose branch is behind | before merging |
| Delete merged branches | the author | after merge |

## Try it yourself

Find a colleague (or open two terminals in two different folders and pretend). Repeat Acts 1–5 with your own small project. The [notebook](../notebooks/03_two_colleagues.ipynb) does the same with two folders on one machine.

<details>
<summary>🔬 Going deeper: working on the same branch</summary>

If two people push to the same branch, the second push is rejected ("non-fast-forward"). Fix: `git pull` (merge their commits), resolve any conflict, `git push`. In the notebook you will see this happen on purpose. Prefer separate branches to avoid it.

</details>

Next: [06 · Good practices](../06-good-practices/README.md)
