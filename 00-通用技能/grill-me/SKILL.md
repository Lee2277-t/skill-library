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

## 为什么单独留这个入口

历史调用名和快捷触发（「拷打我」）指向 `grill-me`，但追问方法只有一份，维护在 `grilling` 里。保留入口是为了让旧配置、旧习惯继续可用，同时避免两份流程各自演化、互相矛盾。

## 与 grilling 的分工

- `grill-me`：只负责**路由**——识别到追问意图后，把控制权交给 `grilling`。
- `grilling`：负责**方法**——按 design tree 一轮一轮问 frontier，每题给推荐答案，事实由 agent 自己查、不推给用户。

## 边界

- 用户只是问事实、要结论时不要走这里；那是普通问答。
- 已经进入 `grilling` 之后不要回到本入口重复路由，直接按它的节奏继续。
- 不要在入口里补充或删改追问规则；规则有异议改 `grilling`，入口保持一层薄壳。
