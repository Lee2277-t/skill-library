# Extension Concepts and Official Channels

This file answers “what is it, what is it suitable for, and where can I learn about or use it?” for Qoder Desktop (standalone Qoder). See the [source table](sources.md) for sources and snapshot dates.

## Differences among five capabilities

| Object | Purpose | Official usage and channel |
| --- | --- | --- |
| Skill | Packages guidance and reference material for a category of tasks, for the main conversation to use as needed | [Skills](https://docs.qoder.com/qoder/skills): Extensions → Skills; view installed items on the Installed page and select one with `/` in the task input box |
| MCP / Connector | Connects external services and provides tools; authentication may be required | [Connectors](https://docs.qoder.com/qoder/connectors): left sidebar, Extensions → Connectors; prefer the marketplace for existing services. For a custom service, use Add Connector → Add custom MCP (the per-service timeout is also set in this form) |
| Plugin | A package that combines components such as Skills, connectors, Agents, commands, or Hooks | [Plugins](https://docs.qoder.com/qoder/plugins): learn about package contents and usage requirements through the official extension directory and package details |
| Hook | Runs predefined processing on task or tool lifecycle events and may have side effects | [Hooks](https://docs.qoder.com/qoder/hooks): explains events and the settings path, Settings → Integrations → Hooks |
| Subagent | Uses role instructions for a bounded task, unlike a Skill loaded on demand | [CLI Subagent](https://docs.qoder.com/cli/subagent): use only for questions about CLI role concepts and conventions; verify Desktop applicability separately |

Prefer the official marketplace for ready-made Skills, MCPs, and Plugins. For “how do I install/create this?”, explain the manual path or in-product entry point from the current documentation.

Explain the in-product Skill creation/import entry point and the distinction between ZIP and single-file use according to the current full text of [Skills](https://docs.qoder.com/qoder/skills) and [Extension publishing](https://docs.qoder.com/qoder/extension-publishing). Do not assume a package with dependencies is complete merely because one SKILL.md is visible.

## Meaning of MCP configuration fields

| Concept / field | Recorded meaning and limitations |
| --- | --- |
| Configuration location | `settings.json` in the current user configuration directory: typically `~/.qoder/settings.json` for Qoder (international) and `~/.qoder-cn/settings.json` for Qoder CN; use the actual host directory. It is not `setting.json` (D03) |
| `mcpServers` | MCP definitions organized by service name in user configuration; this does not mean placing MCP packages in the skills directory |
| `command` / `url` | Two connection sources: a local process or a remote service; an ordinary custom entry requires exactly one of them |
| `args` / `env` | A string array and an object with string values, respectively; do not treat the type description as proof that the user's current configuration passed validation |
| `cwd` | Must be an absolute path when explicitly specified |
| `disabled` | Boolean switch used to disable a service; the legacy `enabled` form is not the standard for new configuration |
| `timeout` | Tool-call timeout in milliseconds; values below 1000 do not take effect and the default is used. 60000 milliseconds is 60 seconds; do not use this fact to recommend increasing the timeout as a fix |

These field descriptions are not tied to a specific client version. Check current official full text for other fields, current values, or product differences; do not infer runtime state from this table.

## State concepts

Installed, enabled, loaded, connected, authenticated, permitted to call, and actually available are different states. Explaining these concepts does not mean the current state has been queried, much less that troubleshooting has been completed. Seeing an entry on the Hooks page also does not prove that the rule has fired. (D02–D04)
