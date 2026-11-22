# 第二批 02 · claude-plugins-official：Claude 插件发现入口

- 来源：[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：插件目录，包含 Anthropic 自维护与外部插件。A 档针对插件发现；实际收益取决于使用 Claude Code。

## 解决什么问题

按需求查找现成插件，复用命令、技能、agent 定义或 MCP 配置。它不是一个囊括所有能力的 Skill；与上一批 knowledge-work-plugins 的岗位流程合集定位不同。

## 如何接入

在 Claude Code 的 `/plugin` → Discover 中选择插件，或按上游格式运行：

```text
/plugin install {plugin-name}@claude-plugins-official
```

花括号是占位符，需替换为市场实际名称。核对具体插件 README、manifest 与依赖；`plugins/` 和 `external_plugins/` 的维护方不同。跨宿主迁移要分别适配，不能把 Claude 插件直接视为 Codex 原生插件。

## 可复制调用

> 从 claude-plugins-official 查找适合当前代码审查任务的插件，比较它与现有能力。选定后按当前工具支持的方式接入，说明实际安装范围并验证入口。

## 建议验收

确认所选插件加载成功，用一个小任务验证实际功能；需要 MCP 的插件另验连接。不要把“已浏览目录”报告为“插件已可用”。
