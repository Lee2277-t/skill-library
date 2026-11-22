# 第三批 05 · planning-with-files：让多步骤项目可续接

- 来源：[OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：规划Skill及可选hooks。A-优先复用；接入成本：低至中。

## 为什么适合你

把计划、发现与进展放入 `task_plan.md`、`findings.md`、`progress.md`。适合较长的工具开发、打包排错与跨会话任务；几行小改动不必引入完整流程。

## 接入入口

上游跨工具 Skills CLI 支持按名称安装，中文变体为 `planning-with-files-zh`。插件、npm、Skills CLI 的 hooks 与命令覆盖不同；先读上游安装矩阵，再选择安装范围。

不能因为计划文件存在就宣称自动恢复或完成拦截已生效；依赖 hooks 的行为要单独验证。与已有交接文档重叠时只保留一份事实来源。

## 可复制调用

> 用 planning-with-files 跟踪这个工具从需求到打包的工作，记录阻塞、测试证据和下一步；中途换会话后从这些文件恢复。

## 建议验收

新会话能准确恢复剩余事项，已完成项有可核对产物；若依赖 hooks，按上游诊断入口验证注册情况。

