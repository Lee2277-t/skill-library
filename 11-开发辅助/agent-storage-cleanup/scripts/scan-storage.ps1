[CmdletBinding()]
param(
    [ValidateSet("Codex", "Windows", "Custom")]
    [string]$Mode = "Codex",

    [string[]]$Path = @(),

    [ValidateRange(1, 200)]
    [int]$Top = 25,

    [ValidateRange(0, 3650)]
    [int]$OlderThanDays = 7,

    [ValidateSet("Markdown", "Json")]
    [string]$Format = "Markdown",

    [string]$OutputPath,

    [switch]$Deep
)

$ErrorActionPreference = "Stop"
$cutoffUtc = [DateTime]::UtcNow.AddDays(-$OlderThanDays)
$scanErrors = New-Object System.Collections.Generic.List[string]
$monitored = New-Object System.Collections.Generic.List[object]
$candidates = New-Object System.Collections.Generic.List[object]
$protected = New-Object System.Collections.Generic.List[object]
$volumes = New-Object System.Collections.Generic.List[object]

function Resolve-NormalizedPath {
    param([string]$InputPath)

    if ([string]::IsNullOrWhiteSpace($InputPath)) {
        return $null
    }

    try {
        $expanded = [Environment]::ExpandEnvironmentVariables($InputPath)
        return [IO.Path]::GetFullPath($expanded).TrimEnd('\', '/')
    }
    catch {
        return $null
    }
}

function Get-CodexHome {
    if (-not [string]::IsNullOrWhiteSpace($env:CODEX_HOME)) {
        return Resolve-NormalizedPath $env:CODEX_HOME
    }
    return Resolve-NormalizedPath (Join-Path $HOME ".codex")
}

function Get-PathStats {
    param(
        [string]$InputPath,
        [DateTime]$OldFileCutoffUtc
    )

    $resolved = Resolve-NormalizedPath $InputPath
    if ($null -eq $resolved -or -not (Test-Path -LiteralPath $resolved)) {
        return [pscustomobject]@{
            Path = $resolved
            Exists = $false
            TotalBytes = [int64]0
            FileCount = 0
            OldBytes = [int64]0
            OldFileCount = 0
            LastWriteUtc = $null
            SkippedReparsePoints = 0
        }
    }

    $item = Get-Item -LiteralPath $resolved -Force -ErrorAction Stop
    if (-not $item.PSIsContainer) {
        $isOld = $item.LastWriteTimeUtc -lt $OldFileCutoffUtc
        return [pscustomobject]@{
            Path = $resolved
            Exists = $true
            TotalBytes = [int64]$item.Length
            FileCount = 1
            OldBytes = if ($isOld) { [int64]$item.Length } else { [int64]0 }
            OldFileCount = if ($isOld) { 1 } else { 0 }
            LastWriteUtc = $item.LastWriteTimeUtc.ToString("o")
            SkippedReparsePoints = 0
        }
    }

    $totalBytes = [int64]0
    $oldBytes = [int64]0
    $fileCount = 0
    $oldFileCount = 0
    $skippedReparsePoints = 0
    $lastWriteUtc = $item.LastWriteTimeUtc
    $stack = New-Object 'System.Collections.Generic.Stack[string]'
    $stack.Push($resolved)

    while ($stack.Count -gt 0) {
        $directory = $stack.Pop()
        try {
            $children = Get-ChildItem -LiteralPath $directory -Force -ErrorAction Stop
        }
        catch {
            $scanErrors.Add("Could not read ${directory}: $($_.Exception.Message)")
            continue
        }

        foreach ($child in $children) {
            if ($child.PSIsContainer) {
                if (($child.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                    $skippedReparsePoints++
                    continue
                }
                $stack.Push($child.FullName)
                continue
            }

            $fileCount++
            $totalBytes += [int64]$child.Length
            if ($child.LastWriteTimeUtc -gt $lastWriteUtc) {
                $lastWriteUtc = $child.LastWriteTimeUtc
            }
            if ($child.LastWriteTimeUtc -lt $OldFileCutoffUtc) {
                $oldFileCount++
                $oldBytes += [int64]$child.Length
            }
        }
    }

    return [pscustomobject]@{
        Path = $resolved
        Exists = $true
        TotalBytes = $totalBytes
        FileCount = $fileCount
        OldBytes = $oldBytes
        OldFileCount = $oldFileCount
        LastWriteUtc = $lastWriteUtc.ToString("o")
        SkippedReparsePoints = $skippedReparsePoints
    }
}

function Add-MonitoredPath {
    param(
        [string]$InputPath,
        [string]$Category,
        [string]$Risk = "review"
    )

    $stats = Get-PathStats -InputPath $InputPath -OldFileCutoffUtc $cutoffUtc
    if (-not $stats.Exists -or $stats.TotalBytes -eq 0) {
        return
    }

    $monitored.Add([pscustomobject]@{
        Path = $stats.Path
        Category = $Category
        TotalBytes = $stats.TotalBytes
        FileCount = $stats.FileCount
        OldBytes = $stats.OldBytes
        OldFileCount = $stats.OldFileCount
        LastWriteUtc = $stats.LastWriteUtc
        Risk = $Risk
    })
}

function Add-Candidate {
    param(
        [object]$Stats,
        [string]$Risk,
        [string]$Action,
        [string]$Reason,
        [Nullable[int64]]$ReclaimableBytes,
        [Nullable[int]]$OldFileCount
    )

    if ($null -eq $Stats -or -not $Stats.Exists -or $Stats.TotalBytes -eq 0) {
        return
    }

    $estimatedBytes = if ($null -ne $ReclaimableBytes) {
        [int64]$ReclaimableBytes
    }
    else {
        [int64]$Stats.OldBytes
    }
    $estimatedFiles = if ($null -ne $OldFileCount) {
        [int]$OldFileCount
    }
    else {
        [int]$Stats.OldFileCount
    }

    $candidates.Add([pscustomobject]@{
        Path = $Stats.Path
        Risk = $Risk
        TotalBytes = $Stats.TotalBytes
        ReclaimableBytes = $estimatedBytes
        OldFileCount = $estimatedFiles
        Action = $Action
        Reason = $Reason
    })
}

function Add-ProtectedPath {
    param(
        [string]$InputPath,
        [string]$Reason
    )

    $stats = Get-PathStats -InputPath $InputPath -OldFileCutoffUtc $cutoffUtc
    if (-not $stats.Exists -or $stats.TotalBytes -eq 0) {
        return
    }

    $protected.Add([pscustomobject]@{
        Path = $stats.Path
        TotalBytes = $stats.TotalBytes
        FileCount = $stats.FileCount
        Reason = $Reason
    })
}

function Add-DirectoryChildren {
    param(
        [string]$ParentPath,
        [string]$Category
    )

    $resolved = Resolve-NormalizedPath $ParentPath
    if ($null -eq $resolved -or -not (Test-Path -LiteralPath $resolved)) {
        return
    }

    try {
        $children = Get-ChildItem -LiteralPath $resolved -Directory -Force -ErrorAction Stop
    }
    catch {
        $scanErrors.Add("Could not enumerate ${resolved}: $($_.Exception.Message)")
        return
    }

    foreach ($child in $children) {
        if (($child.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
            continue
        }
        Add-MonitoredPath -InputPath $child.FullName -Category "$Category/$($child.Name)" -Risk "review"
    }
}

function Get-SafeDriveVolumes {
    foreach ($drive in [IO.DriveInfo]::GetDrives()) {
        try {
            if (-not $drive.IsReady -or $drive.DriveType -notin @(
                [IO.DriveType]::Fixed,
                [IO.DriveType]::Removable
            )) {
                continue
            }
            $volumes.Add([pscustomobject]@{
                Root = $drive.RootDirectory.FullName
                Label = $drive.VolumeLabel
                Format = $drive.DriveFormat
                TotalBytes = [int64]$drive.TotalSize
                FreeBytes = [int64]$drive.AvailableFreeSpace
            })
        }
        catch {
            $scanErrors.Add("Could not read a disk volume: $($_.Exception.Message)")
        }
    }
}

function Get-TopFiles {
    param(
        [string]$InputPath,
        [int]$Limit
    )

    $resolved = Resolve-NormalizedPath $InputPath
    if ($null -eq $resolved -or -not (Test-Path -LiteralPath $resolved)) {
        return @()
    }

    try {
        return @(
            Get-ChildItem -LiteralPath $resolved -File -Recurse -Force -ErrorAction SilentlyContinue |
                Sort-Object Length -Descending |
                Select-Object -First $Limit |
                ForEach-Object {
                    [pscustomobject]@{
                        Path = $_.FullName
                        Bytes = [int64]$_.Length
                        LastWriteUtc = $_.LastWriteTimeUtc.ToString("o")
                    }
                }
        )
    }
    catch {
        $scanErrors.Add("Could not list top files in ${resolved}: $($_.Exception.Message)")
        return @()
    }
}

function Add-PackageCacheScan {
    $cacheLocations = @(
        @{ Path = (Join-Path $env:LOCALAPPDATA "npm-cache"); Name = "npm"; Risk = "low"; Command = "npm cache clean --force" },
        @{ Path = (Join-Path $env:LOCALAPPDATA "pip\Cache"); Name = "pip"; Risk = "low"; Command = "py -m pip cache purge" },
        @{ Path = (Join-Path $env:LOCALAPPDATA "Yarn\Cache"); Name = "yarn"; Risk = "low"; Command = "yarn cache clean" },
        @{ Path = (Join-Path $env:LOCALAPPDATA "pnpm\store"); Name = "pnpm"; Risk = "low"; Command = "pnpm store prune" },
        @{ Path = (Join-Path $env:USERPROFILE ".nuget\packages"); Name = "NuGet"; Risk = "low"; Command = "dotnet nuget locals all --clear" },
        @{ Path = (Join-Path $env:LOCALAPPDATA "ms-playwright"); Name = "Playwright"; Risk = "review"; Command = "Remove browser builds through Playwright tooling after approval" },
        @{ Path = (Join-Path $env:USERPROFILE ".cache\puppeteer"); Name = "Puppeteer"; Risk = "review"; Command = "Remove cached browsers through Puppeteer tooling after approval" },
        @{ Path = (Join-Path $env:USERPROFILE ".cache\huggingface"); Name = "Hugging Face"; Risk = "review"; Command = "Use huggingface-cli cache delete after approval" },
        @{ Path = (Join-Path $env:USERPROFILE ".cache\torch"); Name = "Torch"; Risk = "review"; Command = "Review model/data ownership before cleanup" }
    )

    foreach ($cache in $cacheLocations) {
        $stats = Get-PathStats -InputPath $cache.Path -OldFileCutoffUtc $cutoffUtc
        if (-not $stats.Exists -or $stats.TotalBytes -eq 0) {
            continue
        }

        Add-MonitoredPath -InputPath $stats.Path -Category "developer-cache/$($cache.Name)" -Risk "review"
        Add-Candidate -Stats $stats -Risk $cache.Risk -Action $cache.Command -Reason "$($cache.Name) cache cleanup can remove offline data or require re-downloading; use its supported cleanup path." -ReclaimableBytes $stats.TotalBytes -OldFileCount $stats.FileCount
    }
}

function Add-CodexScan {
    $codexHome = Get-CodexHome
    if ($null -eq $codexHome -or -not (Test-Path -LiteralPath $codexHome)) {
        $scanErrors.Add("Codex home was not found.")
        return
    }

    Add-MonitoredPath -InputPath $codexHome -Category "codex-home" -Risk "review"
    Add-DirectoryChildren -ParentPath $codexHome -Category "codex-child"

    $codexProtected = @(
        @{ Path = (Join-Path $codexHome "sessions"); Reason = "Chat history; use supported Codex session management." },
        @{ Path = (Join-Path $codexHome "plugins"); Reason = "Installed plugins." },
        @{ Path = (Join-Path $codexHome "skills"); Reason = "Installed skills." },
        @{ Path = (Join-Path $codexHome "generated_images"); Reason = "Generated image assets may be deliverables; inspect before cleanup." },
        @{ Path = (Join-Path $codexHome "visualizations"); Reason = "Generated visualization artifacts may be deliverables." },
        @{ Path = (Join-Path $codexHome ".sandbox-bin"); Reason = "Sandbox runtime binaries required by current Codex features." },
        @{ Path = (Join-Path $codexHome "cache"); Reason = "Runtime cache; preserve unless the owning feature documents a safe cleanup path." },
        @{ Path = (Join-Path $codexHome "sqlite"); Reason = "Codex-managed application state." },
        @{ Path = (Join-Path $codexHome "plans"); Reason = "Codex planning data." },
        @{ Path = (Join-Path $codexHome "attachments"); Reason = "User or task attachments." }
    )
    foreach ($entry in $codexProtected) {
        Add-ProtectedPath -InputPath $entry.Path -Reason $entry.Reason
    }

    Get-ChildItem -LiteralPath $codexHome -File -Force -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -match '^state_.*\.sqlite(?:-(?:wal|shm))?$' } |
        ForEach-Object {
            $protected.Add([pscustomobject]@{
                Path = $_.FullName
                TotalBytes = [int64]$_.Length
                FileCount = 1
                Reason = "Codex state database or journal."
            })
        }

    foreach ($scratchName in @("tmp", "temp", ".tmp", "cache", ".cache")) {
        $scratchPath = Join-Path $codexHome $scratchName
        $stats = Get-PathStats -InputPath $scratchPath -OldFileCutoffUtc $cutoffUtc
        if ($stats.Exists -and $stats.OldBytes -gt 0) {
            Add-Candidate -Stats $stats -Risk "low" -Action "Review and remove only files older than $OlderThanDays days after approval." -Reason "Codex-owned scratch path; sessions/state/skills/plugins are excluded."
        }
    }

    $codexProjects = Join-Path $HOME "Documents\Codex"
    if (Test-Path -LiteralPath $codexProjects) {
        Add-MonitoredPath -InputPath $codexProjects -Category "codex-task-root" -Risk "review"
        Add-ProtectedPath -InputPath $codexProjects -Reason "Task deliverables may contain user-created output; inspect exact files before any cleanup."
    }

}

function Add-WindowsScan {
    $tempPath = Resolve-NormalizedPath $env:TEMP
    $winTempPath = Resolve-NormalizedPath "C:\Windows\Temp"
    foreach ($temp in @($tempPath, $winTempPath)) {
        $stats = Get-PathStats -InputPath $temp -OldFileCutoffUtc $cutoffUtc
        Add-MonitoredPath -InputPath $temp -Category "temporary-files" -Risk "low"
        if ($stats.Exists -and $stats.OldBytes -gt 0) {
            Add-Candidate -Stats $stats -Risk "low" -Action "Remove only old files in use-checked temp locations after approval." -Reason "Temporary files older than $OlderThanDays days; active and locked files must be skipped."
        }
    }

    $downloads = Join-Path $HOME "Downloads"
    if ($Deep) {
        Add-MonitoredPath -InputPath $env:LOCALAPPDATA -Category "local-app-data" -Risk "review"
        Add-MonitoredPath -InputPath $env:APPDATA -Category "roaming-app-data" -Risk "review"
        Add-MonitoredPath -InputPath (Join-Path $env:LOCALAPPDATA "..\LocalLow") -Category "local-low-app-data" -Risk "review"

        foreach ($userFolderName in @("Desktop", "Documents", "Downloads", "Pictures", "Videos")) {
            $userFolder = Join-Path $HOME $userFolderName
            Add-MonitoredPath -InputPath $userFolder -Category "user-folder/$userFolderName" -Risk "review"
        }

        $documents = Join-Path $HOME "Documents"
        Add-ProtectedPath -InputPath $documents -Reason "User documents are protected."
    }

    Add-MonitoredPath -InputPath $downloads -Category "downloads" -Risk "review"
    Add-ProtectedPath -InputPath $downloads -Reason "User downloads require item-by-item review."

}

function Add-CustomScan {
    if ($Path.Count -eq 0) {
        throw "Custom mode requires at least one -Path value."
    }

    foreach ($target in $Path) {
        $stats = Get-PathStats -InputPath $target -OldFileCutoffUtc $cutoffUtc
        if (-not $stats.Exists) {
            $scanErrors.Add("Custom path does not exist: $target")
            continue
        }
        Add-MonitoredPath -InputPath $stats.Path -Category "custom" -Risk "review"
    }
}

function Format-Bytes {
    param([Nullable[int64]]$Bytes)
    if ($null -eq $Bytes) {
        return "n/a"
    }

    $value = [double]$Bytes
    foreach ($unit in @("B", "KiB", "MiB", "GiB", "TiB")) {
        if ([Math]::Abs($value) -lt 1024 -or $unit -eq "TiB") {
            return ("{0:N2} {1}" -f $value, $unit)
        }
        $value /= 1024
    }
    return "$Bytes B"
}

function Convert-ToMarkdown {
    param([object]$Report)

    $lines = New-Object System.Collections.Generic.List[string]
    $lines.Add("# Agent Storage Audit")
    $lines.Add("")
    $lines.Add("- Generated: $($Report.GeneratedAtUtc)")
    $lines.Add("- Mode: $($Report.Mode)")
    $lines.Add("- Age threshold: $($Report.OlderThanDays) days")
    $lines.Add("- Deletion performed: no")
    $lines.Add("")

    if ($Report.Volumes.Count -gt 0) {
        $lines.Add("## Volumes")
        $lines.Add("")
        $lines.Add("| Root | Label | Free | Total |")
        $lines.Add("| --- | --- | ---: | ---: |")
        foreach ($volume in $Report.Volumes) {
            $lines.Add("| $($volume.Root) | $($volume.Label) | $(Format-Bytes $volume.FreeBytes) | $(Format-Bytes $volume.TotalBytes) |")
        }
        $lines.Add("")
    }

    $lines.Add("## Largest Monitored Paths")
    $lines.Add("")
    if ($Report.Monitored.Count -eq 0) {
        $lines.Add("No monitored paths were found.")
    }
    else {
        $lines.Add("| Size | Files | Risk | Category | Path |")
        $lines.Add("| ---: | ---: | --- | --- | --- |")
        foreach ($item in $Report.Monitored) {
            $lines.Add("| $(Format-Bytes $item.TotalBytes) | $($item.FileCount) | $($item.Risk) | $($item.Category) | $($item.Path) |")
        }
    }
    $lines.Add("")

    $lines.Add("## Cleanup Candidates")
    $lines.Add("")
    if ($Report.Candidates.Count -eq 0) {
        $lines.Add("No cleanup candidates were identified.")
    }
    else {
        $lines.Add("| Risk | Reclaimable estimate | Total | Action | Path | Reason |")
        $lines.Add("| --- | ---: | ---: | --- | --- | --- |")
        foreach ($item in $Report.Candidates) {
            $lines.Add("| $($item.Risk) | $(Format-Bytes $item.ReclaimableBytes) | $(Format-Bytes $item.TotalBytes) | $($item.Action) | $($item.Path) | $($item.Reason) |")
        }
    }
    $lines.Add("")

    $lines.Add("## Protected")
    $lines.Add("")
    if ($Report.Protected.Count -eq 0) {
        $lines.Add("No protected paths were measured.")
    }
    else {
        $lines.Add("| Size | Files | Reason | Path |")
        $lines.Add("| ---: | ---: | --- | --- |")
        foreach ($item in $Report.Protected) {
            $lines.Add("| $(Format-Bytes $item.TotalBytes) | $($item.FileCount) | $($item.Reason) | $($item.Path) |")
        }
    }
    $lines.Add("")

    if ($Report.Errors.Count -gt 0) {
        $lines.Add("## Scan Errors")
        $lines.Add("")
        foreach ($errorItem in $Report.Errors) {
            $lines.Add("- $errorItem")
        }
        $lines.Add("")
    }

    return ($lines -join [Environment]::NewLine)
}

try {
    Get-SafeDriveVolumes

    switch ($Mode) {
        "Codex" {
            Add-CodexScan
            Add-PackageCacheScan
        }
        "Windows" {
            Add-WindowsScan
            Add-CodexScan
            Add-PackageCacheScan
        }
        "Custom" { Add-CustomScan }
    }

    $uniqueMonitored = @($monitored | Sort-Object TotalBytes -Descending | Select-Object -First $Top)
    $uniqueCandidates = @($candidates | Sort-Object ReclaimableBytes, TotalBytes -Descending)
    $uniqueProtected = @($protected | Sort-Object TotalBytes -Descending | Select-Object -First $Top)

    $topFiles = @()
    if ($Mode -eq "Codex") {
        $topFiles = @(Get-TopFiles -InputPath (Join-Path (Get-CodexHome) "sessions") -Limit (($Top -as [int])))
    }

    $report = [pscustomobject]@{
        GeneratedAtUtc = [DateTime]::UtcNow.ToString("o")
        Mode = $Mode
        OlderThanDays = $OlderThanDays
        Volumes = @($volumes | Sort-Object Root)
        Monitored = $uniqueMonitored
        Candidates = $uniqueCandidates
        Protected = $uniqueProtected
        TopFiles = $topFiles
        Errors = @($scanErrors | Select-Object -Unique)
    }

    if ($Format -eq "Json") {
        $rendered = $report | ConvertTo-Json -Depth 8
    }
    else {
        $rendered = Convert-ToMarkdown -Report $report
    }

    if (-not [string]::IsNullOrWhiteSpace($OutputPath)) {
        $resolvedOutput = Resolve-NormalizedPath $OutputPath
        $parent = Split-Path -Parent $resolvedOutput
        if ($parent -and -not (Test-Path -LiteralPath $parent)) {
            New-Item -ItemType Directory -Path $parent -Force | Out-Null
        }
        Set-Content -LiteralPath $resolvedOutput -Value $rendered -Encoding UTF8
        Write-Output "Report written to $resolvedOutput"
    }
    else {
        Write-Output $rendered
    }
}
catch {
    Write-Error $_.Exception.Message
    exit 1
}
