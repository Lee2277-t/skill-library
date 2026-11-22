# 第二批 03 · Ruflo：多 agent 编排与执行层

- 来源：[ruvnet/ruflo](https://github.com/ruvnet/ruflo)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：agent 编排框架，含 MCP、记忆及宿主集成。C 档：大型协作任务有明确需求后再引入。

## 解决什么问题

围绕编码 agent 组织任务、共享状态和执行流程。与 Orca 的工作台侧重点不同，Ruflo 更偏可编程执行与编排。小改动继续用当前工具，避免叠加一套协调系统。

## 如何接入

需 Node.js/npm 和兼容客户端。项目初始化入口：

```powershell
npx ruflo@latest init wizard
```

支持本地 stdio MCP 的客户端可按上游配置：

```powershell
npx -y ruflo@latest mcp start
```

初始化可能写入项目配置；先核对拟生成文件。Claude Code 的控制台与 mods 不等于所有 MCP 宿主都有相同功能。以仓库 `docs/STATUS.md` 及当前宿主实测为准，不采用宣传性能数字作为结论。

## 可复制调用

> 评估 Ruflo 是否适合这个大型迁移项目，明确独立任务、依赖和文件归属。先用隔离样例验证协调与结果收集，再决定是否引入实际项目。

## 建议验收

小样例中任务无遗漏、结果可追溯、冲突可发现，记录模型用量与人工协调成本，再与现有工作流比较。
