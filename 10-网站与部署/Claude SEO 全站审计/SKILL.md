---
name: claude-seo-全站审计
description: 26 个 SEO 子技能与 19 个专门 agent 的合集：整站审计、单页深查、技术 SEO、Schema、内容质量与 E-E-A-T、图片、站点地图、hreflang、本地与电商，以及被 ChatGPT／Perplexity／AI Overviews 引用的可能性评估。用于要出评分报告或按域逐项排查时；单个问题按表读一个子技能即可。
when-not-to-use: 只是入口，不出报告；取数脚本需联网 setup 装依赖，本机未装跑不起来；单个问题直接读子技能
---

# Claude SEO 全站审计（合集入口）

上游是一个 Claude Code 插件：26 个子技能（`skills/`）、19 个 agent 定义（`agents/`）、60 个 Python 工具脚本（`scripts/`）。本目录保留了这些原件，这一页负责带你选入口。

## 先选一个入口

| 你要的东西 | 读这个 |
|---|---|
| 整站出一份带评分、按优先级排序的报告 | [skills/seo-audit](skills/seo-audit/SKILL.md)（总入口，会分派子任务） |
| 只看一个 URL | [skills/seo-page](skills/seo-page/SKILL.md) |
| 只查技术面（抓取、索引、CWV／INP、安全、移动端） | [skills/seo-technical](skills/seo-technical/SKILL.md) |
| 结构化数据检测、校验或生成 | [skills/seo-schema](skills/seo-schema/SKILL.md) |
| 内容质量与 E-E-A-T、薄内容、AI 味 | [skills/seo-content](skills/seo-content/SKILL.md) |
| 图片 SEO 与图片文件本身 | [skills/seo-images](skills/seo-images/SKILL.md) |
| 站点地图分析或生成 | [skills/seo-sitemap](skills/seo-sitemap/SKILL.md) |
| 被 AI 引擎引用的可能性（AI Overviews／ChatGPT／Perplexity） | [skills/seo-geo](skills/seo-geo/SKILL.md) |
| 站点是否可被 agent 使用（llms.txt、可访问性树、WebMCP） | [skills/seo-agentic](skills/seo-agentic/SKILL.md) |
| 外链与毒性信号 | [skills/seo-backlinks](skills/seo-backlinks/SKILL.md) |
| 关键词簇与内容架构 | [skills/seo-cluster](skills/seo-cluster/SKILL.md) |
| 竞品对比页／替代页 | [skills/seo-competitor-pages](skills/seo-competitor-pages/SKILL.md) |
| 内容 brief | [skills/seo-content-brief](skills/seo-content-brief/SKILL.md) |
| 电商站 | [skills/seo-ecommerce](skills/seo-ecommerce/SKILL.md) |
| 本地生意与地图 | [skills/seo-local](skills/seo-local/SKILL.md)、[skills/seo-maps](skills/seo-maps/SKILL.md) |
| 多语言与 hreflang | [skills/seo-hreflang](skills/seo-hreflang/SKILL.md) |
| 批量程序化页面 | [skills/seo-programmatic](skills/seo-programmatic/SKILL.md) |
| 搜索体验与意图错配 | [skills/seo-sxo](skills/seo-sxo/SKILL.md) |
| SEO 漂移监控（基线与变化检测） | [skills/seo-drift](skills/seo-drift/SKILL.md) |
| Google／GSC／GA4 数据接入 | [skills/seo-google](skills/seo-google/SKILL.md) |
| 第三方数据源 | [skills/seo-dataforseo](skills/seo-dataforseo/SKILL.md) |
| 新站或整改前的战略规划 | [skills/seo-plan](skills/seo-plan/SKILL.md) |
| 按 Find→Leverage→… 的证据流工作法 | [skills/seo-flow](skills/seo-flow/SKILL.md) |
| 生成 OG／社交预览图 | [skills/seo-image-gen](skills/seo-image-gen/SKILL.md) |
| 上面都不像，先让总入口判断 | [skills/seo](skills/seo/SKILL.md) |

`agents/` 里的 19 个定义是上游让宿主派子任务时用的角色说明；本库按路径读，把对应的 `skills/seo-*/SKILL.md` 交给子代理执行即可。

## 脚本工具链怎么跑

上游正文里的调用形式是 `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run <script.py>`。在本库里 `${CLAUDE_PLUGIN_ROOT}` 不存在，把它替换成本目录的绝对路径，并把运行时数据目录指到本目录下的 `.runtime`：

```bash
export CLAUDE_SEO_DATA_DIR="D:/workspace/skill/10-网站与部署/Claude SEO 全站审计/.runtime"
bash "D:/workspace/skill/10-网站与部署/Claude SEO 全站审计/scripts/claude-seo" setup --skip-browser
bash "D:/workspace/skill/10-网站与部署/Claude SEO 全站审计/scripts/claude-seo" run parse_html.py --help
```

`setup` 会在 `.runtime` 下建虚拟环境并按 `requirements.txt` 安装 bs4、lxml、requests、trafilatura、matplotlib、weasyprint、google-ads、playwright 等包；不想要浏览器渲染就带 `--skip-browser`。**这一步需要联网、体积大，本机尚未执行**，所以取数类脚本目前跑不起来。判断标准、报告结构和检查清单都在 Markdown 里，不装依赖也能直接用。

来源、许可证与本机验证见 [_来源.md](_来源.md)。
