# check_setup.ps1: verifies a Git/GitHub setup in Windows PowerShell.
# Changes nothing except a temporary test repository, which is deleted at the end.
# Run:  powershell -ExecutionPolicy Bypass -File .\check_setup.ps1

$script:pass = 0; $script:warn = 0; $script:fail = 0
function Ok($m)   { Write-Host "  [ OK ]  $m" -ForegroundColor Green;  $script:pass++ }
function Warn($m) { Write-Host "  [WARN]  $m" -ForegroundColor Yellow; $script:warn++ }
function Bad($m)  { Write-Host "  [FAIL]  $m" -ForegroundColor Red;    $script:fail++ }

Write-Host "Git & GitHub setup check"
Write-Host "------------------------"

# 1. Git installed and recent enough
if (Get-Command git -ErrorAction SilentlyContinue) {
    $verText = (git --version) -join ""
    if ($verText -match '(\d+)\.(\d+)') {
        $major = [int]$Matches[1]; $minor = [int]$Matches[2]
        if ($major -gt 2 -or ($major -eq 2 -and $minor -ge 28)) { Ok "$verText is installed" }
        else { Warn "$verText is old (2.28 or newer recommended). Update it: see 01-setup/windows.md" }
    } else { Warn "could not read the Git version: $verText" }
} else {
    Bad "Git is not installed. See 01-setup/windows.md"
    Write-Host ""; Write-Host "Summary: $script:pass OK, $script:warn warnings, $script:fail failures"; exit 1
}

# 2. Identity
$name  = (git config --global --get user.name)  -join ""
$email = (git config --global --get user.email) -join ""
if ($name)  { Ok "user.name = $name" }   else { Bad 'user.name is not set. Run: git config --global user.name "Your Name"' }
if ($email) { Ok "user.email = $email" } else { Bad 'user.email is not set. Run: git config --global user.email "you@example.org"' }

# 3. Default branch
$branch = (git config --global --get init.defaultBranch) -join ""
if ($branch -eq "main") { Ok "default branch is main" }
else { Warn "default branch is '$branch'. Run: git config --global init.defaultBranch main" }

# 4. Login to GitHub (GitHub CLI or SSH key)
$logged = $false
if (Get-Command gh -ErrorAction SilentlyContinue) {
    gh auth status *> $null
    if ($LASTEXITCODE -eq 0) { Ok "logged in to GitHub with the GitHub CLI"; $logged = $true }
}
if (-not $logged -and (Get-Command ssh -ErrorAction SilentlyContinue)) {
    $out = (ssh -o BatchMode=yes -o ConnectTimeout=5 -o StrictHostKeyChecking=accept-new -T git@github.com 2>&1) -join " "
    if ($out -match "successfully authenticated") { Ok "GitHub accepts your SSH key"; $logged = $true }
}
if (-not $logged) { Warn "not logged in to GitHub (or no internet). See 01-setup/authentication.md" }

# 5. Test commit in a temporary repository
$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("gitcheck_" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmp | Out-Null
Push-Location $tmp
try {
    git init -q *> $null
    "test" | Out-File -Encoding ascii test.txt
    git add test.txt *> $null
    git commit -q -m "setup check" *> $null
    if ($LASTEXITCODE -eq 0) { Ok "can create a repository and a commit" }
    else { Bad "could not create a test commit (check user.name and user.email above)" }
} finally {
    Pop-Location
    Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
}

Write-Host ""
Write-Host "Summary: $script:pass OK, $script:warn warnings, $script:fail failures"
if ($script:fail -gt 0) { exit 1 }
