#!/usr/bin/env bash
# check_setup.sh: verifies a Git/GitHub setup.
# Works in macOS Terminal, Ubuntu Terminal and Git Bash on Windows.
# Changes nothing except a temporary test repository, which is deleted at the end.

pass=0; warn=0; fail=0
ok()   { printf '  [ OK ]  %s\n' "$1"; pass=$((pass+1)); }
warnf(){ printf '  [WARN]  %s\n' "$1"; warn=$((warn+1)); }
bad()  { printf '  [FAIL]  %s\n' "$1"; fail=$((fail+1)); }

echo "Git & GitHub setup check"
echo "------------------------"

# 1. Git installed and recent enough
if command -v git >/dev/null 2>&1; then
  v=$(git --version | sed 's/[^0-9]*\([0-9][0-9.]*\).*/\1/')
  major=${v%%.*}; rest=${v#*.}; minor=${rest%%.*}
  if [ "$major" -gt 2 ] || { [ "$major" -eq 2 ] && [ "$minor" -ge 28 ]; }; then
    ok "Git $v is installed"
  else
    warnf "Git $v is installed but old (2.28 or newer recommended). Update it: see the page for your system in 01-setup"
  fi
else
  bad "Git is not installed. See 01-setup: windows.md, macos.md or ubuntu.md"
  echo; echo "Summary: $pass OK, $warn warnings, $fail failures"; exit 1
fi

# 2. Identity
name=$(git config --global --get user.name)
email=$(git config --global --get user.email)
if [ -n "$name" ]; then ok "user.name = $name"; else bad "user.name is not set. Run: git config --global user.name \"Your Name\""; fi
if [ -n "$email" ]; then ok "user.email = $email"; else bad "user.email is not set. Run: git config --global user.email \"you@example.org\""; fi

# 3. Default branch
branch=$(git config --global --get init.defaultBranch)
if [ "$branch" = "main" ]; then
  ok "default branch is main"
else
  warnf "default branch is '${branch:-unset}'. Run: git config --global init.defaultBranch main"
fi

# 4. Login to GitHub (GitHub CLI or SSH key)
logged=0
if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  ok "logged in to GitHub with the GitHub CLI"; logged=1
elif command -v ssh >/dev/null 2>&1; then
  out=$(ssh -o BatchMode=yes -o ConnectTimeout=5 -o StrictHostKeyChecking=accept-new -T git@github.com 2>&1)
  if printf '%s' "$out" | grep -q "successfully authenticated"; then
    ok "GitHub accepts your SSH key"; logged=1
  fi
fi
if [ "$logged" -eq 0 ]; then
  warnf "not logged in to GitHub (or no internet). See 01-setup/authentication.md"
fi

# 5. Test commit in a temporary repository
tmp=$(mktemp -d 2>/dev/null || mktemp -d -t gitcheck)
if ( cd "$tmp" && git init -q && echo "test" > test.txt && git add test.txt && git commit -q -m "setup check" ) >/dev/null 2>&1; then
  ok "can create a repository and a commit"
else
  bad "could not create a test commit (check user.name and user.email above)"
fi
rm -rf "$tmp"

echo
echo "Summary: $pass OK, $warn warnings, $fail failures"
[ "$fail" -eq 0 ]
