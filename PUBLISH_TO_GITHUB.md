# Publish To GitHub

## Recommended Repository Name

`postgres-ha-deployment-automation`

## Publish Status

Manual push required. This environment does not currently expose GitHub CLI or a visible GitHub token.

## Recommended Topics

Add these topics in the GitHub repository UI after push:

- `postgresql`
- `python`
- `terraform`
- `ansible`
- `devops`
- `database-engineering`
- `high-availability`
- `replication`
- `linux`
- `automation`
- `aws`
- `azure`
- `gcp`

## Recommended Approach

Create a fresh repository with a clean first commit rather than pushing the upstream EnterpriseDB history.

## PowerShell Commands

Run these commands from `C:\Users\Jayesh\Documents\postgres-deployment` after creating an empty GitHub repository named `postgres-ha-deployment-automation` under `jayesh68088`.

```powershell
$repoName = "postgres-ha-deployment-automation"
$publishDir = Join-Path (Split-Path -Parent $PWD) $repoName

if (Test-Path $publishDir) {
    Remove-Item -Recurse -Force $publishDir
}

New-Item -ItemType Directory -Path $publishDir | Out-Null

Get-ChildItem -Force | Where-Object { $_.Name -ne ".git" } | ForEach-Object {
    Copy-Item $_.FullName -Destination $publishDir -Recurse -Force
}

Set-Location $publishDir
git init -b main
git add .
git commit -m "Initial portfolio-ready commit"
git remote add origin https://github.com/jayesh68088/postgres-ha-deployment-automation.git
git push -u origin main
```

## Optional Cleanup After Push

In the GitHub web UI:

1. Add the repository description:
   `Spec-driven PostgreSQL / EPAS deployment automation across cloud, bare metal, and local HA lab environments`
2. Add the topics listed above
3. Pin the repository on your profile if it aligns with the roles you are targeting
