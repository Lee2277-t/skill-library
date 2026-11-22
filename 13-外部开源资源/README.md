# 外部开源资源：按实用性选择与调用

核对日期：第一至三批 2026-10-26，第四批 2026-11-02。前两批去重收录 20 项，第三批按实用工具开发需求检索新增 12 项，第四批按用户给的十项榜单核对新增 2 项，累计 **34 个独立仓库**。REA 在前两批重复一次，保留一张使用卡。

优先阅读：[实用工具开发选用指南](实用工具开发选用指南.md)。热门备用及当日数据另见 [热门技能观察](热门技能观察-2026-10-26.md)，热度与实用等级分别判断。

本目录包含中文使用卡、来源链接和一个本地调用入口；**本目录内未下载完整上游代码、未安装上游技能或服务、未运行上游项目**。接入命令根据当日上游 README 整理，实际使用前应复核版本。没有把工具项目伪装成可直接执行的 Skill。第四批另有 8 项经核对确实是可直接调用的技能包，已整包收录进本库的分类目录（见下表），本目录只为剩余 2 项非技能形态的项目建档。

## 如何使用

在后续项目中，把以下文字发给 agent，并补充任务：

```text
请读取 D:\workspace\skill\13-外部开源资源\external-project-toolkit\SKILL.md，
结合当前项目，从这批资源中选择最合适的一项。我的任务是：……
先检查是否已安装、是否有本地可用入口，再根据使用卡开展工作。
```

这是显式路径调用，不依赖全局安装。若要自动发现，可在以后将整个 `external-project-toolkit` 文件夹复制到目标工具的技能目录；必须保留 `references`。该入口负责选择与接入，实际能力仍依赖上游资源。聊天中的 `$external-project-toolkit` 只有在宿主已发现该技能后才有效。

## 分级依据

等级是针对本库已有的小程序、桌面工具、网页、办公和设计用途的编辑判断，不是项目质量或性能排名。综合考虑使用频率、覆盖面、接入成本、现有能力重复度。专项项目中，B/C 档也可能成为首选。

| 档位 | 资源与使用卡 | 本质 | 最适合的任务 | 接入成本 |
|---|---|---|---|---|
| A 优先复用 | [02 mattpocock/skills](external-project-toolkit/references/A-优先复用/02-skills.md) | 工程 Skill 合集 | 需求规格、排错、测试 | 低至中 |
| A 优先复用 | [03 diagram-design](external-project-toolkit/references/A-优先复用/03-diagram-design.md) | 图表 Skill | 架构图、流程图、品牌图解 | 低 |
| A 优先复用 | [07 knowledge-work-plugins](external-project-toolkit/references/A-优先复用/07-knowledge-work-plugins.md) | 岗位插件合集 | 产品需求、运营、数据工作 | 中，连接器另配 |
| A 优先复用 | [第二批02 claude-plugins-official](external-project-toolkit/references/A-优先复用/B2-02-claude-plugins-official.md) | Claude 插件目录 | 查找现成工程插件 | 发现低，接入按插件 |
| A 优先复用 | [第二批07 cursor/plugins](external-project-toolkit/references/A-优先复用/B2-07-cursor-plugins.md) | Cursor 插件目录及规范 | 插件发现、工程流程参考 | 发现低，跨宿主适配另计 |
| B 专项按需 | [01 REA](external-project-toolkit/references/B-专项按需/01-rea.md) | MCP＋分析工具＋流程 | Electron、应用行为分析 | 中至高 |
| B 专项按需 | [04 OpenMontage](external-project-toolkit/references/B-专项按需/04-openmontage.md) | 视频制作系统 | 宣传片、解说、素材剪辑 | 高 |
| B 专项按需 | [05 claude-mem](external-project-toolkit/references/B-专项按需/05-claude-mem.md) | 跨会话记忆插件与运行时 | 长期项目决策回溯 | 中 |
| B 专项按需 | [09 text-to-cad](external-project-toolkit/references/B-专项按需/09-text-to-cad.md) | CAD 插件＋Skill＋运行时 | 参数化零件、3D 打印模型 | 中至高 |
| B 专项按需 | [第二批04 android/skills](external-project-toolkit/references/B-专项按需/B2-04-android-skills.md) | Android 专项 Skills | Android 原生工程任务 | 中，需构建环境 |
| B 专项按需 | [第二批05 OpenCode](external-project-toolkit/references/B-专项按需/B2-05-opencode.md) | 独立编码客户端 | 替代客户端、模型接入 | 中 |
| B 专项按需 | [第二批06 Orca](external-project-toolkit/references/B-专项按需/B2-06-orca.md) | 多 agent 桌面工作台 | 多客户端任务及 worktree 管理 | 中 |
| B 专项按需 | [第二批08 ai-memory](external-project-toolkit/references/B-专项按需/B2-08-ai-memory.md) | 跨工具记忆服务 | 跨客户端项目交接 | 中至高，原生 Windows 实验 |
| B 专项按需 | [第二批09 CLI-Anything](external-project-toolkit/references/B-专项按需/B2-09-cli-anything.md) | CLI 生成与分发工具 | 软件批处理、命令接口 | 中至高 |
| B 专项按需 | [第二批10 ComfyUI](external-project-toolkit/references/B-专项按需/B2-10-comfyui.md) | 节点式生成平台 | 游戏素材与批量生成 | 中至高，需模型硬件 |
| B 专项按需 | [第二批11 VoiceStudio](external-project-toolkit/references/B-专项按需/B2-11-voicestudio.md) | 语音工作台及 API/MCP | 中文配音、转写、有声内容 | 中至高，需语音模型 |
| C 条件成熟再用 | [08 AirLLM](external-project-toolkit/references/C-条件成熟再用/08-airllm.md) | Python 模型推理库 | 显存受限的本地模型实验 | 高，需测硬件 |
| C 条件成熟再用 | [10 OpenSRE](external-project-toolkit/references/C-条件成熟再用/10-opensre.md) | AI SRE 框架 | 线上故障和可观测性分析 | 高，需运行环境 |
| C 条件成熟再用 | [06 free-claude-code](external-project-toolkit/references/C-条件成熟再用/06-free-claude-code.md) | 模型接入与代理工具 | 多供应商模型接入 | 中至高 |
| C 条件成熟再用 | [第二批03 Ruflo](external-project-toolkit/references/C-条件成熟再用/B2-03-ruflo.md) | 多 agent 编排框架 | 大型任务编排与共享状态 | 高 |

第三批新增项：

| 档位 | 资源与使用卡 | 本质 | 最适合的任务 | 接入成本 |
|---|---|---|---|---|
| A 优先复用 | [第三批01 playwright-cli](external-project-toolkit/references/A-优先复用/B3-01-playwright-cli.md) | CLI及配套Skills | 本地网页工具端到端验收 | 中 |
| A 优先复用 | [第三批02 anthropics-skills](external-project-toolkit/references/A-优先复用/B3-02-anthropics-skills.md) | Agent Skills合集 | 本地网页测试与MCP开发及界面设计 | 低至中 |
| A 优先复用 | [第三批03 vercel-agent-skills](external-project-toolkit/references/A-优先复用/B3-03-vercel-agent-skills.md) | Agent Skills合集 | React工具性能及表单可访问性 | 低 |
| A 优先复用 | [第三批04 impeccable](external-project-toolkit/references/A-优先复用/B3-04-impeccable.md) | 设计Skill及CLI | 界面层级与错误状态及使用体验 | 低至中 |
| A 优先复用 | [第三批05 planning-with-files](external-project-toolkit/references/A-优先复用/B3-05-planning-with-files.md) | 规划Skill及可选hooks | 多步骤工具项目与跨会话交接 | 低至中 |
| A 优先复用 | [第三批06 find-skills](external-project-toolkit/references/A-优先复用/B3-06-find-skills.md) | 技能管理CLI及find-skills | 后续按具体缺口寻找技能 | 低 |
| B 专项按需 | [第三批07 superpowers](external-project-toolkit/references/B-专项按需/B3-07-superpowers.md) | 工程Skill框架 | 复杂功能的规格排错与完成验证 | 中 |
| B 专项按需 | [第三批08 agent-browser](external-project-toolkit/references/B-专项按需/B3-08-agent-browser.md) | 浏览器CLI及Skill | 自动填表与页面操作及探索验收 | 中 |
| B 专项按需 | [第三批09 n8n-skills](external-project-toolkit/references/B-专项按需/B3-09-n8n-skills.md) | n8n专项Skills及插件 | 文件接口与定时工作流 | 中至高 |
| B 专项按需 | [第三批10 trailofbits-skills](external-project-toolkit/references/B-专项按需/B3-10-trailofbits-skills.md) | 安全研究与审查插件合集 | 处理外部输入或系统命令的工具审查 | 中至高 |
| B 专项按需 | [第三批11 remotion-skills](external-project-toolkit/references/B-专项按需/B3-11-remotion-skills.md) | Remotion专项Skills | React视频与工具演示片 | 中 |
| B 专项按需 | [第三批12 hyperframes](external-project-toolkit/references/B-专项按需/B3-12-hyperframes.md) | 视频CLI及配套Skills | HTML动画到视频及产品短片 | 中 |

完整可筛选信息见 [资源总表.csv](资源总表.csv)。第一批编号保留原值；后续批次加中文批次前缀，文件分别加 `B2-`、`B3-`、`B4-` 前缀，以免编号重叠。目录按实用性分组。A 档的插件目录代表优先检索入口，不表示适合跨宿主整体安装。

第四批新增项（2026-11-02，按用户给的十项榜单逐项核对；其中 8 项是可直接调用的技能包，已整包收录进本库分类目录，这里只为剩余 2 项非技能形态的项目建档）：

| 档位 | 资源与使用卡 | 本质 | 最适合的任务 | 接入成本 |
|---|---|---|---|---|
| B 专项按需 | [第四批01 t3code](external-project-toolkit/references/B-专项按需/B4-01-t3code.md) | Agent 控制台（移动＋桌面） | 把本机已有编码 CLI 接成远程控制台 | 中 |
| C 条件成熟再用 | [第四批02 TradingAgents](external-project-toolkit/references/C-条件成熟再用/B4-02-tradingagents.md) | Python 多 agent 研究框架 | 多角色投研报告与回测实验 | 高 |

同期收录进本库、不再另建使用卡的 8 项：[Hallmark 页面设计](../09-设计与创意/Hallmark%20页面设计/SKILL.md)、[安全审计六步法](../11-开发辅助/安全审计六步法/SKILL.md)、[Claude SEO 全站审计](../10-网站与部署/Claude%20SEO%20全站审计/SKILL.md)、[Impeccable 界面打磨](../09-设计与创意/Impeccable%20界面打磨/SKILL.md)（使用卡见 [第三批04](external-project-toolkit/references/A-优先复用/B3-04-impeccable.md)）、[Superpowers 开发流程](../00-通用技能/Superpowers%20开发流程/SKILL.md)（使用卡见 [第三批07](external-project-toolkit/references/B-专项按需/B3-07-superpowers.md)）、[Karpathy 编码四原则](../00-通用技能/Karpathy%20编码四原则/SKILL.md)、[设计工程师技能集](../09-设计与创意/设计工程师技能集/SKILL.md)、[Taste 网页美术方向](../09-设计与创意/Taste%20网页美术方向/SKILL.md)。每个目录内的 `_来源.md` 记录了上游提交、逐文件哈希比对结果和首次使用会卡住的环节。

## 第二批容易混淆的选择

| 任务 | 优先考虑 | 选择依据 |
|---|---|---|
| 查找 Claude / Cursor 插件 | 各自官方目录 | 先按宿主选择，再核对具体插件 |
| 从一个编码客户端换到另一个 | OpenCode | 独立客户端，模型接入另配 |
| 可视化管理多个编码任务 | Orca | 工作台及独立 worktree |
| 需要可编程的多 agent 执行编排 | Ruflo | 先证明现有协调方式不够用 |
| 跨工具传递项目历史与状态 | ai-memory | 与 claude-mem 比较宿主兼容性及召回效果，先选一种 |
| 给软件增加批处理命令 | CLI-Anything | 先复用已有 CLI，再考虑生成 |
| 成套图片工作流 | ComfyUI | 保存模型、节点、参数与工作流；单次出图可用现有技能 |
| 语音素材与视频旁白 | VoiceStudio | 先验中文样音，再与 OpenMontage 等组合 |

## 和原有技能库一起用

- 小程序/桌面工具：先用原有专项技能；需求、排错或测试流程需要补充时选 skills。
- 架构说明与方案汇报：diagram-design 负责图解，再交给原有 Word/PPT 技能排版。
- 产品规划：knowledge-work-plugins 的产品方向配合 skills 的工程规格；企业数据连接需要单独配置。
- 应用行为研究：REA 提供分析证据，再交给现有工程技能实现。
- 视频、CAD、本地模型与生产运维：读对应使用卡，先做最小样例再决定是否接入主项目。

## 接入与维护

1. 只读任务对应的一张卡，避免把所有上游流程同时加入上下文。
2. 安装前确认目标工具、项目级或用户级范围，以及当前已有能力，避免重复安装。
3. 连接器、MCP 和运行时要分别验证；读到 SKILL.md 不等于工具已可用。
4. 验收通过后，在实际项目记录版本或 commit、安装范围、调用入口及测试结果；本目录不自动同步上游。
5. 使用卡中的“验收”是建议执行的检查，本次仅完成文档与链接检查，没有进行上游运行验证。
