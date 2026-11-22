# 第二批 07 · cursor/plugins：Cursor 插件与规范参考

- 来源：[cursor/plugins](https://github.com/cursor/plugins)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：多插件市场仓库与插件结构参考。A 档针对插件发现；需要使用 Cursor 或适配其规范。

## 解决什么问题

查找工程流程、学习辅助和外部工具集成。可关注 `cli-for-agent`、`agent-compatibility` 等与本库开发辅助相关的条目。具体条目能力以自身文档为准。

## 如何接入

先按目标插件目录读取 README 和 `.cursor-plugin/plugin.json`；仓库市场清单位于 `.cursor-plugin/marketplace.json`。依目标插件的当前安装说明接入，不编造通用安装命令。

插件可能同时包含 Skills、Cursor `.mdc` rules、MCP 配置，复制 Skill 文件不能迁移全部行为。Codex/Qoder 等工具需分别适配宿主规则和连接器，外部服务通常还要认证。

## 可复制调用

> 参考 cursor/plugins 的 cli-for-agent，为当前本地工具整理适合 agent 调用的命令接口，先读该插件完整指引，明确参数、结构化输出与错误行为，再实现最小必要部分。

## 建议验收

验证所选插件实际加载及目标任务行为。跨宿主使用时记录哪些流程已迁移、哪些 Cursor 专有能力未迁移。
