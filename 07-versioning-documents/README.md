# 07 · Versioning documents and other things

Git was born for code but works on **any folder**. What changes is how useful the history is, depending on the file format.

## The key question: can a human read the file as text?

| Format type | Examples | Git can show *what* changed? | Git can merge two people's edits? |
|---|---|---|---|
| **Plain text** | `.md`, `.txt`, `.tex`, `.csv`, `.json`, `.yaml`, `.py`, `.R`, `.svg` | ✅ line by line | ✅ usually automatic |
| **Zipped/binary documents** | `.docx`, `.xlsx`, `.pptx`, `.odt` | ❌ only "file changed" | ❌ no |
| **Fixed output** | `.pdf`, `.png`, `.jpg` | ❌ | ❌ |
| **Notebooks** | `.ipynb` (text, but noisy) | ⚠️ with outputs cleared | ⚠️ |

All of them are **stored and recoverable** (you can always get an old version back). The difference is the comparison and teamwork features.

## What to read next

- [Formats that work well](formats-that-work.md): write in text, export the rest
- [Word, Excel, PowerPoint, PDF](word-excel-powerpoint.md): what to do when you must use them
- [Example: a repository for meeting notes and a paper](example-notes-and-paper.md)

## The 3 rules of thumb

1. **Source in text, outputs generated.** Write the paper in Markdown or LaTeX; export PDF/Word for submission.
2. **Binary files: one editor at a time.** Say it in the PR or in chat ("I'm editing the budget").
3. **Keep big binaries out** unless needed (see [what not to commit](../06-good-practices/what-not-to-commit.md)).

Back to [handbook index](../README.md).
