# Repository structure

A newcomer should understand any repository in two minutes.

## Minimum content

```
my-project/
├── README.md          what it is, how to install, how to run, who to ask
├── LICENSE            what others may do with it
├── CITATION.cff       how to cite it (for research software and data)
├── .gitignore         what Git must not track
├── docs/              longer documentation
├── src/               code (or: scripts/, notebooks/)
└── data/              small example data only (see "what not to commit")
```

Adapt freely; consistency across the unit matters more than the exact layout.

## README template

```markdown
# Project name

One sentence: what it does and who it is for.

## Install
Step-by-step commands (copy-paste ready), with tested versions.

## Usage
A minimal example that works, with expected output.

## Data
Where the input data come from and how to get them.

## Contributing
How to propose changes (branch + pull request) and who reviews.

## Licence and citation
Licence name; how to cite.

## Contact
Name or team.
```

## Licence (⚠️ confirm the organisation's policy first)

A repository **without** a licence is "all rights reserved": nobody may legally reuse it. Common choices:

| Material | Typical licences |
|---|---|
| Code | MIT or BSD-3-Clause (very permissive), Apache-2.0 (permissive + patent clause), GPL-3.0 (derivatives must stay open) |
| Documentation, text, figures | CC BY 4.0 (reuse with attribution) |
| Data | CC BY 4.0, CC0, or a data-specific licence |

Help picking: <https://choosealicense.com>. In an organisation the choice usually isn't only yours.

## Citation file

`CITATION.cff` lets GitHub show a "Cite this repository" button:

```yaml
cff-version: 1.2.0
message: "If you use this software, please cite it as below."
title: "Project name"
authors:
  - family-names: "Surname"
    given-names: "Name"
    affiliation: "Organisation"
version: 1.0.0
date-released: 2026-01-31
```

## Reproducibility

- Pin versions: `requirements.txt` or `environment.yml`.
- State the Python/R version in the README.
- Record random seeds.
- Tag the exact commit used for a paper (`git tag -a paper-v1`).

## Repository names

Lowercase, words separated by hyphens, descriptive: `lst-anomaly-downloader`, `presto-handbook`. Avoid dates, "final", and personal names.

Back to [Good practices](README.md).
