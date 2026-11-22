---
name: knowledge-plan
description: Create or update the pre-flight config (.qoder/repowiki/wiki_plan.yaml) that steers Repo Wiki and knowledge-card generation in Qoder Knowledge Center — authoring notes, page whitelist, per-page templates and preset wiki templates. Use when the user wants to plan or constrain the knowledge build, mentions knowledge plan or wiki_plan.yaml, or asks to pin canonical facts or module boundaries. 用户提到知识规划、定制 wiki 结构、生成或修改 wiki_plan.yaml、固定关键事实或模块边界时使用。
when-not-to-use: 只写 wiki_plan.yaml 前置配置；scope 文件范围过滤本版无效，也不改已生成内容
---

# 知识规划（wiki_plan.yaml）

`wiki_plan.yaml` 是项目作者的前置干预配置，位于 `<project_root>/.qoder/repowiki/wiki_plan.yaml`，
在知识中心下一次 Repo Wiki / 知识卡生成开始时读取；进行中的 run 不受影响。本 skill 只使用
原生文件工具（Read / Glob / Write / Edit），不使用 qmind MCP 工具——那是云端知识库检索，
与本地仓库里的这个文件无关。

## 工作流

1. 用 Read / Glob 并行快速了解项目：README、package.json、go.mod、pom.xml 等存在者；
   拼接路径使用宿主 OS 的原生分隔符。
2. 先读现有 `wiki_plan.yaml`：不存在则从零新建；增量意图做外科手术式编辑，只追加或合并
   新条目；重构意图先向用户明确说明变更再整体重写。绝不静默丢弃用户未提及的字段。
3. 按下方映射表把用户意图翻译为字段。
4. 写完后用用户的语言总结：哪些意图映射到哪些字段、改了什么，并提示需要在知识中心
   （Repo Wiki / 知识卡页面）重新生成后才生效。

## 意图 → 字段映射

| 用户意图 | 字段 |
| --- | --- |
| 固定版本 / 关键事实 / 禁用模式 | `repowiki.notes`（通常同步写 `knowledgecard.notes` 保持两域一致） |
| 模块划分 / 合并 / 边界 | `knowledgecard.notes` |
| 必需页面大纲 | `repowiki.documents`（白名单模式） |
| 页面章节格式 | `repowiki.documents[*].template` |
| 全局预设模板 | `repowiki.template` |
| 文件范围控制 | 本期不支持：如实告知，不写 `scope` |

## Schema 参考

顶层键全部可选（`version` 除外）：

```yaml
version: 1                      # 仅支持 1
repowiki:
  template: ""                  # 预设模板：architecture | product_requirement；空 = 不预设
  notes: [{text, author?}]      # 注入 wiki 规划器与页面正文的强先验
  documents: [{title, goal, parent?, hints?, template?}]
                                # 页面白名单；parent=="" 表示顶层；仅一层嵌套，不限顶层/子页数量
knowledgecard:
  notes: [{text, author?}]      # 注入知识卡规划器的强先验
```

上限（超出静默截断并记 warning、非法字段丢弃；有缺陷的文件只降级，绝不失败生成）：
notes 每域 ≤ 50 条，单条 `text` ≤ 10000 字符、`author` ≤ 100 字符；documents 总数 ≤ 500，
`title` ≤ 100、`goal` ≤ 10000、`hints` ≤ 5000、`template` ≤ 5000 字符；整份文件 ≤ 2MB。

## scope 本期不支持

文件范围过滤（`scope.include` / `scope.exclude`）当前被解析后忽略（记一条 warning）。
不要写一个看似生效实则无效的配置块：如实告知用户文件范围控制在本版本不可用。

## 预设模板识别（`repowiki.template`）

| 预设 | 触发词 |
| --- | --- |
| `architecture` | 架构 / 架构设计 / 代码架构 / 技术架构 / architecture / design doc |
| `product_requirement` | 产品需求 / 需求文档 / 产品文档 / PRD / product requirement / product spec |

优先级：`documents[*].template` > `repowiki.template`。未知值被忽略。命中预设后不要把
同等内容重复写进 notes；意图含糊时询问而非猜测。

## 写作规范

- notes 每条 1–2 个短句、以指令式写给 LLM；固定 LLM 无法从代码推断的事实（版本、归属、
  规范约定、禁用模式），跳过空泛赞美与显而易见的事实。
- 页面标题与 note 正文使用项目的文档语言（zh-CN / en-US 等），键名保持 ASCII。
- documents 留空即 LLM 自动规划目录，是多数项目的正确默认；每个标题必须对应一块真实、
  内聚的代码或文档区域。

## 边界

- 不引用未验证存在的路径。
- note 正文不放真实密钥、令牌或 PII。
- 只写 version 1 的 schema，不发明新版本。
- 不写 `scope` 块——本版本它没有效果。
- 修改已有 yaml 时不静默丢弃无关字段。
- 构造绝对路径使用宿主 OS 的原生分隔符，Windows 上不硬编码 `/`。
