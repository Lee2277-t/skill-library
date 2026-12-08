#Requires -Version 5.1
<#
.SYNOPSIS
    Install or update the upstream ppt-master repository used by this skill.

.DESCRIPTION
    The upstream skill package is no longer vendored in this repository.
    This script clones https://github.com/hugohe3/ppt-master (shallow) into
    <skill>/upstream on first use, and fast-forwards it on later runs.

    The upstream skill itself lives in upstream/skills/ppt-master/ after the
    clone; this repository never modifies the upstream content.

.NOTES
    Upstream : https://github.com/hugohe3/ppt-master
    License  : MIT, Copyright (c) 2025-2026 Hugo He (see upstream/LICENSE)
    Target   : <skill>/upstream
#>
[CmdletBinding()]
param(
    [string]$Remote = 'https://github.com/hugohe3/ppt-master.git'
)

$ErrorActionPreference = 'Stop'

$SourceUrl = 'https://github.com/hugohe3/ppt-master'
$skillDir = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$target = Join-Path $skillDir 'upstream'
$skillRoot = Join-Path $target 'skills\ppt-master'

Write-Host "Source : $SourceUrl"
Write-Host "License: MIT (Copyright (c) 2025-2026 Hugo He)"
Write-Host "Target : $target"
Write-Host ''

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error 'git was not found on PATH. Install Git, then run this script again.'
    exit 1
}

if (Test-Path -LiteralPath (Join-Path $target '.git')) {
    Write-Host 'Upstream checkout already exists, running: git pull --ff-only'
    & git -C $target pull --ff-only
    if ($LASTEXITCODE -ne 0) {
        Write-Error ("git pull failed (exit $LASTEXITCODE). If upstream rewrote history, " +
            "delete '$target' and run this script again.")
        exit 1
    }
}
elseif (Test-Path -LiteralPath $target) {
    $existing = @(Get-ChildItem -LiteralPath $target -Force -ErrorAction SilentlyContinue)
    if ($existing.Count -gt 0) {
        Write-Error ("'$target' exists but is not a git checkout (it may be a partial or " +
            "legacy copy). Move or delete it, then run this script again.")
        exit 1
    }
    Remove-Item -LiteralPath $target -Force
    & git clone --depth 1 $Remote $target
    if ($LASTEXITCODE -ne 0) {
        Write-Error ("git clone failed (exit $LASTEXITCODE). Check network access to " +
            "$SourceUrl and try again.")
        exit 1
    }
}
else {
    & git clone --depth 1 $Remote $target
    if ($LASTEXITCODE -ne 0) {
        Write-Error ("git clone failed (exit $LASTEXITCODE). Check network access to " +
            "$SourceUrl and try again.")
        exit 1
    }
}

if (-not (Test-Path -LiteralPath (Join-Path $skillRoot 'SKILL.md'))) {
    Write-Error ("Install finished but '$skillRoot\SKILL.md' is missing. " +
        "The upstream layout may have changed; report this to the repository owner.")
    exit 1
}

Write-Host ''
Write-Host 'Upstream installed.'
Write-Host "  Source URL : $SourceUrl"
Write-Host "  License    : MIT - see $(Join-Path $target 'LICENSE')"
Write-Host "  Skill root : $skillRoot"
Write-Host '  This repository does not modify any file under upstream/.'
Write-Host 'Re-run this script later to update: git pull --ff-only'
