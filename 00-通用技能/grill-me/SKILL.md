---
name: grill-me
description: 需要对我做多轮追问/拷打（grill me、拷打我、追问我这类说法）时用；实际执行流程读 `grilling` 技能，本技能只作入口与兼容。
disable-model-invocation: true
when-not-to-use: 实际执行用 grilling（追问/拷打）；本技能不重复实现流程，也不自动调用。
---

# grill-me（别名入口）

本技能只是 [`grilling`](../grilling/SKILL.md) 的别名与兼容入口，不包含追问流程本身。

- 有 Skill 工具：调用 `grilling`。
- 文件式宿主：直接读取同级 [grilling](../grilling/SKILL.md)，按其流程执行。
- 不要停留在本入口，也不要自行复述或改写 grilling 的流程。
