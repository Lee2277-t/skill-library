# 07 · knowledge-work-plugins：岗位工作流

- 来源：[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：以 Claude Cowork 为主要目标、兼容 Claude Code 的插件合集。A 档：产品与办公工作覆盖面广，完整集成成本中等。

## 解决什么问题

可按产品管理、营销、数据、客户支持等岗位选择工作流。对本库优先考虑产品规格、用户研究汇总和数据分析；文档最终排版继续用现有办公技能。

## 如何接入

Claude Code 的上游示例：

```powershell
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install sales@knowledge-work-plugins
```

第二行演示销售插件；实际按所需目录选择插件。各插件包含 manifest、连接配置、commands 和 skills。Codex 等宿主需单独适配；不能把 Claude 插件视为原生可用。读取领域流程也不会自动获得企业系统访问权限。

## 可复制调用

> 参考 knowledge-work-plugins 的 product-management 流程，把当前小程序需求整理为产品规格，列出目标用户、主要流程和验收标准。只使用当前已提供资料，交由现有 Word 技能排版。

## 建议验收

用一份真实输入完成一项工作流，核对结论可追溯。若使用连接器，另验数据来源及访问范围。
