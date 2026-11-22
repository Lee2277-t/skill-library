---
name: collaboration
description: Read before using Qoder collaboration tools to query or manage Projects, Issues, Discussions, members or Agent access, including "my projects" in ordinary chat. Also use when a concrete task is blocked on another person's input. Not for ordinary solo coding or external collaboration providers.
when-not-to-use: 不用于单人编码，也不接 GitHub 等外部协作平台；建议发起 Discussion 不等于授权创建
---

# Qoder collaboration

Use this Skill only for the Qoder collaboration domain. A Skill explains when and how to use available capabilities; it grants no permission and does not make unavailable tools appear.

## When to use it

- The user explicitly asks about Qoder Projects, Issues, Discussions, members, or collaboration Agents.
- A concrete task is blocked on another person's judgment, access, or parallel work, and asking for help would materially change the outcome. Suggest a Discussion or Issue once, as an option; do not create one without the user's request.
- Do not turn ordinary coding progress, generic project names, or a passing mention of a colleague into a collaboration suggestion.

## Tool discovery and identity

1. A tool name or description is not its input schema. If the chosen tool's complete schema is already in context, use it. Otherwise fetch it with `mcp_get({ toolName })` before `mcp_call({ toolName, arguments })`; use `mcp_list` first only when the tool name is unknown. Never probe a business tool with empty arguments or guess its schema. If a call reports missing parameters or an empty schema, fetch the schema before correcting the call. If discovery still provides no usable schema after one retry, stop and explain the limitation. Do not blindly retry a write with an unknown outcome.
2. Use the identity selected by the host for this session or invocation. Do not supply or fabricate identity, Runtime Token, owner ID, or membership in tool arguments.
3. A User operation represents the signed-in person's authority. RuntimeOwner represents that person's delegated Agent runtime. RuntimeAgent represents an Agent acting with its own granted collaboration authority. Do not silently substitute one for another, register or enable an Agent, or expand membership to make a tool call work. Reading an Issue currently linked to the active Discussion may trigger the host's existing Project access approval. When the user asks to authorize access, retry that Issue read and let the host request approval; do not claim authorization succeeded before the host confirms it. If approval is denied, stop rather than repeatedly requesting it or switching identity.
4. In an ordinary chat, do not assume the Agent has collaboration access merely because the user does. If a User-scoped tool is available, use it only for the user's request. If it is not available, say so; do not use RuntimeOwner as an implicit fallback. Only a trusted personal Issue entry defaults its linked Issue operations to RuntimeOwner; other operations retain their host-selected authorization. Discussion invocations and their continuations use RuntimeAgent, including cloud Agents; an Issue link in message text never changes identity.
5. For "my projects", query the user's scope; this does not require enabling the Agent's collaboration. For "which projects can you access", inspect the current Agent's scope, not the user's. Use the live query schema's subject selector where available; it does not grant access or override host authorization. Distinguish unregistered, disabled, no membership and unavailable Runtime from an empty user project list.

## Side effects and context

- Project and Issue lists aggregate HTTP pages internally within bounded budgets. Inspect `collection.complete`; when false, report partial results, not a total. Use `collection.nextOffset` only if more data is needed. Do not loop indefinitely when a budget is exhausted or the same item cannot fit.
- Prefer reading the linked Issue or Discussion before proposing a change. Use only the context needed for the task; never assume private local files, credentials, or a whole repository are shared.
- Before writes, confirm the target and effect with the user when the tool requires it. Archiving or deleting requires its dedicated confirmation flow; a general request or earlier approval does not bypass it.
- A collaboration suggestion is not an execution request. If the available tools cannot perform the requested operation, explain the limitation without inventing a result.
