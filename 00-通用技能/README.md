# 通用技能

整理日期：2026-10-28，2026-11-02 补至 18 项，2026-11-07 补至 19 项。这里集中可跨项目复用的工程、技能管理与辅助能力。通用不代表所有宿主都能直接运行，使用前仍需核对工具和依赖。

| 技能 | 用于什么 | 入口 |
|---|---|---|
| 证明式验收 prove-it | 交付前提供测试与界面证据；减少反复犯错 | [prove-it/SKILL.md](prove-it/SKILL.md) |
| 代码审查 | 只读检查变更中的具体缺陷 | [代码审查/SKILL.md](代码审查/SKILL.md) |
| JS 单文件拆模块验证 | 检查跨模块引用、接口与异步行为 | [JS单文件拆模块验证/SKILL.md](JS单文件拆模块验证/SKILL.md) |
| 技能创建 | 创建、精简和维护可复用技能 | [技能创建/SKILL.md](技能创建/SKILL.md) |
| 技能安装 | 将选定技能安装到目标宿主 | [技能安装/SKILL.md](技能安装/SKILL.md) |
| AI 看视频 | 用时间戳关键帧和转录理解本地或网络视频 | [AI看视频/SKILL.md](AI看视频/SKILL.md) |
| 浏览器自动化 | 网页操作、表单、下载与流程验证 | [浏览器自动化/SKILL.md](浏览器自动化/SKILL.md) |
| 可视化图表 | 图解、交互说明与数据可视化 | [可视化图表/SKILL.md](可视化图表/SKILL.md) |
| 需求追问 grill-me | 需求与方案的多轮追问；显式入口 | [grill-me/SKILL.md](grill-me/SKILL.md) |
| grilling | grill-me 的实际执行依赖 | [grilling/SKILL.md](grilling/SKILL.md) |
| 追问拷打 grill | 中文 5 档强度（浅问→拷打）的分轮追问；与上两项同源不同版，别同时装 | [追问拷打/SKILL.md](追问拷打/SKILL.md) |
| 上下文压缩与交接 | 保留目标、约束、决策、文件、验证和下一步 | [context-compression/SKILL.md](context-compression/SKILL.md) |
| 项目计划交接 | 跨对话核对计划、完成范围、现场变化与准确续做停点 | [项目计划交接/SKILL.md](项目计划交接/SKILL.md) |
| 按任务选择技能 | 筛选必要技能、检查误触发，不自动停用或写全局账本 | [按任务选择技能/SKILL.md](按任务选择技能/SKILL.md) |
| 记忆系统设计 | 跨会话实体、有效时间与持久检索，区别于摘要交接 | [记忆系统设计/SKILL.md](记忆系统设计/SKILL.md) |
| 论点权重编辑 | 突出核心贡献和证据，压缩与论证无关的背景 | [论点权重编辑/SKILL.md](论点权重编辑/SKILL.md) |
| 增量验证 | 按改动影响范围选最小必要检查集，覆盖受影响功能 | [增量验证/SKILL.md](增量验证/SKILL.md) |
| Superpowers 开发流程 | 15 个子技能：写计划、执行计划、TDD、系统化排错、完成前验证 | [Superpowers 开发流程/SKILL.md](Superpowers%20开发流程/SKILL.md) |
| Karpathy 编码四原则 | 先想清楚、简单优先、外科手术式改动、可验证成功标准 | [Karpathy 编码四原则/SKILL.md](Karpathy%20编码四原则/SKILL.md) |

## 调用

把所需 SKILL.md 的绝对路径发给 agent，例如：

```text
读取 D:\workspace\skill\00-通用技能\prove-it\SKILL.md，
按当前项目和本次改动给出可复核的交付证据，并说明未验证的部分。
```

prove-it 保留上游原版正文及 agents 元数据，并附 MIT 许可证。2026-11-07 已把同一仓库的 `grill`（中文 5 档追问）收进本目录，`architect`、`tidy` 收进 11-开发辅助；三者同样保留上游原文与许可证，各附 `_来源.md`。全部条目只做资料库收录，没有修改任何宿主的全局安装目录。当前可按路径读取；要自动出现在其他项目的技能列表中，还需安装到对应宿主的发现目录。

## 依赖与使用范围

- 按当前任务选用，不要求每次开发都加载这些技能。
- prove-it 的浏览器步骤用于可运行的网页流程；原生 GUI、后端或纯文档任务按实际环境提供证据，不编造浏览器测试或截图。其他工具规范、项目指令和用户授权仍有效。
- 不因加载验收技能自动扩大到无关重构或批量删除测试；先核对测试所守护的真实行为。
- 专项技能仍在小程序、Electron、Office 等原分类；外部资源使用卡仍在第 13 类，不把资料卡当作已安装技能。

## 文件数量会影响额度吗

**磁盘文件数量不等于上下文用量。** 官方说明，Codex 先使用技能名称、描述与路径做发现，选中后再读取完整 SKILL.md，支持资源按需读取。因此，已安装技能的元数据、实际读取的正文和工具输出会占用上下文；没有读取的模板、脚本、图片与归档不会因存在于磁盘就全部加入上下文。[官方技能说明](https://learn.chatgpt.com/docs/build-skills)

额度还受模型、上下文、推理和工具使用等因素影响，无法仅凭文件数估算。本次移动目录主要改善查找，不承诺固定节省比例。执行更多验收或读取大量截图可能增加单次消耗，也可能减少返工。[官方额度说明](https://learn.chatgpt.com/docs/pricing)

本库是普通资料目录，不等于全部已被宿主注册。使用时只给出相关技能路径，避免“读取整个技能库”；脚本、模板和历史原稿保留按需读取，不为了减少文件数破坏技能完整性。

## 需求追问与上下文压缩（2026-10-27）

本次新增的 grill-me、grilling、context-compression 已安装到 Codex 用户级目录，下一轮可发现；如果未刷新，重开会话。其他条目仍按各自来源文件的实际安装状态判断。

- 需求追问：说“用 grill-me 帮我梳理这个工具的需求”，或显式使用 $grill-me。该入口依赖 grilling，不能只复制入口。
- 整理交接：说“用 context-compression 整理当前任务，保留目标、用户约束、关键决策、修改文件、测试结果和下一步”。
- Codex 本身具有按阈值自动压缩历史的配置；未设置时采用模型默认值。这不是新增 Skill 提供的 Hook，本次没有改动阈值。见 [官方配置说明](https://learn.chatgpt.com/docs/config-file/config-reference)。
- context-compression 的评估脚本是演示工具，不是压缩调度器；它不会自动删聊天、修改系统提示或保证固定比例节省额度。

## AI 看视频（2026-10-28）

收录 `bradautomates/claude-video` 的 `watch` 技能 v0.3.2，保留完整脚本和 MIT 许可证，未全局启用。它既能先抽帧和取字幕再交给当前视觉模型分析，也能在配置 `GEMINI_API_KEY` 后调用 Gemini 直接理解整段视频。

本地引擎需要 Python 3.10+、FFmpeg/ffprobe 和当前版 yt-dlp；当前机器尚未安装 FFmpeg 与 yt-dlp。先运行 `AI看视频\scripts\setup.py` 检查依赖，再按公开视频或隐私要求选择 Gemini 或本地引擎。

## 工程流程与编码纪律（2026-11-02）

- [Superpowers 开发流程](Superpowers%20开发流程/SKILL.md)：上游 `obra/superpowers` 的 `skills/` 全部 84 个文件（15 个子技能）逐文件与上游 blob 哈希一致，本库根 `SKILL.md` 是新写的中文选路入口。上游的 `using-superpowers` 依赖宿主自动发现并注入 hooks，本库不注册命令，按路径手动读；它与 `mattpocock/skills`、prove-it、代码审查 有重叠，一次任务只选一套主流程。
- [Karpathy 编码四原则](Karpathy%20编码四原则/SKILL.md)：只收单个 `SKILL.md`（上游 `skills/karpathy-guidelines/SKILL.md`，哈希一致）。上游仓库根没有 LICENSE 文件，依据该文件 frontmatter 里的 `license: MIT` 收录，要再分发需先回上游确认。
- 两项都只落在本库，未安装到任何宿主的技能目录。
