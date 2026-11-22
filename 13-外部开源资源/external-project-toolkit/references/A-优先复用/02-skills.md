# 02 · skills：工程工作流合集

- 来源：[mattpocock/skills](https://github.com/mattpocock/skills)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：多个可组合的 Agent Skills。A 档：适用本库多数软件项目。

## 解决什么问题

从模糊需求形成规格，定位缺陷，建立测试反馈。优先了解 `grill-with-docs`、`to-spec`、`diagnosing-bugs`、`tdd`；每个技能的触发与权限要看其原文。

## 如何接入

上游跨工具安装入口（执行时选择目标工具与所需技能）：

```powershell
npx skills@latest add mattpocock/skills
```

上游要求每个项目先运行 `setup-matt-pocock-skills`，配置任务跟踪方式和文档位置。插件安装与文件安装二选一，避免重复。斜杠命令是否可用取决于宿主。

## 可复制调用

> 请使用 mattpocock/skills 中的 diagnosing-bugs 排查当前缺陷。先建立可复现条件，输出根因证据，再做最小修改并运行对应回归。不要顺手重构无关代码。

需求未明确时可改为：“用 grill-with-docs 梳理这个功能，形成可验收规格”。

## 建议验收

缺陷修改前可复现、修改后回归通过；规格应包含具体输入、行为和验收标准。已有专项工程技能时，仅补充缺失流程。
