---
name: knowledge-edit
description: Modify already generated Repo Wiki pages or knowledge cards in Qoder Knowledge Center — edit or rewrite content, add or delete sections/modules, and maintain module relations. Use for 修改 wiki、改知识卡、编辑模块知识、补充架构设计卡、调整模块依赖、fix wiki page、update knowledge card、link modules. This is post-generation editing; use knowledge-plan instead when the user wants to steer a future generation through wiki_plan.yaml.
when-not-to-use: 只改已生成的 Wiki 与知识卡；不改工作树，首次生成与规划走 knowledge-plan
---

# Repo Wiki 与知识卡后置编辑

本 skill 修改知识中心里**已经生成**的 Repo Wiki 或知识卡。它通过知识中心 App 插件在宿主进程内
注册的 `repowiki` MCP server（Wiki 五件套和知识卡七件套，与只读的 ListWiki/ReadWiki 共用同一
server）直接更新对应的知识 SQLite；
不修改工作树，也不自动导出 `.qoder/repowiki/`。先根据用户明确提到的对象选择 Wiki 或知识卡，
不要把一侧的修改自动同步到另一侧。

## 工具发现

默认 Agent 使用 MCP 懒加载。先用 `mcp_list` 查找 `repowiki` server（由 knowledge-center
插件提供，可能显示为 `plugin:knowledge-center:repowiki`），再按需获取工具 schema；
不要假设这些工具已经在上下文里。每次调用都必须传项目根目录绝对路径 `project_path`。可选
`language` 为 `zh` / `en`；省略时沿用该项目知识中心配置的语言。

## 工作流（READ BEFORE WRITE）

1. 先调用 `list_wiki`，从 `path: "/"` 开始确认目录结构与目标页面的 sectionName 路径。
2. 对要修改的精确路径调用 `read_wiki`，读懂当前正文和语言后再写。
3. 外科手术式修改优先 `edit_wiki`；仅在新建页面或确需整页重写时使用 `write_wiki`。
4. 写操作必须给出简短、具体的 `explanation`，说明这次修改的原因；它会进入审计记录。
5. 写后再次 `read_wiki` 验证目标内容；涉及目录增删时再 `list_wiki` 验证结构。

## 工具选择

- `list_wiki`：列目录。根路径为 `/`。路径段是知识中心展示的 sectionName，不是英文 title slug。
- `read_wiki`：读页面；可用 1-based 闭区间 `start_line` / `end_line` 分段读取大页面。
- `edit_wiki`：精确 search-replace。`old_string` 必须逐字符匹配；不唯一时增加上下文，或明确
  需要全部替换才设 `replace_all: true`。
- `write_wiki`：创建或整页覆写；会自动创建缺失的中间 section。覆写前必须先读，创建前必须
  先列父级确认路径未被占用。页面语言与现有 Wiki 一致。
- `delete_wiki`：删除前必须 list/read 确认范围。有子节点时先向用户确认，再传 `cascade: true`。
  根 `/` 永远不可删除。

重命名没有单独工具：先读取旧页，用 `write_wiki` 写入新路径，再用 `delete_wiki` 删除旧路径。

## 知识卡工作流（READ BEFORE WRITE）

知识卡仅在整次生成全部成功且没有未完成任务时开放正文、模块和关联编辑。部分成功仍可读取，
但必须先重试补齐；已有成功发布但另有失败或中断任务时，先完成或取消该未发布任务。

1. 先调用 `list_knowledge`，从 `path: "/"` 开始确认模块树、分类卡与模块关系。
2. 路径一律使用列表中 `—` 之前的 ASCII slug；title 只作展示，不能用于拼接路径。
3. 对要修改的 `/<module-slug-path>/<cardType>` 调用 `read_knowledge`，再使用 `edit_knowledge`；
   只有新增模块/分类或确需整卡重写时才使用 `write_knowledge`。
4. 现有模块的 `title` 必须逐字符复用列表结果；新模块只允许单级创建，父模块必须已存在。
5. `coding_conventions` 的每个非空行必须以 `- ` 或 `* ` 开头。
6. `delete_knowledge` 的 category 路径只清空该卡；module 路径删除模块，有子模块时必须先确认
   `cascade`。根模块和仓库级单例卡不可写、不可删。
7. `link_knowledge` / `unlink_knowledge` 只维护同一项目中的 `depends_on` 与 `related_to` 模块关系。
8. 写后重新 `read_knowledge` 或 `list_knowledge` 验证结果。

## 常见错误处理

- `run_active`：该语言分区正在生成、更新或暂停中；不要编辑半成品，等待任务终结后重试。
- `cards_edit_unavailable`：整次知识卡尚未全部成功，或仍有待恢复任务；先重试补齐，或完成/取消
  未发布任务后再编辑。若状态已满足却仍返回此码，检查 daemon 是否支持知识卡编辑。
- `wiki_not_generated` / `cards_not_generated`：该项目/语言还没有对应的已发布知识；请用户先在知识中心生成。
- `not_found`：读取错误返回的 `availableTitles` 或 `availableSlugs`，重新确认父级路径。
- `old_string_not_found` / `old_string_not_unique`：重新读取当前页，复制精确文本并增加上下文。
- `has_children`：展示子项并向用户确认；只有确认后才使用 `cascade: true`。
- `invalid_input`：检查知识卡 cardType、slug、现有模块 title 和 `coding_conventions` bullet 格式。
- `self_link` / `link_not_found`：检查关系端点和当前出边，不创建自链接或派生边。
- `content_too_large`：缩小 `start_line` / `end_line` 分段读取。
- `daemon_unavailable`：确认知识中心/qoder-context daemon 可用后再重试。

## 文档格式

延续页面原有组织与语言。技术实现类页面通常包含：引用文件、目录、简介、项目结构、核心组件、
架构或流程 Mermaid 图、依赖分析和结论；引用源码时使用 `file://` 链接与有效行区间。非技术实现类
页面应选择更适合其内容的结构，不机械套模板。

## 一致性边界

- 编辑只发布新的 SQLite Wiki 或 Card 快照，不写工作树；需要文件产物时，提示用户在知识中心显式导出。
- 启用配套 qoder-context 对话结束 Hook 时，Git 仓库在本轮结束后异步结算本轮编辑过的域、分支
  与语种，将 baseline commit 更新到结算时的 HEAD，再按企业上传策略上传；本地 baseline
  更新不依赖上传成功。非 Git 目录只保留编辑快照，不设置 Git baseline。
- 结算要求仍处于编辑时的分支、发布快照仍匹配且没有未完成生成任务。Hook 缺失、旧版 daemon/kit
  不支持或结算失败时，不能声称 baseline 或上传已完成。工具成功仅证明编辑快照已发布。
- 后续新提交的增量更新仍可能重新生成受影响页面、模块或卡片；不要再提示“手工编辑不改变
  baseline”，也不要把 baseline 更新描述成永久锁定手工内容。
- 不在工具参数、日志或总结中暴露凭据；`project_path` 只用于定位项目对应的知识分区。

## 显式调整 Wiki 更新起点

仅当用户明确要求跳过历史变更、将更新起点调整到当前 HEAD 时，使用
`reset_wiki_update_commit`，传项目路径、可选语言和原因。先阅读 Wiki 并说明会跳过哪些变更；
普通正文编辑不自动调用此工具。它只修改已有 baseline commit，保留正文、发布快照、生成历史和配置，
不生成、不上传、不导出；后续导出与上传读取调整后的现有 commit。

存在生成、暂停、中断、失败待恢复或排队任务时返回 `run_active`，先完成或取消原任务。
`baseline_unavailable` 表示尚无完整发布内容；`baseline_changed` 表示并发发布已改变起点，重读后再判断。
