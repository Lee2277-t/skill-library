# 第三批 03 · Vercel Agent Skills：React 工具质量检查

- 来源：[vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：Agent Skills合集。A-优先复用；接入成本：低。

## 为什么适合你

适合 React/Next.js 工具的加载、数据请求和组件性能；`web-design-guidelines` 可检查表单、焦点、键盘操作与交互状态。纯 HTML 工具可用界面规范，不应为使用技能而迁移框架。

## 接入入口

```powershell
npx skills add vercel-labs/agent-skills
```

选择当前任务所需子技能，优先界面规范及 React 性能方向；部署成本类技能需要实际 Vercel 项目数据，不适用于所有离线工具。

## 可复制调用

> 用 Vercel 的相关技能检查这个 React 表格处理工具，优先修复导入大文件后的卡顿和重复渲染，并检查表单标签、焦点与键盘操作。

## 建议验收

用同一份代表性数据比较修改前后的操作延迟，运行构建及关键交互回归。不要为理论优化修改无关代码。

