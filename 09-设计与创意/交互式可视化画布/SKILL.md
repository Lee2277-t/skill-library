---
name: canvas
description: Create interactive visuals in conversation or standalone Canvas artifacts. Use proactively to explain mechanisms, compare options, or explore changes with an inline visualization; use a standalone artifact for a persistent dashboard, report, or editable visual deliverable. Choose the surface from the user's intent. Not for ordinary code changes, deployed websites, or publication-ready scientific figures.
descriptionZh: 在对话中创建交互式可视化，或交付独立 Canvas 产物。解释原理、比较方案、探索变化时可主动使用内嵌模式；需要持续编辑、保存交互状态、独立报告或面板时使用产物模式。按用户意图选择，不用于普通代码修改、网站部署或科研出版绘图。
when-not-to-use: 不用于普通代码修改、已部署网站、出版级科研图表
---

# Canvas

Choose the surface that fits the user's task, then read only that mode's reference. Both modes belong to this skill; they have different file formats and capabilities.

## Choose a mode

| User intent | Mode | Read before creating or editing |
| --- | --- | --- |
| Understand a mechanism, compare options, adjust a simulation, or inspect a small UI/motion preview within the reply | Inline | [Inline visualization](references/inline.md) |
| Receive a standalone report or dashboard, keep editing an artifact, persist interaction state, annotate it, or send actions back to the agent | Artifact | [Canvas artifact](references/artifact.md) |
| Edit an existing `.canvas.tsx` file | Artifact | [Canvas artifact](references/artifact.md) |

- Follow an explicit request for a surface. Invoking Canvas alone selects this capability, not a mode; still choose inline or artifact from the user's task.
- When no surface is specified, use inline for an explanatory visual and artifact when the visual itself is the deliverable. Do not ask the user to choose a technical mode when their intent is clear.
- Inline can be used proactively when it materially helps understanding; a short answer, ordinary code edit, or simple static table does not need either mode.
- Use the selected mode only. Do not generate both versions of the same visual unless requested.
- Publication-ready scientific figures, exported documents, and deployed websites should use their corresponding workflows.

## Capability boundaries

- **Inline:** write a self-contained HTML fragment to the session directory declared by `present_visualization`, then call that tool. Each success saves an immutable snapshot for display in the conversation. It has no persistent interaction state or agent callback channel. Read the inline reference for the exact output and sandbox contract.
- **Artifact:** write one `.canvas.tsx` file using `qoder/canvas`, then return its absolute Markdown file link. The Canvas host compiles and previews it, with state persistence, annotations, and supported chat actions. Read the artifact reference and required SDK declarations before authoring.
- If the required tool or host capability is unavailable, state the limitation. Do not invent a tool, output directory, or alternate display protocol, and do not silently switch a surface the user explicitly requested.
- For edits, keep the existing format and surface unless the user asks to convert. Moving between modes requires recreating the content under the destination contract; changing a suffix is insufficient.
