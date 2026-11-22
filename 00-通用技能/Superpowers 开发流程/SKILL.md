---
name: superpowers-开发流程
description: 按任务阶段挑选 Superpowers 的工程流程技能：需求澄清、写计划、先写测试、逐任务实现、代码评审、完成前验证、根因排错。用于多步骤开发任务需要固定流程时；单个小改动不必整套走。
when-not-to-use: 单个小改动不必整套走；这一页只做选路，不要一次读完全部技能
---

# Superpowers 开发流程（合集入口）

上游是 15 个各自独立的技能，本目录原样保留在 `skills/` 下。这一页只回答「现在该读哪一个」，不要一次全部读进上下文。

| 你正在做的事 | 读这个 |
|---|---|
| 还没想清楚要做什么 | [brainstorming](skills/brainstorming/SKILL.md) |
| 有需求，要拆成可执行步骤 | [writing-plans](skills/writing-plans/SKILL.md) |
| 计划好了，自己在这个会话里逐任务实现 | [executing-plans](skills/executing-plans/SKILL.md) |
| 计划里各任务互不依赖，想派子代理并行做 | [subagent-driven-development](skills/subagent-driven-development/SKILL.md)、[dispatching-parallel-agents](skills/dispatching-parallel-agents/SKILL.md) |
| 动手写实现代码之前 | [test-driven-development](skills/test-driven-development/SKILL.md) |
| 遇到 bug、测试挂了、行为和预期不符 | [systematic-debugging](skills/systematic-debugging/SKILL.md) |
| 需要与当前工作区隔离再开工 | [using-git-worktrees](skills/using-git-worktrees/SKILL.md) |
| 请别人（或子代理）评审我的改动 | [requesting-code-review](skills/requesting-code-review/SKILL.md) |
| 收到评审意见，不确定该不该照做 | [receiving-code-review](skills/receiving-code-review/SKILL.md) |
| 准备说「做完了」 | [verification-before-completion](skills/verification-before-completion/SKILL.md) |
| 全部测试通过，决定怎么合入 | [finishing-a-development-branch](skills/finishing-a-development-branch/SKILL.md) |
| 要写或改技能本身 | [writing-skills](skills/writing-skills/SKILL.md) |
| 某次会话跑偏了，要查原因 | [diagnosing-superpowers](skills/diagnosing-superpowers/SKILL.md) |

`using-superpowers` 是上游的总开关：它要求宿主在每次对话开始时自动发现并调用相关技能。本库没有装成插件，宿主不会自动触发它，所以按上表手动挑一个读即可；它的正文作为参考保留。

## 怎么开始

1. 用上表定位一个技能，读完它的 `SKILL.md`；它指向的 `references/`、`prompts/`、`scripts/` 再按需读。
2. 带脚本的技能（`executing-plans`、`subagent-driven-development`、`brainstorming`）里的脚本是 bash／Node 文件，在 Git Bash 下可用；`brainstorming` 的可视化服务需要本机 Node。
3. 上游按 Claude Code 的插件命名写了一些调用形式（如 `superpowers:brainstorming`）。在本库里把它当作「读 `skills/brainstorming/SKILL.md` 并按它执行」。

来源、许可证与本机验证见 [_来源.md](_来源.md)。
