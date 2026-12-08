---
name: cover-mv-subtitles
description: 为翻唱 MV、歌词 MV 制作或审查中日双语歌词字幕。用于歌词时间轴、断行、画面负空间、字色、手机可读性、ASS 烧录及 SRT 导出。
when-not-to-use: 只排歌词层；整片 MV 转 music-mv，不产译文，卡拉 OK/竖排未验证
---

# 翻唱 MV 字幕排版

让歌词落进画面的负空间。保留人物、手势、地平线和主要光效的位置。已交付作品作为案例时，只读取素材，试跑产物另存。

## 使用流程

1. 准备干净背景和校过的歌词时间轴。已有 LRC 或 ASR 时间戳时，以成片音轨听校每句起音、停顿和句尾。需要手工断行时，在歌词字段内写 JSON 换行符。
2. 用两个脚本从同一份 cue 输入生成落点建议、ASS 和 SRT。手机是默认档。用 `--profile desktop` 出桌面档。
3. 先预览最难读的段落。最长句、高光最强、主体最靠近字幕如果出现在不同时间，就各取一段；快速段用带音频的连续片段。以正常速度检查 360 px 宽的画面，再铺全片。

## 快速试跑

在技能目录运行这组 PowerShell 命令。需要 Python 3、Pillow、NumPy，和带 `ass` 滤镜与 `libx264` 的 FFmpeg。样例由两条测试歌词和一张程序生成的干净亮底组成，歌词在最初 5 秒内出现。

```powershell
$skillDir = (Get-Location).Path
$demoDir = New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ("cover-mv-" + [guid]::NewGuid()))
Push-Location $demoDir.FullName
try {
    ffmpeg -hide_banner -f lavfi -i "color=c=0xECECEC:s=1920x1080" -frames:v 1 -threads 1 -update 1 bg.png
    python "$skillDir/scripts/sub_place.py" bg.png --cues "$skillDir/assets/sample-cues.json" --json place.json
    python "$skillDir/scripts/sub_build.py" "$skillDir/assets/sample-cues.json" --place place.json -o lyrics.ass --srt lyrics.srt
    ffmpeg -hide_banner -loop 1 -framerate 24 -i bg.png -vf "ass=lyrics.ass" -t 5 -c:v libx264 -pix_fmt yuv420p preview.mp4
    ffmpeg -hide_banner -i preview.mp4 -vf "scale=360:-2" -c:v libx264 -pix_fmt yuv420p preview-phone.mp4
    $demoDir.FullName
} finally {
    Pop-Location
}
```

实际项目用未烧字幕的 16:9 视频或背景。预览非开头段落时，把输出侧的 `-ss` 放在输入和滤镜选项之后，让 ASS 沿用原时间轴。核对预览里确实有应出现的歌词，并保留原速音轨做节奏验收。命令和输入细节见 [字幕规范](references/02-字幕规范.md)。

## 验收

- 在 360 px 宽的预览里，主句和译文都能在原停留时间内读完。查最短的连续唱句、最长句及跨镜切换。
- 看连续画面中的人物和光效。落点脚本的 `passes` 只反映单帧的估算，跟着镜头运动的遮挡和罕见高光要逐段看片。若提示对比度不足，试更细的 `--grid 24x16`、手工断行或换位置、字色。
- 核对 FFmpeg 的 `fontselect` 日志和抽帧。日文字形、中文繁简、字重都要对。ASS 主句和译文的实际字色同时检查。
- 交付成片、ASS、SRT，并保留复现所需的 cues、落点 JSON 与字体选择。按歌和项目约定处理字号以外的版式，包括编号、音乐段落层级和留空。

## 参考

- [字幕规范](references/02-字幕规范.md)用于时间轴格式、排版、预览与段落设计。
- [制作流程](references/01-流程规范.md)用于需要从音频做到成片的项目。
- [研究笔记](references/03-研究笔记.md)和 [字体库](references/04-字体库.md)用于选择版式和字体。`assets/sample-hero.webp` 和 `assets/sample-sections.webp` 是视觉对照样例。
- 卡拉 OK、竖排和定制运动属于单独的排版实验。卡拉 OK 先有音节时间轴，竖排先验证长音、标点和混排。

## 何时不用

- 要整支 MV（分镜、角色、镜头运动、压歌出片）：转 `music-mv`；这里只做歌词层，硬用会得到「字幕很好、画面没有」。
- 需要翻译或校译文：本技能按已给译文排版，不产译文；把机翻直接烧进成片，改一句就要重渲整段。
- 卡拉 OK 逐字、竖排、定制运动：文件里已列为单独实验，先有音节时间轴或先验证混排；直接套主流程会把断行、字号和停留时间算错。
