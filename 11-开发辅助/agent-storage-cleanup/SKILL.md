---
name: agent-storage-cleanup
description: "Safely audit and reclaim Codex, agent, developer-cache, and Windows storage without deleting source code, sessions, installed skills, plugins, credentials, or user documents. Use when Codex storage grows, temporary files accumulate, a workspace is cluttered, the C: drive is low on space, or the user asks what can be safely removed."
metadata:
  short-description: Safely audit and clean Codex and Windows storage
when-not-to-use: 不动源码、Git 数据、会话、技能/插件、凭据与文档；也不用来排查「记忆」问题
---

# Agent Storage Cleanup

Treat cleanup as a staged storage-safety workflow. The goal is to recover
regenerable space while preserving work, account state, and application
function.

## Start With Evidence

If the user says "memory" but the request is about deleting files, state that
the work is a disk-space audit, then measure before acting.

Run the bundled read-only scanner:

```powershell
# Codex, agent caches, sessions, and task workspaces
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/scan-storage.ps1 -Mode Codex

# Windows system/user/developer storage hotspots
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/scan-storage.ps1 -Mode Windows

# Optional wider user/AppData scan; slower on large profiles
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/scan-storage.ps1 -Mode Windows -Deep

# Exact user-selected locations
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/scan-storage.ps1 -Mode Custom -Path "D:\Builds","C:\Temp"
```

Use `-Format Json -OutputPath <path>` only when a machine-readable report is
useful. The scanner never deletes or modifies files.

Before recommending cleanup, read
[references/cleanup-policy.md](references/cleanup-policy.md). The source
lineage and incorporated design ideas are documented in
[references/sources.md](references/sources.md).

## Report First

Lead with the actual constraint: drive free space, total monitored size, and
the largest relevant paths. Separate findings into:

- `low`: regenerable temporary or download-cache content.
- `review`: content that may be useful, expensive to download, or owned by an
  application.
- `protected`: source, Git data, Codex sessions/state/plugins/skills,
  credentials, browser profiles, documents, downloads, and system components.

For each proposed target, include the exact path, measured size, age threshold,
expected reclaimable bytes, and why it is safe or requires review. Never treat
"large" or "old" as proof that a file is disposable.

## Cleanup Gate

Analysis, listing candidates, or asking "what can be deleted" does not grant
permission to delete. A clear cleanup command may authorize only the named
scope. If paths are unspecified, present the candidate list and wait.

After approval:

1. Pin the exact paths and amounts that were approved.
2. Recheck that each path still resolves inside the approved scope and is not a
   junction, symlink, reparse point, drive root, or protected location.
3. Prefer app-native cache commands and official Codex/package-manager cleanup
   paths over direct filesystem deletion.
4. Do not delete files that are in use. Report locked or skipped items.
5. Never use recursive wildcard deletion against a user profile, AppData,
   ProgramData, Windows, or a whole drive.
6. Re-scan or measure free space and report what changed, what was skipped, and
   what was intentionally preserved.

For Codex chat/session removal, use the current Codex UI or a supported CLI.
Do not delete session JSONL/Zstandard files or SQLite/WAL/SHM files directly.

## Scoped Temporary Cleanup

For approved temporary cleanup, use the allowlisted helper:

```powershell
# Preview by default
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/clean-temp.ps1 -Target UserTemp,CodexTemp

# Delete only files older than the threshold after approval
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/clean-temp.ps1 -Target UserTemp,CodexTemp -OlderThanDays 7 -Apply
```

The helper cannot target arbitrary directories. It removes old files only,
skips reparse points, leaves directories in place, and reports locked files.
Do not add unrestricted paths to it. Use `-Mode Custom` for read-only inspection
of other locations.

## Scope Rules

- For Codex task folders, `work/` intermediates may be reviewed. Deliverables
  under `outputs/` are protected unless the user names them.
- For projects, `.git`, source, lockfiles, environment files, build
  configuration, and uncommitted changes are protected. Never remove build
  output merely because it is large; first verify the owning project and its
  regeneration command.
- For Windows, use supported Windows, package-manager, browser, and application
  maintenance tools. Do not manually remove `WinSxS`, `Windows Installer`,
  `WindowsApps`, servicing data, or active installer caches.
- If the scope is unclear or overlaps protected content, stop and ask for the
  exact directory or application to target.

## 何时不用

- 不用于排查「记忆」或模型能力问题：先确认用户要删的是磁盘文件，这是存储审计，不是记忆修复。
- 不动源码、`.git`、Codex 会话与状态、已安装技能/插件、凭据、浏览器配置和用户文档；这些只在报告里列为 `protected`。
- 用户只说「清一下」而没给范围时不删任何东西：先出候选清单等确认。

## 验收

- [ ] 只读扫描已跑过，报告给出磁盘剩余空间、监控总量与最大的几个路径；每个候选目标都有精确路径、实测大小与预计可回收字节。
- [ ] 每个候选都归入 `low` / `review` / `protected`，且 `protected` 路径没有出现在删除清单里。
- [ ] 若执行了清理：报告删除的路径数、实际回收字节，以及每个跳过项（被占用 / 已变化 / 超范围）及原因。
- [ ] 操作后重新测量剩余空间并给出前后差值；只读审计则明确写「未删除任何文件」。
