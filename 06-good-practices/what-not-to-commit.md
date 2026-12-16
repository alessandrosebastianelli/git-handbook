# What not to commit

## 1. Secrets

Passwords, API keys, access tokens, private keys (`id_ed25519` without `.pub`), `.env` files, cloud credentials.

**Why:** Git remembers everything. Deleting a secret in a later commit does **not** remove it from history, and bots scan GitHub for leaked keys within minutes.

**Prevent:**
- Keep secrets in environment variables or a local file that is in `.gitignore` (e.g. `.env`).
- Commit an example file with fake values: `.env.example`.

**If it already happened:**
1. **Revoke / change the secret immediately.** This is the only real fix.
2. Tell the repository owner.
3. Optionally clean the history (advanced, below). Treat the secret as burned anyway.

## 2. Large and generated files

| Don't commit | Instead |
|---|---|
| Large data (satellite scenes, NetCDF, GeoTIFF, model weights) | Store on a data server/cloud/Zenodo; commit a **script that downloads it** and a README describing where it comes from |
| Results you can regenerate (figures, caches) | Commit the code that produces them |
| Environments and caches (`venv/`, `__pycache__/`, `node_modules/`) | Commit `requirements.txt` / `environment.yml` |
| Editor and system junk (`.DS_Store`, `Thumbs.db`, `.idea/`) | `.gitignore` |

GitHub blocks single files larger than 100 MB and warns from 50 MB. Even below that, big files slow every clone for everybody, forever.

## 3. A starter `.gitignore`

```gitignore
# system
.DS_Store
Thumbs.db

# Python
__pycache__/
*.pyc
.venv/
.ipynb_checkpoints/

# secrets
.env
*.pem
*.key

# data and outputs
data/raw/
*.nc
*.tif
outputs/
```

Ready-made templates for any language: <https://github.com/github/gitignore>.

## 4. Already committed something you shouldn't have?

Adding it to `.gitignore` does not stop tracking a file that is already tracked:

```bash
git rm --cached <file>        # stop tracking, keep the file on disk
git commit -m "Stop tracking <file>"
```

<details>
<summary>🔬 Going deeper</summary>

- **Git LFS** (Large File Storage) keeps big binaries outside the normal history: `git lfs install`, `git lfs track "*.nc"`. Check quota and cost in your organisation's plan first.
- **Removing a file from the whole history:** `git filter-repo` (preferred over the old `filter-branch`) rewrites history; everyone must re-clone afterwards, and the old objects can survive in forks and caches. It is damage control, not a substitute for revoking the secret.
- **Pre-commit hooks** (`pre-commit` framework) and GitHub **secret scanning / push protection** catch many leaks before or when they are pushed.
- **Notebooks:** outputs (images, data) bloat `.ipynb` files; clean them with `nbstripout` or *Clear all outputs* before committing.
- **Global ignore file:** `git config --global core.excludesfile ~/.gitignore_global` for personal junk across all repos.

</details>

Back to [Good practices](README.md).
