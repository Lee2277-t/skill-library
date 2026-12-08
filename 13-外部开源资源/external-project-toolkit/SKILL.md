---
name: external-project-toolkit
description: 从本地收藏的开源资源中为实用工具项目选择工程流程、界面设计、浏览器验收、自动化或插件等能力。用于要求使用本资源库、评估已收录资源或按工具类型选择技能的任务。
when-not-to-use: 参考卡只是上游文档摘要，不能替代上游完整技能与运行时；不因收录而批量安装
---

# 收藏资源项目调用入口

此技能是本地选择与接入指引。参考卡是 2026-10-26 的上游文档摘要，不是已安装组件，也不能替代上游完整技能与运行时。

## 按任务读取一张使用卡

以实用工具开发为主时，优先复用项目已有的 Windows、Electron、Tkinter 交付技能；网页验收选 Playwright CLI，界面改进选 Impeccable，React 质量检查选 Vercel Agent Skills。热门条目只帮助发现，不作为默认安装清单。

| 需求 | 参考卡 |
|---|---|
| 规格、测试、缺陷定位 | [skills](references/A-优先复用/02-skills.md) |
| 架构图、流程图、品牌图解 | [diagram-design](references/A-优先复用/03-diagram-design.md) |
| 产品、运营、数据等岗位流程 | [knowledge-work-plugins](references/A-优先复用/07-knowledge-work-plugins.md) |
| Electron、二进制、应用行为研究 | [REA](references/B-专项按需/01-rea.md) |
| 视频生产、剪辑与合成 | [OpenMontage](references/B-专项按需/04-openmontage.md) |
| 跨会话历史检索与上下文 | [claude-mem](references/B-专项按需/05-claude-mem.md) |
| 参数化 CAD 与制造模型 | [text-to-cad](references/B-专项按需/09-text-to-cad.md) |
| 显存受限的本地推理实验 | [AirLLM](references/C-条件成熟再用/08-airllm.md) |
| 生产故障、日志指标与运维 | [OpenSRE](references/C-条件成熟再用/10-opensre.md) |
| 编码客户端的模型代理接入 | [free-claude-code](references/C-条件成熟再用/06-free-claude-code.md) |
| 查找 Claude Code 插件 | [claude-plugins-official](references/A-优先复用/B2-02-claude-plugins-official.md) |
| 查找 Cursor 插件与规范 | [cursor/plugins](references/A-优先复用/B2-07-cursor-plugins.md) |
| Android 原生工程专项任务 | [android/skills](references/B-专项按需/B2-04-android-skills.md) |
| 独立编码客户端 | [OpenCode](references/B-专项按需/B2-05-opencode.md) |
| 多编码客户端任务工作台 | [Orca](references/B-专项按需/B2-06-orca.md) |
| 跨客户端记忆和项目交接 | [ai-memory](references/B-专项按需/B2-08-ai-memory.md) |
| 软件批处理或 CLI 包装 | [CLI-Anything](references/B-专项按需/B2-09-cli-anything.md) |
| 节点式素材生成工作流 | [ComfyUI](references/B-专项按需/B2-10-comfyui.md) |
| 配音、声音设计与转写 | [VoiceStudio](references/B-专项按需/B2-11-voicestudio.md) |
| 大型多 agent 编排框架评估 | [Ruflo](references/C-条件成熟再用/B2-03-ruflo.md) |

### 第三批：实用工具开发与热门备用

| 需求 | 参考卡 |
|---|---|
| 本地网页工具端到端验收 | [playwright-cli](references/A-优先复用/B3-01-playwright-cli.md) |
| 本地网页测试与MCP开发及界面设计 | [anthropics-skills](references/A-优先复用/B3-02-anthropics-skills.md) |
| React工具性能及表单可访问性 | [vercel-agent-skills](references/A-优先复用/B3-03-vercel-agent-skills.md) |
| 界面层级与错误状态及使用体验 | [impeccable](references/A-优先复用/B3-04-impeccable.md) |
| 多步骤工具项目与跨会话交接 | [planning-with-files](references/A-优先复用/B3-05-planning-with-files.md) |
| 后续按具体缺口寻找技能 | [find-skills](references/A-优先复用/B3-06-find-skills.md) |
| 复杂功能的规格排错与完成验证 | [superpowers](references/B-专项按需/B3-07-superpowers.md) |
| 自动填表与页面操作及探索验收 | [agent-browser](references/B-专项按需/B3-08-agent-browser.md) |
| 文件接口与定时工作流 | [n8n-skills](references/B-专项按需/B3-09-n8n-skills.md) |
| 处理外部输入或系统命令的工具审查 | [trailofbits-skills](references/B-专项按需/B3-10-trailofbits-skills.md) |
| React视频与工具演示片 | [remotion-skills](references/B-专项按需/B3-11-remotion-skills.md) |
| HTML动画到视频及产品短片 | [hyperframes](references/B-专项按需/B3-12-hyperframes.md) |

## 执行方式

1. 根据当前任务选择最小必要资源。等级代表本库常见用途的优先度，不覆盖用户明确选择。
2. 检查已安装的技能、连接器、MCP 或 CLI，复用现有能力。缺失时明确指出缺失项；参考卡不能执行真实工具操作。
3. 如需接入，复核对应官方仓库当前说明，按已授权范围安装完整技能及依赖；不要只复制单个 SKILL.md 后宣称安装成功。
4. 阅读选中上游技能及必要支持文件，遵循当前项目指令实施；不要因资源被收录而批量安装。
5. 先完成卡中建议的最小验收，再处理实际任务。若运行条件不足，可完成文档、设计或代码准备，并准确报告未验证部分。
6. 交付时区分文档核对、安装完成和运行通过，写清具体产物和证据。需要持续使用时，在实际项目记录版本与入口。

## 何时不用

- 需要上游真实能力（跑脚本、装依赖、调 API、出图）：参考卡是 2026-10-26 的文档摘要，不能执行；必须先按官方仓库装完整技能与运行时，否则交付的是「看起来接好了、一跑就断」的方案。
- 本机已有对口技能（Windows/Electron/Tkinter 交付、网页验收、界面打磨）：优先用本地技能，别为了「用上收藏库」再绕一层适配；层数越多，验收口径越难对齐。
- 要判断许可证、长期跟进版本、或替用户决定装不装：本库不缓存许可证结论；许可与版本回官方仓库现查，凭摘要拍板会把不可分发的东西装进项目。
