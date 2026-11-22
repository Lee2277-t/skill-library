# 03 · diagram-design：可交付的架构与流程图

- 来源：[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：Agent Skill。A 档：图解需求多、产物容易复用。

## 解决什么问题

生成单文件 HTML＋SVG 图解，用于架构、流程、时序或对比说明，可按品牌风格组织。更适合需要排版与交付的图；简单技术关系可继续使用现有 Mermaid 能力。

## 如何接入

```powershell
npx skills add cathrynlavery/diagram-design
```

上游入口为 `skills/diagram-design/SKILL.md`，需要配套 references、assets、scripts。不能只拿入口文件。静态图可浏览器查看；导出功能按上游依赖另验。

## 可复制调用

> 用 diagram-design 为当前小程序画架构图，区分页面、云函数、数据库与外部服务；只画代码中实际存在的模块。输出可双击打开的 HTML，保留 SVG，并检查中文标签与箭头不重叠。

## 建议验收

浏览器打开成品，检查中文、连接线、缩放和模块准确性；如任务要求 PNG/SVG，实际导出并打开检查。可将成品交给现有 Word/PPT 技能使用。
