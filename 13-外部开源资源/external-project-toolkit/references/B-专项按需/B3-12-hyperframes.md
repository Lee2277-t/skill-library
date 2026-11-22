# 第三批 12 · HyperFrames：HTML 到视频的热门备用

- 来源：[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：视频CLI及配套Skills。B-专项按需；接入成本：中。

## 为什么收录

以 HTML 和可定位时间的动画制作并渲染视频，适合工具发布短片。累计榜及当日趋势均有信号，详细数据见热门观察；不作为普通工具开发的默认依赖。

## 接入入口

上游要求 Node.js 22+、FFmpeg；在实际视频项目目录按上游方式接入核心技能：

```powershell
npx hyperframes skills update
```

这是上游技能安装更新入口，不代表渲染已通过。创建、预览、渲染分别参照当前 README；不要在上游源码仓库内使用可能覆盖源目录的本地安装方式。

## 可复制调用

> 用 HyperFrames 为当前工具制作 10 秒操作说明，复用现有录屏和图标，先做最小 HTML 样片，预览后渲染 MP4，并保留可编辑项目。

## 建议验收

确认预览与成片的时间轴、素材、字体和音轨一致。与 Remotion 根据项目技术栈选一种，不为追热度迁移既有工程。

