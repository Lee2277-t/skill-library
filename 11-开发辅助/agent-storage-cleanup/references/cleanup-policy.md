# Cleanup Policy

## Risk Tiers

### Low Risk

These are normally regenerable, but still require a named cleanup action:

- OS/user temporary files older than the selected age threshold.
- Package-manager download caches when cleared through the package manager's
  supported cache command.
- Browser-driver caches after confirming no automation session is running.
- Stale Codex-owned scratch files that are clearly outside sessions, state,
  plugins, skills, projects, and deliverables.

Low risk does not mean no cost. Cache cleanup can cause slower rebuilds,
re-downloads, or loss of offline capability.

### Review Before Delete

- Codex task `work/` directories and generated intermediates.
- Build output whose owning project and regeneration command are not verified.
- Downloads, datasets, model weights, package stores, Docker/WSL data, and
  shared caches.
- Browser/application caches that require closing the application first.
- Old installers, archives, duplicate media, or backups.
- Any directory whose owner, purpose, or recent use cannot be established.

Use the Recycle Bin or quarantine for user-created files when practical. Record
the quarantine location.

### Protected

Do not delete without an application-specific, explicit workflow:

- Documents, Desktop, Pictures, Videos, Music, Downloads, and other user files.
- Source code, `.git`, lockfiles, environment files, credentials, SSH/GPG data,
  and uncommitted changes.
- Codex sessions, state databases, plugins, installed skills, configuration,
  and authentication data.
- Browser profiles, application databases, chat history, game saves, and cloud
  sync placeholders.
- `C:\Windows`, `WinSxS`, `Windows Installer`, `WindowsApps`, servicing data,
  driver stores, recovery data, page/hibernation files, and system-managed
  application stores.
- Active application, package-manager, build, container, or virtual-machine
  data.

## Deletion Protocol

1. Capture free space and exact target sizes.
2. Name each target and classify it.
3. Obtain approval for the exact paths or application operations.
4. Close the owning application only with user agreement.
5. Resolve paths and reject roots, reparse points, protected paths, and paths
   outside the approved scope.
6. Prefer the application's official maintenance command.
7. Delete narrow contents with literal paths; never broad recursive wildcards.
8. Skip locked files and preserve a result log.
9. Re-measure and report before/after free space.

## Codex-Specific Boundaries

- `~/.codex/sessions`: protected; remove chats through Codex, not the file
  system.
- `~/.codex/state_*.sqlite` and adjacent WAL/SHM: protected.
- `~/.codex/plugins` and `~/.codex/skills`: protected.
- Codex project `outputs/`: protected deliverables.
- Codex project `work/`: review only, and only within the named project.
- Generated images, documents, presentations, and other artifacts need
  explicit confirmation even when they were created by an agent.

## Windows-Specific Boundaries

- Use Storage Sense, Disk Cleanup, Windows Update tooling, and component-store
  servicing commands for system-managed data.
- Use package-manager commands for package caches.
- Do not manually clean `SoftwareDistribution` while Windows Update is running.
- Do not take ownership or change ACLs as a shortcut around protection.
