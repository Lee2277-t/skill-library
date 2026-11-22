[CmdletBinding()]
param(
    [string]$Target = "UserTemp,CodexTemp",

    [ValidateRange(1, 3650)]
    [int]$OlderThanDays = 7,

    [switch]$Apply
)

$ErrorActionPreference = "Stop"
$cutoffUtc = [DateTime]::UtcNow.AddDays(-$OlderThanDays)
$allowedTargets = @("UserTemp", "CodexTemp")
$targetNames = @($Target -split "\s*,\s*" | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
foreach ($targetName in $targetNames) {
    if ($targetName -notin $allowedTargets) {
        throw "Unsupported cleanup target: $targetName"
    }
}
if ($targetNames.Count -eq 0) {
    throw "At least one cleanup target is required."
}

function Resolve-NormalizedPath {
    param([string]$InputPath)

    $expanded = [Environment]::ExpandEnvironmentVariables($InputPath)
    $resolved = [IO.Path]::GetFullPath($expanded)
    return $resolved.TrimEnd('\', '/')
}

function Get-CodexHome {
    if (-not [string]::IsNullOrWhiteSpace($env:CODEX_HOME)) {
        return Resolve-NormalizedPath $env:CODEX_HOME
    }
    return Resolve-NormalizedPath (Join-Path $HOME ".codex")
}

function Get-CleanupTarget {
    param([string]$Name)

    switch ($Name) {
        "UserTemp" {
            return [pscustomobject]@{
                Name = $Name
                Path = Resolve-NormalizedPath $env:TEMP
            }
        }
        "CodexTemp" {
            return [pscustomobject]@{
                Name = $Name
                Path = Resolve-NormalizedPath (Join-Path (Get-CodexHome) ".tmp")
            }
        }
        default {
            throw "Unsupported cleanup target: $Name"
        }
    }
}

function Assert-SafeTarget {
    param([object]$TargetInfo)

    if (-not (Test-Path -LiteralPath $TargetInfo.Path)) {
        return $false
    }

    $item = Get-Item -LiteralPath $TargetInfo.Path -Force -ErrorAction Stop
    if (-not $item.PSIsContainer) {
        throw "Cleanup target is not a directory: $($TargetInfo.Path)"
    }
    if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
        throw "Refusing reparse-point cleanup root: $($TargetInfo.Path)"
    }
    if ($item.Parent.FullName -eq (Resolve-NormalizedPath "$env:SystemDrive\")) {
        throw "Refusing drive-root cleanup target: $($TargetInfo.Path)"
    }
    return $true
}

function Invoke-ScopedTempCleanup {
    param([string]$Name)

    $targetInfo = Get-CleanupTarget $Name
    if (-not (Assert-SafeTarget $targetInfo)) {
        return [pscustomobject]@{
            Target = $Name
            Path = $targetInfo.Path
            Status = "missing"
            MatchedFiles = 0
            MatchedMiB = [double]0
            DeletedFiles = 0
            DeletedMiB = [double]0
            SkippedReparsePoints = 0
            FailedFiles = 0
            FailureSamples = @()
        }
    }

    $stack = New-Object 'System.Collections.Generic.Stack[string]'
    $stack.Push($targetInfo.Path)
    [int64]$matchedBytes = 0
    [int64]$deletedBytes = 0
    $matchedFiles = 0
    $deletedFiles = 0
    $skippedReparsePoints = 0
    $failedFiles = 0
    $failures = New-Object System.Collections.Generic.List[string]

    while ($stack.Count -gt 0) {
        $directory = $stack.Pop()
        try {
            $children = Get-ChildItem -LiteralPath $directory -Force -ErrorAction Stop
        }
        catch {
            $failedFiles++
            $failures.Add("read $directory :: $($_.Exception.Message)")
            continue
        }

        foreach ($item in $children) {
            if ($item.PSIsContainer) {
                if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                    $skippedReparsePoints++
                    continue
                }
                $stack.Push($item.FullName)
                continue
            }

            if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                $skippedReparsePoints++
                continue
            }
            if ($item.LastWriteTimeUtc -ge $cutoffUtc) {
                continue
            }

            $matchedFiles++
            $matchedBytes += [int64]$item.Length
            if (-not $Apply) {
                continue
            }

            try {
                $length = [int64]$item.Length
                Remove-Item -LiteralPath $item.FullName -Force -ErrorAction Stop
                $deletedFiles++
                $deletedBytes += $length
            }
            catch {
                $failedFiles++
                $failures.Add("$($item.FullName) :: $($_.Exception.Message)")
            }
        }
    }

    return [pscustomobject]@{
        Target = $Name
        Path = $targetInfo.Path
        Status = if ($Apply) { "applied" } else { "preview" }
        MatchedFiles = $matchedFiles
        MatchedMiB = [math]::Round($matchedBytes / 1MB, 2)
        DeletedFiles = $deletedFiles
        DeletedMiB = [math]::Round($deletedBytes / 1MB, 2)
        SkippedReparsePoints = $skippedReparsePoints
        FailedFiles = $failedFiles
        FailureSamples = @($failures | Select-Object -First 5)
    }
}

$results = foreach ($targetName in ($targetNames | Select-Object -Unique)) {
    Invoke-ScopedTempCleanup -Name $targetName
}

$results | Format-List
