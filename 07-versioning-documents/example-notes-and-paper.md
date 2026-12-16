# Example: meeting notes and a paper

Two small repositories that show what "version everything useful" looks like for non-code material.

## A. `presto-meeting-notes`

```
presto-meeting-notes/
├── README.md              how we take notes; where to find what
├── 2026/
│   ├── 2026-01-12-kickoff.md
│   ├── 2026-02-09-data-review.md
│   └── actions.md         running list of decisions and actions
└── templates/
    └── meeting.md
```

`templates/meeting.md`:

```markdown
# Meeting: <topic>, <YYYY-MM-DD>
**Present:** 
**Absent:** 

## Agenda
1. 

## Decisions
- 

## Actions
- [ ] <who>: <what> by <date>
```

Workflow:

```bash
git pull
cp templates/meeting.md 2026/2026-03-09-planning.md
# fill in the notes
git add 2026/2026-03-09-planning.md
git commit -m "Add notes of 9 March planning meeting"
git push
```

Why it works: searchable (GitHub search or `git grep "deadline"`), every decision has a date and an author, no "who has the latest version?".

## B. `lst-paper`

```
lst-paper/
├── README.md
├── paper/
│   ├── main.tex
│   ├── references.bib
│   └── figures/            generated PNG/PDF figures
├── code/
│   ├── make_figures.py     produces every figure from the data
│   └── environment.yml
├── data/
│   └── README.md           where to download the data (not committed)
└── .gitignore              *.aux, *.log, large data, ...
```

Workflow:

- Each author works on a branch per section: `alice/methods`, `bob/results`.
- Pull requests are the "internal review" before text reaches `main`.
- When submitting: `git tag -a submitted-2026-03 -m "Submitted to the journal"`.
- After reviews: branch `revision-1`; tag `revision-1-submitted` when sent.
- A year later, `git switch --detach submitted-2026-03` gives back exactly what the reviewers saw.

## Try it

Create your own small repository from one of these layouts, commit the first three files, push it to a **private** repository, and invite a colleague.

Back to [07 · Versioning documents](README.md).
