# 第二批 11 · VoiceStudio：本地语音与配音工作台

- 来源：[debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：桌面语音应用及本地 API/MCP，另有安装技能。B 档：配音、转写或有声内容任务使用。

## 解决什么问题

组织语音生成、声音设计、视频配音、转写和有声书流程。可为 OpenMontage 或游戏项目提供音频；实际语言质量与速度取决于选定引擎和设备，不直接采用上游语言数量宣传作为验收。

## 如何接入

Windows 可从 [Releases](https://github.com/debpalash/VoiceStudio/releases/latest) 获取 `.exe`，按安装文档准备对应引擎和模型。上游也提供：

```powershell
npx skills add debpalash/VoiceStudio
```

这是安装辅助技能，不等于语音应用与模型已就绪。先读上游 agent 安装指引，核对硬件、已有数据及模型下载大小。默认本地流程和可选远程服务应按实际配置区分。

## 可复制调用

> 用 VoiceStudio 为当前游戏生成一段 15 秒中文旁白，先用内置声音或我有权使用的声音生成短样，检查发音和停顿，确定后导出项目要求的音频，并保存引擎及参数。

## 建议验收

实际试听样片及成品，核对文字、时长、噪声和导出格式；API/MCP 需求另验一次真实调用。
