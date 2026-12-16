# Formats that work well with Git

## Markdown (`.md`): the easiest start

Plain text with light markup. GitHub shows it formatted, and diffs are readable.

```markdown
# Title
## Section
Some **bold** and *italic* text.

- a list item
- another

| Column A | Column B |
|---|---|
| 1 | 2 |

![A figure](figures/map.png)
```

Convert to Word/PDF/HTML when needed with [Pandoc](https://pandoc.org): `pandoc report.md -o report.docx`.

**Tip:** write **one sentence per line** (or break lines at natural pauses). Git compares by line, so a small edit then shows as one small change instead of a whole paragraph.

## LaTeX (`.tex`) for papers

Text again: history, branches and conflicts work as for code. Commit the `.tex`, `.bib` and figures; ignore build files:

```gitignore
*.aux
*.log
*.out
*.synctex.gz
*.pdf
```

(Keep a `.pdf` only for important milestones, e.g. the submitted version, ideally as a tag/release rather than in the normal history.)

## CSV, JSON, YAML

Small tables, configurations, metadata: perfect. For large tables, commit a sample and document where the full data are.

## Diagrams

Mermaid (as used in this handbook) is text and GitHub draws it:

````markdown
```mermaid
flowchart LR
  Data --> Processing --> Report
```
````

## Jupyter notebooks

Text, but with images and outputs inside. Clear outputs before committing (*Edit → Clear all outputs*) or use `nbstripout`, otherwise every diff is a wall of noise.

## Choosing a format: quick guide

| I write… | Use | Export to |
|---|---|---|
| Minutes, notes, documentation | Markdown | PDF/HTML/Word via Pandoc |
| Paper with equations and bibliography | LaTeX | PDF |
| Report others will edit in Word | Word (see next page) | – |
| Small data table | CSV | – |
| Diagram | Mermaid / SVG | PNG |

Back to [07 · Versioning documents](README.md).
