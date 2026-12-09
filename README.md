# 本机 Skill 技能库（按用途命名）

旧技能已于 2026-10-26 完成一轮整理，详见 [旧技能整理报告](旧技能整理报告.md)。原有 57 项继续保留；2026-10-27 新增 prove-it 并集中通用技能，当时共 63 项。整理版可按路径读取，已安装原件不会因此自动更新。

新增（2026-10-26）：[13-外部开源资源](13-外部开源资源/README.md)，四批去重后共 34 个 GitHub 资源，附中文使用卡、接入前提及统一调用入口。以实用工具开发为主时先看 [选用指南](13-外部开源资源/实用工具开发选用指南.md)，另备 [热门技能观察](13-外部开源资源/热门技能观察-2026-10-26.md)。外部待接入资源不计入下面原有 57 个技能的统计；可筛选清单见 [外部资源总表](13-外部开源资源/资源总表.csv)。

统计口径（2026-12-07 复核）：**106 个技能目录**、**14 个用途分类**；把合集内部的子技能也算上，全库共 **180 个 `SKILL.md`**（备份快照 `_备份/` 自 2026-12-09 起不随仓库发布）。同页另有 **34** 项外部资源使用卡。2026-12-08 起 `_整理记录/`（内部整理快照）不再随仓库分发，仅保留在本机工作目录，技能内容不受影响。

新增（2026-11-02，按用户给的十项榜单收录）：技能形态的 8 项已整包落盘并逐文件与上游 blob 哈希比对一致——[Hallmark 页面设计](09-设计与创意/Hallmark%20页面设计/SKILL.md)（183 个上游文件，50 套主题＋sloplint 检查器）、[安全审计六步法](11-开发辅助/安全审计六步法/SKILL.md)（Cloudflare，20 个文件）、[Claude SEO 全站审计](10-网站与部署/Claude%20SEO%20全站审计/SKILL.md)（26 子技能＋19 agent，253 个文件）、[Impeccable 界面打磨](09-设计与创意/Impeccable%20界面打磨/SKILL.md)（58 个文件、24 个命令定义）、[Superpowers 开发流程](00-通用技能/Superpowers%20开发流程/SKILL.md)（15 个子技能、84 个文件）、[Karpathy 编码四原则](00-通用技能/Karpathy%20编码四原则/SKILL.md)、[设计工程师技能集](09-设计与创意/设计工程师技能集/SKILL.md)（14 门、94 个文件）、[Taste 网页美术方向](09-设计与创意/Taste%20网页美术方向/SKILL.md)（39 个文件＋库内实测计数）。三个多技能合集各写了本库自己的中文选路 `SKILL.md`，上游原文一字未改。首次使用会卡住的地方都写进各目录的 `_来源.md`：claude-seo 要先 `setup` 建 venv，Impeccable 缺引擎二进制，截图／渲染类脚本要真浏览器——这些都未擅自安装或执行。
另两项不是 skill 形态（没有可被本库调用的 `SKILL.md`），按外部资源约定只写使用卡：[第四批01 t3code](13-外部开源资源/external-project-toolkit/references/B-专项按需/B4-01-t3code.md) 与 [第四批02 TradingAgents](13-外部开源资源/external-project-toolkit/references/C-条件成熟再用/B4-02-tradingagents.md)。
同日补登记：[增量验证](00-通用技能/增量验证/SKILL.md)、[记忆系统设计](00-通用技能/记忆系统设计/SKILL.md)、[论点权重编辑](00-通用技能/论点权重编辑/SKILL.md)、[陪伴AI记忆与感知](03-桌面应用与桌宠/陪伴AI记忆与感知/SKILL.md)、[AI音乐MV全流程](09-设计与创意/AI音乐MV全流程/SKILL.md) 五项早已落盘却漏在 [`技能总表.csv`](技能总表.csv) 之外，本次一并补进；当时总表 87 行（2026-11-07 增至 90 行）。


新增（2026-11-07，同步 nagi-studio/skills）：上游 `main` 已到 `b7bb3ee09f502ffd68cee984b8344b2af3b616e6`，比 2026-10-31 的快照新增技能 `rookie/tidy`、5 张视频封面，`README.md`／`README.en.md`／`.claude-plugin/plugin.json` 有改动，原有 4 个技能的正文与 `agents/openai.yaml` 一字未变。本次新增 [项目大扫除](11-开发辅助/项目大扫除/SKILL.md)（`tidy`）、[技术选型比较](11-开发辅助/技术选型比较/SKILL.md)（`architect`）、[追问拷打](00-通用技能/追问拷打/SKILL.md)（`grill`，中文 5 档强度版），并复核 [证明式验收](00-通用技能/prove-it/SKILL.md) 与 [去网页AI味](09-设计与创意/去网页AI味/SKILL.md) 仍与上游一致。三个新条目保留上游原文、`agents/openai.yaml` 与 MIT 许可证，各附 `_来源.md` 和 `来源指纹.json`；只做资料库收录，未安装到任何宿主的全局目录。上游快照、逐文件指纹与差异保存在 `_整理记录/2026-11-07-nagi-skills`（内部记录，不随仓库分发）。

新增（2026-12-06，补登记 15 项）：全库核对发现 2026-11 下旬由其他会话新增的 15 个技能目录一直没有进 [`技能总表.csv`](技能总表.csv)——[自主分派任务](00-通用技能/auto-dispatch/SKILL.md)、[Codex 状态栏](00-通用技能/create-statusline/SKILL.md)、[交给外部 agent](00-通用技能/delegate-to-external-agent/SKILL.md)、[交付前伪阻断自检](08-办公文档/delivery-no-pseudoblock/SKILL.md)、[横向翻页网页 PPT](08-办公文档/guizang-ppt-skill/SKILL.md)、[大白话改写](08-办公文档/plain-language/SKILL.md)、[清晰化改写](08-办公文档/plain-language-rewrite/SKILL.md)、[明日方舟封面字标](09-设计与创意/arknights-cover-type/SKILL.md)、[双语歌词字幕](09-设计与创意/cover-mv-subtitles/SKILL.md)、[角色 MV 导演](09-设计与创意/jian-character-mv-director/SKILL.md)、[音乐 MV 全流程](09-设计与创意/music-mv/SKILL.md)、[网页字体子集化](10-网站与部署/网页字体子集化/SKILL.md)、[agent 存储清理](11-开发辅助/agent-storage-cleanup/SKILL.md)、capsule-cinema、rea-video 两个技能（均为本地镜像，未随仓库发布）。用途说明按各自 `SKILL.md` 摘要补写，标为「补登记（摘要）」，未逐项复核；这些目录内没有 `_来源.md`，上游来源待补。

新增（2026-12-07，本库自写）：[逐轮加固流水线](00-通用技能/逐轮加固流水线/SKILL.md)（`round-based-hardening`）。从两个 Qoder 参赛项目（舞弊事务所 63 轮、反诈语音对抗 24 轮）的实战记录里提炼：每轮先冻结判据、划可改/禁改面，再用变异验红（`KNIVES/BAD`）、控制刀、断言数台账证明「该抓的抓住了、别处没动」。附判据冻结、禁改面清单、变异验红三份模板。与 prove-it（单次交付证据）、增量验证（单次改动范围）互补：增量验证选范围 → 本技能做门禁 → prove-it 交差。证据存档在 `D:\workspace\_归档\qoder-2026\`（复盘 + 两个项目的 QA 脚本）。

新增（2026-12-06，安装 video-shotcraft）：[产品宣传片制作](09-设计与创意/video-shotcraft/SKILL.md)（`video-shotcraft`，Apache-2.0）整包收录——1227 个文件 / 52.7 MB，含 124 张镜头配方卡、150 个动效样片、Ink Press 模板工程、动效工作台、Freesound 选音工具与剪映导出说明。逐文件哈希与上游 `main@4f563b92` 一致，已跑 `kb.ps1 index`。首次真跑需 Node + Remotion、ffmpeg 与无头浏览器；本次只落盘、未执行 `npm install`、未渲染验证，细节见其 `_来源.md`。

新增（2026-10-28）：[角色精灵生成](01-图片与游戏素材/角色精灵生成/SKILL.md) 与 [成套美术素材生成](01-图片与游戏素材/成套美术素材生成/SKILL.md)，保留上游原文、完整脚本／参考和许可证；仅收录资料库，未全局启用。另收 [AI看视频](00-通用技能/AI看视频/SKILL.md)，通过关键帧与转录理解本地或网络视频。

新增（2026-10-29）：[PV角色替换](09-设计与创意/PV角色替换/SKILL.md)，用于保留原片画风、分镜和动作的动漫 PV 角色替换，含 H3 连续接片、接缝修复、审阅脚本和 MIT 许可证。

新增（2026-10-31）：[去网页AI味](09-设计与创意/去网页AI味/SKILL.md)，按截图清单给现有界面做减法，覆盖渐变、卡片、字号、圆角、图标、文案与动画；已安装到 Codex 用户级目录。

扩写（2026-10-30）：[前端视觉打磨](09-设计与创意/前端视觉打磨/SKILL.md) 增补审美方向、色彩与字体、布局与组件状态、网上资源索引四份参考，并修正上游遗留的脚本固定路径；技能数量不变。

新增（2026-10-30）：[代码动画风格提示词](09-设计与创意/代码动画风格提示词/SKILL.md)，341 种代码动画风格提示词与 193 张参考静帧，附检索脚本、离线挑选器和 MP4 渲染脚本；上游 563 个文件 MD5 一致，本机检索链路已跑通，渲染依赖未安装。收录到资料库，未全局启用；上方历史统计未含此项。

## 这是什么

新增（2026-10-29，DSH 与 PPT 整理）：[GitHub 发布前审计](11-开发辅助/GitHub发布前审计/SKILL.md)、[前端视觉打磨](09-设计与创意/前端视觉打磨/SKILL.md)、[按任务选择技能](00-通用技能/按任务选择技能/SKILL.md)，以及 [PPT 原生生成与改稿](08-办公文档/PPT原生生成与改稿/SKILL.md)。前三项来自用户提供的压缩包，保留原稿并适配入口；PPT 项收录官方技能包并附同类方案比较。均为本库收录，未全局启用；上方历史统计未含本批四项。

新增（2026-10-29，项目交接）：[项目计划交接](00-通用技能/项目计划交接/SKILL.md)，包含交出、接收、更新与只读检查，附桌宠交接案例。收录到资料库，未全局启用；上方历史统计未含此项。

新增（2026-10-29，记忆与感知研究）：[记忆系统设计](00-通用技能/记忆系统设计/SKILL.md)、[论点权重编辑](00-通用技能/论点权重编辑/SKILL.md)、[陪伴 AI 记忆与感知](03-桌面应用与桌宠/陪伴AI记忆与感知/SKILL.md)。本批收录到资料库，未全局启用；DSH 音乐与陪看项目为源码研究和接入指引，已有 [AI看视频](00-通用技能/AI看视频/SKILL.md) 继续复用。上方历史统计未含本批三项。

新增（2026-10-29，离线单文件工具）：[离线单文件工具对标迭代](04-本地网页工具交付/离线单文件工具对标迭代/SKILL.md)，沉淀 `D:\workspace\PDF分页` 49 轮对标制作的完整方法：对标选型、差距表、单轮四段、独立裁判反查、单文件构建、收敛判据与收尾交接，附汇总脚本。收录到资料库，未全局启用；上方历史统计未含此项。

新增（2026-10-29，审计对账工具）：[审计对账工具制作闭环](04-本地网页工具交付/审计对账工具制作闭环/SKILL.md)，沉淀 `D:\workspace\审计双边对账工具` 18 轮制作的方法：口径红线矩阵与提示型功能的只读契约、六层证据栈（golden 快照／vm 断言／条数闸门／真窗口／真实语料／包体往返）、差距表与收敛判据、交接稿与白名单发布。收录到资料库，未全局启用；上方历史统计未含此项。

这里把本机 Qoder、WorkBuddy、Codex 上**自建、实际用过、以及已安装并启用**的技能各复制了一份，
按「做什么用」重命名成中文文件夹。原件仍在各工具的目录里，本库只做汇总、浏览和备份，**不是安装目录**。

## 怎么用

优先从 [00-通用技能](00-通用技能/README.md) 找跨项目能力；文件数量与额度关系也在该页说明。

1. 先看下面的分类，或直接打开 [`技能总表.csv`](技能总表.csv) 用 Excel 筛选。
2. 在 Qoder / WorkBuddy / Codex / Codex CLI 里直接说需求，对应技能通常会自动触发；
   也可以明确说「用 xxx 技能」，或把本库里对应文件夹的路径发给 agent，让它照 SKILL.md 执行。
3. 每个文件夹里的 `_来源.md` 写了原始 skill 名、来源工具、原件路径和适用场景。

## 收录范围

- Qoder 用户自建技能 23 个，WorkBuddy 用户自建技能（去重后新增 1 个），Codex 自建/安装 2 个。
- 三个工具里**实际有使用记录**的内置/插件技能（如设计路由、Miora、腾讯文档、Sites、协作、代码审查）。
- 已安装并启用的 Codex 办公插件（Word/PDF/Excel/PPT/模板/可视化）。
- Codex 的 browser / chrome / computer-use 插件与 Qoder 同类技能重复，未重复拷贝，用「浏览器自动化」「电脑操作」两个目录即可。
- **未收录**：各工具市场里尚未安装的数千个连接器与插件（`connectors-marketplace`、Codex marketplace 缓存等），
  避免把几万个市场条目混进来；需要时用「查找扩展」技能按需安装。

## 分类导航

| 分类 | 数量 | 主要用途 |
|---|---|---|
| [00-通用技能](#00-通用技能) | 23 | 证据验收、逐轮加固、代码审查、模块验证、技能管理、追问与交接、视频理解、浏览器与图表 |
| [01-图片与游戏素材](#01-图片与游戏素材) | 7 | 去水印、成套背景、图标切分、透明底、AI 出图 |
| [02-微信小程序](#02-微信小程序) | 4 | 资源瘦身、隐私线索、静默失败、项目勘察 |
| [03-桌面应用与桌宠](#03-桌面应用与桌宠) | 5 | 桌宠形象、Electron 最小版/质检/环境搭建、陪伴记忆 |
| [04-本地网页工具交付](#04-本地网页工具交付) | 6 | 双击即用骨架、夹具回归、打包回归、内置浏览器验收、离线对标与对账工具 |
| [05-Windows桌面工具](#05-Windows桌面工具) | 2 | tkinter 成品化、无头端到端测试 |
| [06-翻译与双语文档](#06-翻译与双语文档) | 4 | 免费翻译通道、离线 MT、语言路由、双语排版 |
| [07-游戏开发](#07-游戏开发) | 1 | 从设计到发布/运营的游戏全流程 |
| [08-办公文档](#08-办公文档) | 12 | 本地 Office 路由/编辑、Word、Excel、PPT、PDF、模板 |
| [09-设计与创意](#09-设计与创意) | 18 | 设计分派、Miora 创作、交互式画布、PV 角色替换、界面去 AI 味、Hallmark/Taste/Impeccable、产品宣传片 |
| [10-网站与部署](#10-网站与部署) | 6 | 建站、上线、站点管理、站点 AI 助手、SEO 审计 |
| [11-开发辅助](#11-开发辅助) | 8 | Qoder 技能编辑排错、电脑操作、OpenAI 文档、发布前审计、安全审计、技术选型、项目大扫除 |
| [12-平台集成](#12-平台集成) | 9 | 企业微信、Qoder 协作/帮助/QMind/RepoWiki、扩展、桌宠、Token 统计 |
| [13-外部开源资源](13-外部开源资源/README.md) | 1 | external-project-toolkit 一项，加 34 项外部资源使用卡与本地选择入口；capsule-cinema、rea-video 为本地镜像，未随仓库发布 |

## 详细清单

### 00-通用技能

见 [通用技能导航](00-通用技能/README.md)，按当前任务选用。

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **JS单文件拆模块验证** | `js-module-split-verification` | WorkBuddy · 自建 | — | 在 JavaScript 单文件拆模块或拆分后排查跨模块漏引时，验证接口、依赖和实际行为。适用于 ReferenceError、ESM/CommonJS 不匹配及拆分后的回归，不用于无关架构重写。 |
| **浏览器自动化** | `agent-browser` | WorkBuddy · 插件 | WorkBuddy 1 次（2026-09-25） | 需要打开网页、截图、提取内容、点击填表或跑网页流程时（vercel-labs/agent-browser CLI）。 |
| **技能创建** | `skill-creator` | Qoder · 内置 | Qoder 17 次（最近 2026-10-21） | 创建或更新可复用的 Agent Skill，明确触发场景、执行步骤、资源和验收方式。用于把已验证的方法固化为技能，或修复已有技能的说明、路径与脚本。 |
| **技能安装** | `skill-installer` | Codex · 内置 | — | 从市场安装 skill/插件，或离线安装 .zip/.skill 包时。 |
| **AI看视频** | `watch` | GitHub · bradautomates | — | 需要让 agent 通过带时间戳的关键帧和字幕/语音转录理解本地视频或网络视频时。支持 Gemini 整段视频理解或本地视觉证据流程；运行前核对 FFmpeg、yt-dlp、引擎与隐私设置。 |
| **代码审查** | `review-agent` | Codex · 内置 | Codex 多次（2026-10-13 至 10-20） | 对代码改动做结构化审查并给出聚焦修复建议时（Codex Guardian review）。 |
| **可视化图表** | `visualize` | Codex · 内置 | — | 需要把代码、数据或流程画成图表/交互图时。 |
| **证明式验收（prove-it）** | `prove-it` | GitHub · nagi-studio | — | 让 agent 拿证据交差，而不是只说一句「做好了」。三种时候用：agent 准备交差时；用户为同一件事第二次纠正 agent（又错了、说过多少遍、怎么让它别再犯）；要写测试、或者清理没用的测试时。prove it、stop repeating this mistake、clean up useless tests。 |
| **需求追问（grill-me）** | `grill-me` | GitHub · mattpocock | — | A relentless interview to sharpen a plan or design. |
| **需求追问执行依赖（grilling）** | `grilling` | GitHub · mattpocock | — | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. |
| **追问拷打（grill）** | `grill` | GitHub · nagi-studio | — | 中文分轮追问计划或想法，5 档强度（浅问／常规／细问／深挖／拷打），问到「剩余未知不再影响下一步」就停，可选留决策记录。与库里英文 grill-me／grilling 同源不同版，别同时装到同一宿主。 |
| **上下文压缩与交接** | `context-compression` | GitHub · muratcankoylan | — | This skill should be used when long-running agent sessions need context compression, structured summarization, compaction, token-per-task optimization, or durable handoff summaries that preserve decisions, files, risks, and next actions. |

### 01-图片与游戏素材

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **去AI图片水印** | `ai-image-watermark-removal` | Qoder · 自建 | Qoder 1 次（2026-10-21）；WorkBuddy 5 次（最近 2026-10-25） | 在用户明确要求清理图片、扫描页或视频上的水印与遮挡时，选择保留主体和纹理的处理方式并验证结果。不用于普通出图任务中的自动裁水印或未经请求的素材修改。 |
| **成套游戏背景图生成** | `game-bg-series-generation` | Qoder · 自建 | WorkBuddy 2 次（最近 2026-10-04） | 基于同系列已定稿参考图生成构图一致的游戏背景变体，用于季节、天气或时段成套素材。数量、目录和生成参数按当前项目确定，不默认扩展为固定十六张。 |
| **图标素材表改水彩并抠透明底** | `game-icon-sheet-cutout` | Qoder · 自建 | WorkBuddy 2 次（最近 2026-10-04） | 依据参考素材表重绘统一风格的图标集，并拆分交付透明图标。用于需要重新生成图案的任务；只去除现有图片背景时使用 watercolor-icon-cutout。 |
| **水彩白底图标抠透明底** | `watercolor-icon-cutout` | Qoder · 自建 | Qoder 1 次（2026-10-23） | 从已有白底或近白底的水彩图标中分离背景、拆分单图并验证透明边缘。用于保留现有图案的抠图与交付；需要重绘整套素材时使用图标集生成技能。 |
| **AI图像生成与编辑** | `imagegen` | Codex · 内置（Qoder 同款） | Qoder 1 次（2026-10-22） | 需要生成或编辑位图（照片、插画、纹理、mockup），或要写图生图/局部修改提示词时。 |

| **[角色精灵生成](01-图片与游戏素材/角色精灵生成/SKILL.md)** | `character-sprite-maker` | GitHub | — | 根据固定角色参考制作一致的动作精灵、动画条和素材包，保留原图并验证比例与透明边缘。 |
| **[成套美术素材生成](01-图片与游戏素材/成套美术素材生成/SKILL.md)** | `assetelier` | GitHub | — | 规划、生成和管理成套位图素材，维护角色参考依赖、清单、透明通道及视觉验收。 |

### 02-微信小程序

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **小程序资源瘦身** | `wechat-miniprogram-asset-audit` | Qoder · 自建 | WorkBuddy 1 次（2026-10-17） | 在小程序资源体积检查失败或明确要求清理资源时，统计包内资产、核对静态与动态引用并提出可恢复的迁移方案。大小阈值以当前开发者工具为准，不仅凭扫描零引用删除文件。 |
| **小程序隐私合规审计** | `wechat-miniprogram-privacy-audit` | Qoder · 自建 | — | 扫描微信小程序可能涉及隐私的接口、组件、声明与失败处理，形成带代码位置的待核对清单。用于提审前自查或隐私调用失败排查；静态扫描不等于当前平台规则核验或合规结论。 |
| **小程序静默失败排查** | `wechat-miniprogram-silent-failure` | Qoder · 自建 | — | 排查小程序点击无反馈、loading 不结束、列表不刷新及异步交互异常。根据运行证据检查状态、事件、超时与错误反馈，不将某次平台差异或延时补丁当作通用修复。 |
| **小程序项目勘察与上线清单** | `wechat-miniapp-engineering-skill` | Codex · 自建/安装 | Codex 1 次（2026-10-18） | 在 Codex 里快速摸清小程序页面/组件/云函数/数据集合，出上线或 CloudBase 发布清单，做安全快扫时。 |

### 03-桌面应用与桌宠

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **桌宠角色外形设计** | `desktop-pet-character-design` | Qoder · 自建 | Qoder 1 次（2026-10-21） | 为桌宠或吉祥物设计角色外形、概念图和可实现的视觉规范。用于新角色或明确要求调整外观的任务；用户先做行为原型时不强制等待视觉定稿。 |
| **Electron桌宠最小可运行版** | `electron-desktop-pet-mvp` | Qoder · 自建 | — | 从零做 Windows 透明置顶桌宠/小组件，含点击穿透、主进程拖拽持久化与截图自检。 |
| **Electron网页预览截图质检** | `electron-web-preview-qa` | Qoder · 自建 | Qoder 3 次（最近 2026-10-24） | 内置预览/截图不可用（viewport 0×0、截图空白）时，用本机 Electron 做截图、布局度量与交互质检。 |
| **Electron-Windows环境搭建** | `electron-windows-bootstrap` | Qoder · 自建 | — | 诊断 Windows Electron 项目的 Node/npm、二进制下载与窗口启动问题。优先复用项目兼容的版本和运行时，只有缺失时才准备便携环境；不负责生产安装包与签名。 |

### 04-本地网页工具交付

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **本地网页工具双击交付骨架** | `windows-local-web-tool-delivery` | Qoder · 自建 | — | 在用户要求 Windows 双击运行且需要本地后端时，建立回环地址服务、单实例入口和可验收交付包。纯静态工具不强制增加 Python 服务，端口与认证按实际接口设计。 |
| **离线网页工具夹具回归** | `offline-web-tool-fixture-regression` | Qoder · 自建 | — | 用合成文件验证本地网页工具的导入、计算和导出内容。适合已有可用测试入口或明确要求免选择器的任务；逻辑测试与真实上传下载分开报告，不强制改造应用暴露内部状态。 |
| **离线网页工具打包回归** | `win-offline-web-tool-regression-package` | Qoder · 自建 | — | 回归并重新打包 Windows 离线网页工具，核对中文路径、实际导出与 ZIP 条目内容。复用当前可用的测试和运行环境，只清理由本次启动的进程，明确未验证的交互。 |
| **Qoder内置浏览器UI验收** | `qoder-inapp-browser-ui-qa` | Qoder · 自建 | Qoder 1 次（2026-10-25） | Qoder 内置浏览器没有可视 surface（截图/点击报不可用）时，用 snapshot + evaluate_script 做端到端断言。 |
| **离线单文件工具对标迭代** | `offline-single-file-benchmark-loop` | 本地自建 | `D:\workspace\PDF分页` 49 轮 | 以对标驱动开发并收尾离线单文件网页工具：选对标、列差距表、按轮次交付、独立裁判反查、单文件构建与交接。用于功能要追平商业工具且数字必须可复现的本地工具项目；需要后端常驻的服务型工具不适用。 |
| **审计对账工具制作闭环** | `audit-recon-tool-production` | 本地自建 | `D:\workspace\审计双边对账工具` 18 轮 | 维护「金额必须可复现、用户不懂技术」的本地工具：先立口径红线（提示不许改金额），按对标→差距表→核许可证借语义→落地→复测→汇报跑轮次，用六层证据栈与交接稿防止口径漂移。用于审计/对账/记账类工具的新建、续改、发布与交接；允许联网取数的产品不适用。 |

### 05-Windows桌面工具

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **Tkinter桌面工具成品化** | `windows-tkinter-desktop-tool` | Qoder · 自建 | — | 将 Windows Tkinter 工具完善为可交付应用，处理 DPI、线程通信、可选拖放与启动反馈。沿用现有界面和分发约定，不因使用本技能强制增加依赖或重绘全部控件。 |
| **Tkinter无头端到端测试** | `tkinter-gui-headless-e2e-qa` | Qoder · 自建 | Qoder 1 次（2026-10-21） | 通过应用入口与控件级驱动验证 Windows Tkinter 工具的关键流程，检查输出、日志和窗口状态。真实 GUI 验收需要可用桌面会话，不把隐藏窗口或逻辑测试称为完全无显示环境运行。 |

### 06-翻译与双语文档

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **免API免费翻译通道** | `free-bing-translation-pipeline` | Qoder · 自建 | Qoder 1 次（2026-10-22） | 排查或维护已有的免 Key 在线翻译链路，检查分片、缓存、降级与返回完整性。包含历史非官方接口经验，运行前确认可用性与文本外发范围；不承诺持续免费或稳定，也不用于离线保密模式。 |
| **CTranslate2离线翻译集成** | `ctranslate2-offline-mt-integration` | Qoder · 自建 | Qoder 1 次（2026-10-21） | 在 Windows 接 CTranslate2 + SentencePiece 离线模型：CJK 路径、</s>、int8 批解码、退化检测、零联网证明。 |
| **离线翻译语言路由调优** | `offline-mt-language-routing-tuning` | Qoder · 自建 | — | 多模型离线翻译分流失效（短英文标题被误判成待翻译等），需要逐段取证并调阈值时。 |
| **中英对照Word-PDF排版** | `bilingual-word-pdf-layout` | Qoder · 自建 | — | 生成或改进中英对照 Word/PDF 的段落配对、版式和导出，按文字版与扫描版选择流程。保留原件并逐页检查，不依赖历史翻译项目路径或把单一字号阈值套用所有文档。 |

### 07-游戏开发

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **游戏全流程制作工作流** | `gamestudio（codex-gamestudio-skill）` | Codex · 自建/安装 | Codex 多次（2026-10-04 至 10-05，Godot 农场游戏） | 用 Codex 从设计、原型、实现、调试、平衡到发布/运营做游戏（Godot/Unity/Phaser/WebGL），带阶段门禁与交接文件。 |

### 08-办公文档

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **本地Office文件路由** | `tencent-docs-routing` | WorkBuddy · 内置 | WorkBuddy 5 次（最近 2026-10-16） | 为 WorkBuddy/Tencent editor_sdk 环境中的本地 Office 文件选择编辑或生成入口。仅在该宿主集成可用且任务要求 Office 文件时使用，不抢占普通文本回答或其他宿主的文档技能。 |
| **本地Office实时编辑** | `tencent-local-office-edit` | WorkBuddy · 内置 | WorkBuddy 4 次（最近 2026-10-16） | 在已连接 WorkBuddy/Tencent editor_sdk 的环境中实时读写本地 Office/WPS 文件。复用真实 file_id 并按 schema 操作；不适用于缺少该服务的宿主，也不默认上传文件。 |
| **Word文档生成与排版** | `tencent-docx` | WorkBuddy · 内置 | WorkBuddy 1 次（2026-09-25） | 在 Tencent/WorkBuddy 文档编排依赖可用时创作或整体美化 Word 文档。仅修改局部文字、格式或空白文件时使用当前可用的直接编辑入口，不要求完整创作流水线。 |
| **表格生成与处理** | `workbuddy-sheet-generation` | WorkBuddy · 内置 | WorkBuddy 1 次（2026-10-01） | 按 WorkBuddy 表格生成流程创建独立的新 XLSX，可从已有资料提取内容作为参考。不用于原地改表；运行脚本、预览与标签要求均需匹配当前宿主环境。 |
| **PPT演示文稿生成** | `workbuddy-pptx` | WorkBuddy · 内置 | — | 在 WorkBuddy 演示文稿依赖可用时生成、理解或编辑 PPTX。按本目录任务路由读取对应说明；其他宿主优先使用其当前原生演示文稿能力。 |
| **PDF阅读与处理** | `pdf` | Codex · 内置 | — | 读取、总结、检索 PDF，或创建/编辑 PDF 文件时。 |
| **文档模板创建** | `template-creator` | Codex · 内置 | — | 需要可复用的文档模板骨架（docx/xlsx/pptx）时。 |

### 09-设计与创意

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **设计任务分派** | `design-router` | WorkBuddy · 内置 | WorkBuddy 2 次（最近 2026-10-25） | 设计需求还没确定交付物类型时，先分派到可编辑画布（Ardot）或 AI 图像/视频（Miora）。 |
| **Miora创意核心** | `miora-creative-core` | WorkBuddy · 内置 | WorkBuddy 1 次（2026-09-30） | 在 Miora 媒体生成工具和匹配领域技能实际可用时，处理参数、费用范围和产物交付。仅用于选择 Miora 的图像或视频任务，不抢占其他宿主的图像生成与可视化能力。 |
| **Miora图像生成** | `miora-image-generation` | WorkBuddy · 内置 | WorkBuddy 1 次（2026-09-30） | 在 Miora 图像工具可用时选择参考图、比例、数量与系列一致性策略，用于静态图片生成或编辑。缺少工具时不假装执行，不把所有图片请求都路由到 Miora。 |
| **交互式可视化画布** | `canvas` | Qoder · 内置 | — | 要在对话里或独立 Canvas 里做交互式可视化、仪表盘、报告或可编辑视觉产物时。 |
| **PV角色替换** | `codex-pv-character-replacement` | GitHub · CXP-2024 | — | 保留原片画风、分镜和动作，完成动漫 PV 角色替换、H3 连续接片、接缝修复和成片核验时。需要图像生成能力与兼容的 H3 后端。 |
| **去网页AI味** | `de-slop` | GitHub · nagi-studio | — | 页面已有雏形但看起来像 AI 生成，或准备交差前需要按截图逐条做减法时。先读 `DESIGN.md`，只删和改，改完附前后对比截图。 |
| **产品宣传片制作（video-shotcraft）** | `video-shotcraft` | GitHub · Vincentwei1021 | — | 用真实页面截图＋Remotion 代码动画做电影感产品片：抓页面、按 124 张镜头卡排分镜、卡点剪辑与声音设计、逐帧验收导出 MP4，可导出剪映工程。不是视频生成模型；需 Node/Remotion/ffmpeg。 |

### 10-网站与部署

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **网站搭建** | `sites-building` | Qoder · 内置 | Qoder 1 次（2026-10-21） | 要新建或修改一个完整网站（含后端能力）时。 |
| **网站部署上线** | `sites-hosting` | Qoder · 内置 | Qoder 2 次（2026-10-21） | 把本地站点部署上线、查看预览与发布状态时。 |
| **网站管理** | `sites-management` | Qoder · 内置 | — | 管理已有站点的访问/共享、域名、数据库、存储与函数诊断时。 |
| **站点接入AI助手** | `sites-build-agent-app` | Qoder · 内置 | — | 给 Qoder Site 加云 Agent、持久聊天、Agent 执行与实时语音时。 |

### 11-开发辅助

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **Qoder技能落盘闸门** | `qoder-skill-authoring-gate` | Qoder · 自建 | — | 在 Qoder 技能编辑会话出现 SKILL_CONFIRMATION_REQUIRED、SKILL_PATH_CHANGED 或 SKILL_TARGET_MISMATCH 时定位阻塞并保留可恢复草稿。仅用于实际出现的宿主错误，不适用于普通技能编辑。 |
| **电脑操作** | `computer-use` | Qoder · 内置 | — | 通过 Qoder 宿主提供的 Node REPL 和 @qoder-space/computer-use SDK 控制 Windows 界面。仅用于该运行时实际可用的环境；其他宿主使用其当前电脑操作入口。 |
| **OpenAI文档查询** | `openai-docs` | Codex · 内置 | — | 查 OpenAI / Codex 官方文档、API 与用法时。 |
| **技术选型比较** | `architect` | GitHub · nagi-studio | — | 需求清楚后比两三套技术方案，按「用户自己管得过来」排序，每套写清要自管的密钥与权限，结论落到 `docs/decisions-*.md`。 |
| **项目大扫除** | `tidy` | GitHub · nagi-studio | — | agent 越用越笨、改东忘西时只做减法：规矩收成一处、清死代码与废话注释、装 5,000 token 文件大小钩子、AGENTS.md 压到 100 行、关掉用不上的工具。 |

### 12-平台集成

| 用途命名 | 原始 skill | 来源 | 使用记录 | 什么时候用 |
|---|---|---|---|---|
| **企业微信全能套件** | `wecom-unified` | Qoder · 插件 | — | 在已连接企业微信环境中处理用户明确指定的企微联系人、在线文档、表格、微盘、邮件、日程与会议，或读取对应官方链接。不将普通本地文件、报告或办公任务默认上传为企微产物。 |
| **Qoder协作** | `collaboration` | Qoder · 内置 | — | 查询/管理 Qoder 项目、Issue、Discussion、成员或 Agent 访问时。 |
| **Qoder帮助与设置** | `qoder-helper` | Qoder · 内置 | — | 问 Qoder 功能怎么用、改 App 设置、找入口/日志、看版本更新时。 |
| **QMind知识库检索** | `qmind` | Qoder · 内置 | — | 在 QMind 知识库检索证据、浏览 Notebook/Source、导入文件或链接、整理目录时。 |
| **RepoWiki知识规划** | `knowledge-plan` | Qoder · 内置 | — | 生成知识库前写 wiki_plan.yaml，约束页面白名单、模板与模块划分时。 |
| **RepoWiki知识编辑** | `knowledge-edit` | Qoder · 内置 | — | 修改已生成的 Repo Wiki 页面或知识卡、补架构卡、调整模块依赖时。 |
| **查找扩展** | `find-extensions` | Qoder · 内置 | — | 要搜索、比较、推荐或安装 Qoder Skill、MCP 连接器、插件时。 |
| **安装桌面宠物** | `petdex-pets` | Qoder · 内置 | — | 想发现、推荐、安装或更换第三方桌面宠物（Petdex）时。 |
| **WorkBuddy Token用量统计** | `workbuddy-token-usage` | Qoder · 自建 | WorkBuddy 4 次（最近 2026-10-18） | 读取本机 WorkBuddy JSONL 日志统计已记录的 token 字段及分会话用量。仅用于明确的 WorkBuddy 日志统计，不用于推断其他产品额度、当前账单或平台剩余额度。 |

## 维护说明

- 原件更新后，本库不会自动同步；整理版已有本地修订，重新同步前先比较差异，避免覆盖修复。
- 本库修改不会自动影响已安装原件；可把本库具体 SKILL.md 的路径发给 agent，按整理版执行。
- 安装到工具时采用 `_来源.md` 记录的原始技能名，并复核目标宿主、配套资源及跨技能引用。网站等组合技能的相对链接按本库中文目录布局修复，改名或单独安装前需要重映射依赖。
- 新增自建技能时，建议在对应分类下建中文用途文件夹，并补一份 `_来源.md`。

## 许可

本仓库以 [MIT](LICENSE) 发布；收录的第三方技能保留各自许可证，见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
