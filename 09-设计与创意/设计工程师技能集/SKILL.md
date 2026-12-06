---
name: 设计工程师技能集
description: 按设计手艺分门的界面技能：排版、配色、布局、无障碍、界面文案、图标与动效细节，另有改动评审、组件状态压测和从设计稿还原。用于已有实现需要按手艺逐项检查或重做某一门时；整套一起读会超出必要上下文。
when-not-to-use: 不整套通读（超上下文）；去AI味、成套审美方向、出图成片走相邻技能
---

# 设计工程师技能集（合集入口）

上游是 14 个各自成门的技能，原样保留在 `skills/` 下。这一页只回答「先读哪个」。

## 定规矩时（写代码前）

| 门 | 读这个 |
|---|---|
| 字号阶、行高、字距、换行与截断 | [better-typography](skills/better-typography/SKILL.md) |
| 色板生成、语义命名、格式转换、对比度 | [better-colors](skills/better-colors/SKILL.md) |
| 分组、对齐、阅读顺序、响应式与译文留位 | [better-layout](skills/better-layout/SKILL.md) |
| 键盘与焦点、ARIA、表单、读屏、动效与缩放 | [better-accessibility](skills/better-accessibility/SKILL.md) |
| 界面文案：标签、错误、空状态、确认 | [better-writing](skills/better-writing/SKILL.md) |
| 圆角、投影、光学校正、图标状态与动画数值 | [better-ui](skills/better-ui/SKILL.md) |

## 检查与交付时

| 你要做的事 | 读这个 |
|---|---|
| 一屏／一条流程／整站做一次排序后的问题清单 | [better-interface](skills/better-interface/SKILL.md) |
| 审这个分支、PR 或未提交改动引入的界面问题 | [interface-review](skills/interface-review/SKILL.md) |
| 把某个组件在所有能到达它的情形下压一遍 | [break](skills/break/SKILL.md) |
| 把某个组件的每个状态摆在一页上逐个改 | [state-machine](skills/state-machine/SKILL.md) |
| 同一个组件出几个变体再挑一个 | [variant](skills/variant/SKILL.md) |
| 按 Figma 或设计图还原界面 | [build-design](skills/build-design/SKILL.md) |
| 讲解一个页面／效果／动画是怎么做出来的 | [explain-interface](skills/explain-interface/SKILL.md) |
| 画物体结构与技术示意 | [teardown](skills/teardown/SKILL.md) |

## 怎么开始

1. 一门一门来：先读那门的 `SKILL.md`，它再指向同目录的细节文件（如 `contrast.md`、`wrapping-and-punctuation.md`）。
2. `break`、`state-machine`、`variant` 会生成临时页面，需要能起本地服务和开浏览器的环境；本库没有为它们准备脚本，按技能正文用宿主已有工具执行。
3. 各子技能目录分别附有上游的 Codex 元数据，例如 [better-ui 的 openai.yaml](skills/better-ui/agents/openai.yaml)，Qoder 里忽略即可。

## 和库里相邻技能的分工

- 只想「少一点 AI 味」：用 [去网页AI味](../去网页AI味/SKILL.md)（做减法清单）。
- 想要成套的中文页面审美方向与训练法：用 [前端视觉打磨](../前端视觉打磨/SKILL.md)。
- 要知道具体某门手艺的硬数值和检查项：用这里的 `better-*`。
- 要成套出图风格与渲染成片：用 [代码动画风格提示词](../代码动画风格提示词/SKILL.md)。

来源、许可证与本机验证见 [_来源.md](_来源.md)。
