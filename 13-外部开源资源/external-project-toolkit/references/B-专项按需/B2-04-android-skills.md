# 第二批 04 · android/skills：Android 专项工程技能

- 来源：[android/skills](https://github.com/android/skills)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：标准 Agent Skills 合集。B 档：Android 原生项目可优先使用。

## 解决什么问题

为 Android 的特定工程模式提供官方领域指引，聚焦模型容易出错的专项任务；不应把它理解为全部 Android 开发知识。小程序与 Electron 项目通常无需加载。

## 如何接入

已具备 Android CLI 时，可按需安装到项目：

```powershell
android skills add r8-analyzer --project=.
```

这是上游示例，适合对应分析任务；其他任务先查询当前可选技能。上游另提供 Claude Code 与 Codex 插件安装路径。应明确目标 agent，避免默认给所有检测到的工具安装；实际构建仍需项目匹配的 SDK、JDK、Gradle 等环境。

## 可复制调用

> 使用 android/skills 中匹配的技能分析当前 Android 工程的 R8 构建问题，先读取报错和构建配置，再做最小修复，并验证 release 构建及关键页面。

## 建议验收

执行任务对应的真实构建或设备检查；区分编译成功与交互验证。所需技能不存在时准确说明，不编造技能名称。
