---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Call the Skill tool with "grilling".

## 文件式宿主兼容

若当前宿主没有名为 Skill 的工具，直接读取同级完整依赖 [grilling](../grilling/SKILL.md) 并按其流程执行；不要调用不存在的工具，也不要只停在本入口。
