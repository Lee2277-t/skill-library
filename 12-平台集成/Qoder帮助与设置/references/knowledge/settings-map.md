# Desktop Settings: Meaning, Options, and Manual Entry Points

Applies to Qoder Desktop (standalone Qoder); see [source records](sources.md) for the snapshot date. This is not a complete settings directory and is not tied to a specific client version; exact wording depends on the user's current version. If information is missing or conflicting, follow [Consulting Official Sources](../answer.md) and read the full text for the corresponding product.

## How to explain settings

Map the user's wording to the actual setting. Depending on the question, provide its display name, purpose, valid options and distinctions, verified default, scope, manual path, and conditions for taking effect.

- The default value, saved value, and value actually applied are different. Do not infer an unlisted or unverified default, synchronization scope, or restart requirement from nearby settings.
- This table is a snapshot and does not guarantee that the user's current version has the same options. Use only read-only evidence from the current turn for current values; if unavailable, say the value is unknown.
- If a setting is hidden, locked, or limited to a particular product, explain only evidenced applicability conditions; do not infer account eligibility.
- If the user only asks “how do I change it?”, give the path and options directly, for example: user menu → Settings → Appearance → Dark mode → Dark. If the path has not been verified, state the gap; do not guess buttons, save actions, or restart requirements.
- “Why did it not take effect?” asks for an actual failure cause, which cannot be derived from the setting's meaning.

## Common distinctions

- Interface language and model response language are different; answering this turn in Chinese does not mean the persistent language setting changed.
- Dark mode, Theme, Theme bindings under Mode configuration, and Terminal theme are different. Do not present Terminal theme steps as the entry point for the application's overall Theme.
- Turn-completion, permission-request, and waiting-for-answer notifications differ from system notification authorization; disabling one does not disable every alert. “Waiting for answer notification” and “Silently skip Q&A panel” are also different settings.
- Browser-control capability, permission to access a specific website, command network access, proxies, and connector authentication are different; having one does not mean the others are allowed.
- Explain the scope of the default model, current-conversation model, and future-task model according to the target product's definitions; available models and rates require evidence from the current turn.
- Extension parameters such as MCP/Hook may appear on the Settings page but remain extension concepts; consult [extension knowledge](extensions-overview.md).

## Entry-point navigation

The official entry point is user menu → Settings (macOS ⌘+,; Windows Ctrl+,); Settings search is also available. Groups in the snapshot:

- Personal: Profile, General, Mode configuration, Task monitoring, Keyboard shortcuts, Appearance, Voice, Models, Desktop pet, Memory, Data import
- Integrations: Installed items, Agents, Agent teams, Hooks, Computer control, Mobile
- Coding: Git, Worktrees, Workspace indexing, Connections, Security, Runtime, Developer
- Archive management; Other: Experimental features, Network diagnostics, etc.

These groups do not guarantee that every item is visible on every system, account, or product line.

## Settings

| ID | Target and entry point | Options / range | Default | Meaning and limitations |
| --- | --- | --- | --- | --- |
| K01 | Appearance → Language | Simplified Chinese; English | Unverified | Controls only the language of menus, pages, and actions; separate from the model's response language |
| K02 | Appearance → Dark mode | System; Light; Dark | Unverified | Related to Theme and the current work mode |
| K03 | Appearance → Theme | Forest, Mint, Bee, Parchment | Unverified | When Dark mode is System, only the automatic option is shown. “Random” is a switch button, not a Theme. The Mode configuration page can also bind a separate Theme to Coding and General |
| K04 | Appearance → Terminal theme | Follow theme; Manual adjustment | Unverified | Controls terminal presentation; not the application's overall light/dark switch |
| K05 | Appearance → Use built-in browser for terminal links | On / Off | Unverified | When off, HTTP(S) links open in the system default browser; does not grant browser network permission |
| K06 | Appearance → Font style | Sans serif; Serif | Unverified | UI style; does not mean the system font or terminal font changes |
| K07 | Appearance → Content width | Standard; Wide | Unverified | Adjusts the maximum width of task content and the input area |
| K08 | Appearance → File icon style | Qoder; Material | Unverified | Not the same as the application icon style |
| K09 | Appearance → Blur and glass effects | On / Off | Unverified | Uses a solid-color background when off; temporarily disabled in compatibility rendering mode and takes effect according to the preference after default rendering is restored |
| K10 | Appearance → Forest sidebar texture | On / Off | Unverified | Shown only outside Windows when Dark mode is System or Theme is Forest |
| K11 | General → Notifications → Turn completion notification | Never; Only when unfocused; Always | Unverified | “System notification settings” in the same group only displays system authorization status and provides “Open system settings”; Qoder's internal switch does not change system authorization |
| K12 | General → Notifications → Permission request notification | On / Off | Unverified | Independent of turn-completion notifications; does not change whether an operation requires authorization |
| K13 | General → Notifications → Waiting for answer notification | On / Off | Unverified | Independent of other notifications; not the same as “Silently skip Q&A panel” (K23) |
| K14 | Appearance → Application icon style | Qoder; Qoduck | Qoder | Shown only when supported by the platform |
| K15 | Appearance → Application icon light/dark | Follow app; Light; Dark | Follow app | Configured separately from the interface's light/dark mode; the UI prompts when a restart is required |
| K16 | General → Tasks and tools → Prompt suggestions | On / Off | On | Displays suggestions for follow-up questions after the Agent finishes responding |
| K17 | Coding → Worktrees → Automatic-deletion quantity limit | 5, 10, 15, 20, 25, 50 | 15 | Once exceeded, cleanup starts with the oldest managed Worktree, with a Git backup created before deletion. Whether a specific Worktree will be deleted requires current evidence |
| K18 | Coding → Worktrees → Automatically delete old Worktrees | On / Off | On | The UI recommends enabling this for most users and disabling it only when they want to manage disk usage themselves |
| K19 | Personal → Desktop pet → Display switch | On / Off | Off | The same page also has a Dynamic Island switch |
| K20 | Personal → Desktop pet → Size | 50%–100%, in 10% steps | 100% | 75% is not an available value |
| K21 | General → Skill self-evolution suggestions | On / Off | On | Controls whether reusable-experience suggestions are generated; accepting a suggestion and editing after confirmation are separate steps |
| K22 | General → Tasks and tools → Goal-driven execution | Maximum rounds: 5, 10, 15, 20, 50, 100 | 20 | After a goal is set, Qoder advances automatically until the goal is achieved or all rounds are used; other numbers cannot be entered |
| K23 | General → Tasks and tools → Silently skip Q&A panel | On / Off | Off | When on, an unanswered question is skipped with an empty answer after 150 seconds with no foreground interaction or 90 seconds in the background; interaction within the panel cancels automatic skipping |
| K24 | General → Send while running | Queue; Interrupt | Queue | Default handling for new input from the main input box and Desktop pet while the Agent is running |
| K25 | General → Home mini-game | Random; Snake; Tetris | Random | Shared by both work modes; takes effect the next time the entry point is shown and does not affect the current game |
| K26 | Task monitoring → Task review | On / Off; review model can be “Auto select” or a specified model | On; model is Auto select | When using a personal key or external model channel, it preferentially reuses the conversation model; otherwise it uses the specified model or automatically selects the lowest-priced platform model. Charges follow the model used |
| K27 | Coding → Git → Branch prefix | Text, up to 200 characters, and must form a valid Git branch name; empty means no prefix | `qoder/` | Prefilled when creating a branch; an invalid prefix is not saved |
| K28 | Coding → Git → Always force push | On / Off | Off | When on, pushes use `--force-with-lease`, which rewrites remote history but refuses to overwrite when the remote has changed. Explain only the risk; do not recommend enabling it to resolve a push failure |
| K29 | Coding → Git → Commit-message instructions | Text, up to 8000 characters | Empty | Appended to the prompt used to generate AI commit messages |
| K30 | Coding → Worktrees → Fetch upstream updates before creation | On / Off | Off | Fetches upstream updates before creating a Worktree |

Except for conditions listed separately in the table, cross-window/cross-device synchronization and timing of effect have not been fully verified. Do not make a blanket claim that settings “take effect immediately” or “take effect after restart.”

## Explanation boundaries

- Plugin settings under Computer control receive their titles, descriptions, and availability states from the Plugin; the page's existence does not prove that the current task can control a browser or access every website.
- Settings in the table above can be changed on the Settings page. When `qoder-settings` is available in the current conversation, they can also be changed with `manage_app_setting` after the user explicitly requests it. Do not recommend directly editing the application's internal data.
- See [extension knowledge](extensions-overview.md) for MCP configuration locations and fields; see the official documentation for Hook usage.
