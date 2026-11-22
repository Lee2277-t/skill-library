# 第三批 11 · Remotion Skills：程序化视频备用

- 来源：[remotion-dev/skills](https://github.com/remotion-dev/skills)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：Remotion专项Skills。B-专项按需；接入成本：中。

## 为什么收录

官方维护的 Remotion 工程指引，可用于工具演示、数据动画或带字幕的视频。属于热门备用，与实用工具核心开发分开；当日热度证据见本目录热门观察。

## 接入入口

```powershell
npx skills add remotion-dev/skills
```

需要实际 Remotion 项目与渲染环境，技能安装本身不会生成视频。按具体任务读取动画、音频、字幕或渲染规则，避免加载全部资料。

## 可复制调用

> 用 Remotion 技能为当前工具制作 10 秒功能演示，先渲染一段含真实截图和标题的样片，验证后再扩展，保存源码及最终 MP4。

## 建议验收

播放渲染成品，核对画面、音轨、字幕和时长。已有 OpenMontage 工程使用 Remotion 时，可作为其专项补充，不必另建重复视频系统。

