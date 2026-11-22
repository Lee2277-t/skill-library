# 第三批 02 · Anthropic Skills：挑选工具开发子技能

- 来源：[anthropics/skills](https://github.com/anthropics/skills)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：Agent Skills合集。A-优先复用；接入成本：低至中。

## 为什么适合你

重点看 `webapp-testing`、`mcp-builder`、`frontend-design`：分别用于本地网页验证、工具接口服务和前端设计。已有办公技能继续复用，不需整包替换。

## 接入入口

Claude Code 可注册 `anthropics/skills` 市场并选择 `example-skills`；其他宿主按完整子技能目录适配。优先阅读仓库 `skills/webapp-testing/SKILL.md` 或 `skills/mcp-builder/SKILL.md` 及配套脚本。

测试需要 Playwright 等实际环境，MCP 开发需要对应语言 SDK。仓库各子目录许可不同，不应把全部文档技能视作同一开源许可。

## 可复制调用

> 参考 mcp-builder，把当前已有的文件转换函数封装成最小 MCP 服务，明确输入路径、输出文件和错误返回，并验证真实客户端调用。

## 建议验收

以一个有效输入和一个失败输入完成真实调用；网页测试则核对交互和输出。只读技能文档不等于已接入测试或 MCP 工具。

