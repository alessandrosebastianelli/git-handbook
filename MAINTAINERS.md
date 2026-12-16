# Maintainers guide

## Publish the handbook

1. Create the repository (suggested name `git-handbook`) in the organisation.
2. Nothing to edit: the workflow `.github/workflows/fix-colab-links.yml` rewrites every "Open in Colab" link to the repository it runs in, on each push to `main`. Move or copy the handbook to another account or organisation and the links fix themselves after the first push (a bot commit "Update Colab links…" appears).
   - Needs *Settings → Actions → General → Workflow permissions* to allow writing (the workflow requests it; an organisation policy can forbid it).
   - On a **fork**, GitHub disables Actions until the owner enables them; or run by hand: `python3 tools/fix_colab_links.py owner/name`.
   - If `main` is protected against direct pushes, the bot commit is rejected: run the script by hand and open a pull request.
3. Push to `main`.

## Colab notebooks and private repositories

The "Open in Colab" buttons open notebooks straight from GitHub. If the repository is **private**, each reader must sign in to GitHub from Colab and authorise access; if that is a hurdle, either keep the handbook repository public (it contains no confidential material) or tell readers to download the `.ipynb` and upload it at <https://colab.research.google.com>.

Notebooks are self-contained sandboxes: they only create folders under the Colab user's home and never touch GitHub.

## Update the content

- Change files through pull requests, like everyone else (the handbook should practise what it preaches).
- The Git commands used in the notebooks are tested automatically (`tools/test_notebooks.py`). The installation steps (Windows, macOS, Ubuntu), the GitHub website steps and `check_setup.ps1` were **not** run on all three systems when this handbook was written: ask one tester per system to follow section 01 and 05 once and report anything that differs.
- When you edit a command, run it again.
- Notebooks and animated figures are *generated*: edit the generators in `tools/` and re-run them (see below), don't hand-edit the `.ipynb`/`.svg`.

## Regenerate generated files

```bash
python3 tools/build_notebooks.py     # writes notebooks/*.ipynb
python3 tools/build_assets.py        # writes assets/*.svg and assets/first-commit.gif (needs Pillow)
```

## Test before releasing

```bash
python3 tools/test_notebooks.py      # runs every notebook's shell cells in a throwaway HOME
bash 01-setup/verify-setup/check_setup.sh
```

`check_setup.ps1` is the PowerShell twin; test it on a Windows machine after changes.

## Open points for the organisation

- Policy on open-source code, licences and intellectual property (see [good practices](06-good-practices/README.md)).
- Licence for this handbook itself (suggested once the policy is known: CC BY 4.0 for the text).
- Who the owners of the GitHub organisation are (at least two people).
- Where a higher-level index (linking the handbooks of several units) will live.

## Suggested next steps

- Template repositories (code, documentation, paper) in the organisation, marked as *template repository*.
- A `.github` repository with default `CONTRIBUTING.md`, issue and pull-request templates.
- Optional: publish this handbook as a website (GitHub Pages / MkDocs).
