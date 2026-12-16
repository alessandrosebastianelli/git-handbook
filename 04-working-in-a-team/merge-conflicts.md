# Merge conflicts

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alessandrosebastianelli/git-handbook/blob/main/notebooks/04_merge_conflict.ipynb) *Cause one on purpose and fix it, in a sandbox.*

## What is it?

Git merges different parts of a file automatically. A **conflict** appears only when two branches changed **the same lines** in different ways. Git then stops and asks a human. It is normal, not an error.

## What you see

```bash
git merge origin/main
```

```
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

`git status` lists the files "both modified". Open the file; Git marked the problem:

```
<<<<<<< HEAD
Data source: Sentinel-2
=======
Data source: Landsat 8
>>>>>>> origin/main
```

- Between `<<<<<<<` and `=======`: **your** version.
- Between `=======` and `>>>>>>>`: **their** version.

## How to fix it

1. Open the file and decide: keep yours, theirs, or write a combination. Example result:

   ```
   Data source: Sentinel-2 and Landsat 8
   ```

2. **Delete the three marker lines** (`<<<<<<<`, `=======`, `>>>>>>>`). The file must look like normal text.
3. Tell Git it's solved and finish:

   ```bash
   git add README.md
   git commit -m "Merge origin/main; list both data sources"
   ```

4. Push as usual.

**Panic button:** `git merge --abort` returns everything to how it was before the merge. Nothing is lost.

## How to avoid most conflicts

- Pull often; keep branches short-lived.
- Agree who edits which file or section.
- Small commits and small pull requests.
- Don't reformat whole files (extra spaces, auto-formatting) in the same commit as real changes.

## 📄 For documents

Conflicts in `.docx`, `.xlsx`, `.pptx` can't be resolved by hand because they aren't text. Prevent them: one person edits at a time, or work in text formats. See [07](../07-versioning-documents/README.md).

<details>
<summary>🔬 Going deeper</summary>

- `git checkout --ours <file>` / `git checkout --theirs <file>` pick a whole side (during a merge, "ours" = your branch).
- `git mergetool` opens a visual merge tool; VS Code shows *Accept Current / Incoming / Both* buttons above each conflict.
- `git config --global merge.conflictstyle zdiff3` also shows the common ancestor between the markers, which makes decisions easier.
- `git rerere` remembers how you resolved a conflict and reapplies it.

</details>

Back to [Working in a team](README.md).
