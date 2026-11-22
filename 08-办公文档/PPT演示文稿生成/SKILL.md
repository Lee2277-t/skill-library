---
name: workbuddy-pptx
display_name_zh: PPT
display_name_en: Presentation
description: "在 WorkBuddy 演示文稿依赖可用时生成、理解或编辑 PPTX。按本目录任务路由读取对应说明；其他宿主优先使用其当前原生演示文稿能力。"
description_en: "Create, understand, and edit professional PowerPoint presentations. Generate a complete .pptx from a topic, outline, document, dataset, or reference material; answer questions about an existing deck (what a slide says, overall structure); and edit an existing pptx (titles, a specific page, add/remove slides). Triggers: make PPT, generate PPT, edit PPT, look at this PPT, what this slide says, pptx, slides."
version: v20261013
when-not-to-use: 非 WorkBuddy 宿主优先用原生演示文稿能力；本副本不含依赖实现
---

# WorkBuddy PPT 演示文稿 

> 适用性：这是 WorkBuddy 流程副本。先检查对应解析、生成与编辑依赖是否存在；不要把旧工具名当作当前宿主可调用 API。其他宿主优先使用其受维护的演示文稿技能。

## 任务路由

| 任务类型 | 执行路径 |
|---| --- |
| 创建、生成PPT（含基于上传材料） | 阅读 [create-from-scratch](create-from-scratch.md) |
| 理解已有 PPT / 问答 | 阅读 [understand](understand.md) |
| 编辑已有 PPTX（含生成后的改稿） | 阅读 [edit-existing](edit-existing.md) |
