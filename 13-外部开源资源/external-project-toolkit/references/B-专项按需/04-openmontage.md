# 04 · OpenMontage：视频生产工作区

- 来源：[calesthio/OpenMontage](https://github.com/calesthio/OpenMontage)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：视频制作系统，含流程、工具及技能。B 档：有宣传片或剪辑需求时接入。

## 解决什么问题

组织脚本、素材生成或检索、剪辑、配音与合成，支持真实视频素材工作流。需要完整项目，不适合仅复制一个 Skill 文件。

## 如何接入

上游前提：Python 3.10+、Node.js 18+、FFmpeg 和编码 agent。在独立工作目录获取：

```powershell
git clone https://github.com/calesthio/OpenMontage.git
```

README 提供 `make setup` 和 Windows PowerShell 替代步骤；按当前文档配置环境。agent 先读 `AGENT_GUIDE.md`、`PROJECT_CONTEXT.md`，再选择 pipeline。服务商密钥按流程配置，费用取决于所选服务。

## 可复制调用

> 用 OpenMontage 制作 30 秒小程序演示视频，使用我提供的录屏、图标与文案，输出 1080p MP4。先确认当前支持的制作流程，做 5 秒样片，再完成全片。

## 建议验收

样片及成品能播放，时长、分辨率、声音和字幕符合任务；保存制作工程。已有素材剪辑不必引入全部生成服务。
