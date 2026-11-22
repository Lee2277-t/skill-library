# 第二批 08 · ai-memory：跨编码工具的长期记忆与交接

- 来源：[akitaonrails/ai-memory](https://github.com/akitaonrails/ai-memory)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：记忆服务、CLI 与宿主 hooks/MCP 集成。B 档：频繁跨工具接力时评估。

## 解决什么问题

为不同编码客户端保存项目知识、交接状态和历史。上游以 Git 管理的 Markdown 为事实源，数据库用于索引。与 claude-mem 有重叠，先按宿主支持和召回效果选择一种，再考虑同时接入。

## 如何接入

上游支持矩阵将 Windows WSL2 列为支持、原生 Windows 列为实验。按仓库 Windows 文档选择部署方式，安装二进制后：

```powershell
ai-memory setup
```

已完成配置后可用 `ai-memory run` 启动目标编码客户端。setup/启动可能配置 hooks、MCP 和后台服务，应明确安装范围及服务位置；不能仅复制提示词当作完成接入。

## 可复制调用

> 用 ai-memory 为当前项目保存已完成事项、失败方案和下一步，在另一个已支持的编码客户端中恢复，并核对原始记录与当前代码是否一致。

## 建议验收

做一次跨客户端交接，检查项目隔离、记录归属和召回准确性。人工维护的重要决策文档继续保留。
