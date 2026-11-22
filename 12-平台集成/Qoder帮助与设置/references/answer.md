# Consulting Official Sources and Answering

This workflow is only for product questions. Official feature documentation explains usage; the corresponding product's Release Notes explain version changes; built-in settings knowledge only supplements entry points and options as of the snapshot.

## Lookup order

1. Reuse the user's target product and version; see [source records](knowledge/sources.md) for the built-in knowledge snapshot dates. Do not require environment details for questions about stable concepts only.
2. Answer directly when the built-in [FAQ](knowledge/quick-answers.md), [settings knowledge](knowledge/settings-map.md), or [extension concepts](knowledge/extensions-overview.md) is sufficient and applicable; do not mechanically traverse every source.
3. If an entry is missing, possibly outdated, conflicting, or the user asks for the latest information, use the currently available official-document search/content-reading capability. If no dedicated service is available, search only `docs.qoder.com` / `qoder.com`. Search snippets are only for locating sources; conclusions require support from the full text.
4. For version questions, read the target product's Release Notes first (see the table below; choose by product, and do not use a page for Qoder Desktop merely because its path contains desktop). Distinguish the publication date, applicable version, and the user's version, then return to the feature page as needed to verify usage.
5. Give the conclusion, direct sources, and applicable limitations.

## Official entry points

| Topic | Entry point and applicable product |
| --- | --- |
| Locate any topic | [Official documentation index](https://docs.qoder.com/llms.txt); choose links for the target product and do not guess URLs |
| Qoder Desktop version changes | [Qoder Release Notes](https://docs.qoder.com/release-notes/qoder) (`release-notes/qoder`); use the [website Changelog](https://qoder.com/changelog) only as supplemental navigation |
| Version changes for other products | IDE: [IDE Release Notes](https://docs.qoder.com/release-notes/desktop) (the path is named desktop, but this is for the **IDE** and must not be used for Qoder Desktop); CLI: [Qoder CLI Release Notes](https://docs.qoder.com/release-notes/qoder-cli); JetBrains: [JetBrains Plugin Release Notes](https://docs.qoder.com/release-notes/jetbrains-plugin); SDK: [Agent SDK Release Notes](https://docs.qoder.com/release-notes/agent-sdk); find other products through the index |
| Qoder Desktop product information | [FAQ](https://docs.qoder.com/qoder/faq), [Settings](https://docs.qoder.com/qoder/settings), [Memory](https://docs.qoder.com/qoder/memory) |
| Qoder Desktop extension usage | [Skills](https://docs.qoder.com/qoder/skills), [Connectors](https://docs.qoder.com/qoder/connectors), [Plugins](https://docs.qoder.com/qoder/plugins), [Hooks](https://docs.qoder.com/qoder/hooks) |
| Qoder Desktop models, permissions, and environments | [Model Selector](https://docs.qoder.com/qoder/model-selector), [Access Permissions](https://docs.qoder.com/qoder/approval-and-sandbox), [Execution environments](https://docs.qoder.com/qoder/execution-environments) |
| CLI settings and usage | [Settings](https://docs.qoder.com/cli/settings), [Settings Reference](https://docs.qoder.com/cli/settings-reference), [UI](https://docs.qoder.com/cli/interface); do not apply them directly to Desktop |
| CLI extension concepts | [Skills](https://docs.qoder.com/cli/Skills), [Subagent](https://docs.qoder.com/cli/subagent); explain product-specific differences separately |
| SDK information | [Skills](https://docs.qoder.com/cli/sdk/skills), [Tools](https://docs.qoder.com/cli/sdk/tools); theoretical SDK capabilities do not prove they are available in the current main conversation |

Find other product topics through the index; do not refuse a question merely because no FAQ is built in. For questions in Chinese, prefer the official Chinese page when available; do not combine content from different language versions or products into one conclusion. Do not hard-code model lists, rates, entitlements, or version lists in the prompt.

## Reading full text and handling failures

- Content must belong to the target product and directly support the conclusion; for version questions, read the relevant version entry and date. An HTTP 200 response, page title, search snippet, login page, navigation page, or empty shell does not count as verification.
- If extraction is empty or the reader does not support the format (such as `text/markdown`), obtain a complete full-text URL for the same topic and product from the official index or current official page, then read it; do not construct URLs yourself.
- Retry only a limited number of times for plausibly transient failures. If full text is still unavailable through existing read-only methods, say it was not verified and stop searching in a loop; one reader's failure does not prove the document does not exist.
- When sources conflict, distinguish product, version, and collection time. If the conflict cannot be resolved, present both accounts rather than choosing the one that is easier to act on. If a web page has no clear date, do not present the retrieval date as the publication date.

## Easily confused requests

- “I installed a Skill; where do I use it?”: explain the entry point/invocation method. “I followed the steps, but it still does not appear; help me find out why”: do not diagnose; provide the official troubleshooting entry point.
- “What changed recently in Qoder?”: read the current full text of `release-notes/qoder`; read `release-notes/desktop` only when the user explicitly says IDE.
- “Is a published fix the cause of my issue?”: do not conclude that it is based on a similar symptom name.

For maintenance regression examples, see [boundary regression cases](../evals/boundary-cases.md).
