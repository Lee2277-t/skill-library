# 01 · REA：应用与运行行为分析

- 来源：[morluto/rea](https://github.com/morluto/rea)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：MCP、分析 CLI 与配套工作流。B 档：分析既有应用时价值高，普通开发无需接入。
- 批次：第一批 01、第二批 01 为同一仓库；第二批再次核对 README，沿用此卡，不重复收录。

## 解决什么问题

分析 JavaScript/Electron、原生二进制、.NET 或网站的结构与行为，输出证据。对本库的 Electron 应用研究较贴合；有源码的普通缺陷优先直接读源码。

## 如何接入

需 Node.js/npm；原生分析按目标配置 Hopper、Ghidra 或 IDA 等后端。

```powershell
npx rea-agents setup
```

setup 会注册 MCP 及匹配流程，按目标 agent 配置后重启。JavaScript 静态分析可独立尝试：

```powershell
npx -y rea-agents@latest analyze-javascript-application "D:/apps/example" --json
```

替换为有权分析的实际应用目录或 ASAR，不要对示例路径执行。

## 可复制调用

> 使用 REA 分析我提供的 Electron 应用，说明搜索功能涉及的模块、调用关系与证据位置，标出推断。随后为当前项目提出实现方案。

## 建议验收

先分析一个已知结构的小样例，核对模块和引用；复杂结论必须能回到具体证据。配置好 MCP 不等于所有原生后端均可用。
