#!/usr/bin/env python3
"""Runs every %%bash cell of every notebook in a throwaway HOME and checks the exit codes.

Usage: python3 tools/test_notebooks.py
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECT = {  # notebook -> text that must appear somewhere in its output
    "02_branches_and_merge.ipynb": ["Fast-forward", "Merge made by"],
    "03_two_colleagues.ipynb": ["rejected", "Push rejected: expected"],
    "04_merge_conflict.ipynb": ["CONFLICT", "Conflict! Expected", "Data source: Sentinel-2 (10 m) and Landsat 8"],
}

failed = 0
for nb_path in sorted((ROOT / "notebooks").glob("*.ipynb")):
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    home = tempfile.mkdtemp(prefix="nbtest_")
    env = {"PATH": os.environ["PATH"], "HOME": home, "GIT_CONFIG_NOSYSTEM": "1", "LC_ALL": "C.UTF-8"}
    seen = ""
    n = 0
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        src = "".join(cell["source"])
        assert src.startswith("%%bash\n"), (nb_path.name, src[:40])
        script = src[len("%%bash\n"):]
        r = subprocess.run(["bash", "-c", script], cwd=home, env=env, capture_output=True, text=True)
        seen += r.stdout + r.stderr
        n += 1
        if r.returncode != 0:
            failed += 1
            print("FAIL", nb_path.name, "cell", n, "exit", r.returncode)
            print(script)
            print(r.stdout, r.stderr)
    # idempotence: run all cells a second time ("re-run from the top")
    for cell in nb["cells"]:
        if cell["cell_type"] == "code":
            script = "".join(cell["source"])[len("%%bash\n"):]
            r = subprocess.run(["bash", "-c", script], cwd=home, env=env, capture_output=True, text=True)
            if r.returncode != 0:
                failed += 1
                print("FAIL on re-run", nb_path.name, r.stdout, r.stderr)
                break
    for needle in EXPECT.get(nb_path.name, []):
        if needle not in seen:
            failed += 1
            print("MISSING expected text in", nb_path.name, ":", needle)
    print("ok" if not failed else "...", nb_path.name, "-", n, "code cells")

sys.exit(1 if failed else 0)
