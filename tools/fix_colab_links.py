#!/usr/bin/env python3
"""Points every "Open in Colab" link at the repository this handbook lives in.

In GitHub Actions it reads GITHUB_REPOSITORY (owner/name) and DEFAULT_BRANCH.
By hand:  python3 tools/fix_colab_links.py owner/name [branch]
Safe to run many times: it only rewrites links of the form
https://colab.research.google.com/github/<owner>/<repo>/blob/<branch>/...
"""
import os
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
repo = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY")
branch = sys.argv[2] if len(sys.argv) > 2 else (os.environ.get("DEFAULT_BRANCH") or "main")
if not repo or repo.count("/") != 1:
    sys.exit("usage: fix_colab_links.py owner/name [branch]")

pattern = re.compile(r"(colab\.research\.google\.com/github/)[^/\s)\"']+/[^/\s)\"']+/blob/[^/\s)\"']+/")
changed = 0
for f in list(root.rglob("*.md")) + list(root.rglob("*.ipynb")):
    if ".git" in f.parts:
        continue
    text = f.read_text(encoding="utf-8")
    new = pattern.sub(lambda m: "%s%s/blob/%s/" % (m.group(1), repo, branch), text)
    if new != text:
        f.write_text(new, encoding="utf-8")
        changed += 1
        print("updated", f.relative_to(root))
print("%d file(s) updated for %s@%s" % (changed, repo, branch))
