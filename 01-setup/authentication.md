# Log in to GitHub from your computer

GitHub does not accept your account password in Git commands. You log in once with one of the two methods below; Git then remembers it.

**Never** paste passwords, tokens or private keys into files in a repository or into chats.

## Method A (recommended): GitHub CLI

The `gh` tool logs you in through the browser and sets up Git for you. Same steps on every system.

1. Install `gh`:

   | System | Command |
   |---|---|
   | Windows (PowerShell) | `winget install --id GitHub.cli` |
   | macOS | `brew install gh` |
   | Ubuntu | follow the official instructions at <https://github.com/cli/cli/blob/trunk/docs/install_linux.md> (the version in Ubuntu's own repository can be old) |

   Close and reopen the terminal.

2. Log in:

   ```bash
   gh auth login
   ```

   Answer: **GitHub.com** → **HTTPS** → **Yes** (authenticate Git with your GitHub credentials) → **Login with a web browser**. Copy the one-time code shown, press Enter, paste it in the browser page, and authorise.

3. Check:

   ```bash
   gh auth status
   ```

   You should see "Logged in to github.com".

## Method B: SSH key

Use this if you prefer not to install `gh`, or your organisation requires SSH.

1. Create a key (press Enter to accept defaults; a passphrase is recommended):

   ```bash
   ssh-keygen -t ed25519 -C "you@example.org"
   ```

2. Show the **public** key and copy it (it ends in `.pub`; never share the file without `.pub`):

   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

3. On GitHub: *Settings → SSH and GPG keys → New SSH key*, paste, save.

4. Test:

   ```bash
   ssh -T git@github.com
   ```

   The first time it asks whether to continue; compare the fingerprint with the [official list](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) and type `yes`. Success looks like: *"Hi your-name! You've successfully authenticated, but GitHub does not provide shell access."*

5. When you clone, use the SSH address (`git@github.com:ORG/REPO.git`) instead of the HTTPS one (`https://github.com/ORG/REPO.git`).

## Which one?

| | `gh` (HTTPS) | SSH key |
|---|---|---|
| Setup time | 3 minutes | 5 minutes |
| Works behind strict firewalls | Usually | Sometimes blocked |
| Extras | Create repos and pull requests from the terminal | None |

If in doubt, use Method A.

<details>
<summary>🔬 Going deeper</summary>

- Personal access tokens (fine-grained) can replace the browser login for scripts and servers. Give them the smallest permissions and an expiry date; never commit them.
- Organisations can require SSO authorisation for tokens and keys: *Settings → … → Configure SSO* next to the key or token.
- Sign commits (`git config --global commit.gpgsign true`) if your team requires verified commits.

</details>

Next: [Setup checker](verify-setup/README.md).
