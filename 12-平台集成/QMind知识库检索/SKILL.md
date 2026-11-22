---
name: qmind
description: 在 QMind 知识库里检索证据、浏览 Notebook 与 Source、上传文件或导入 HTTPS 链接、创建目录和移动文件。当用户需要知识库检索、知识源导入或整理 QMind 文件目录时使用。
when-not-to-use: 不支持 HTTP 明文导入，只能移动同库普通叶子文档；写入结果未知时不重放
---

# QMind 知识库

`qoder-qmind` 提供以下知识库工具，工具名在会话里是
`plugin:qoder-qmind:qoder-qmind` 命名空间下的 `retrieve`、`list_notebooks`、
`list_sources`、`get_source`、`read_source`、`add_source`、`delete_source`、
`create_directory`、`move_source`。

## 使用顺序

1. 需要选库时调用 `list_notebooks`；已明确目标 Notebook ID 时可直接访问，由工具检查当前权限。
   列表默认包括当前会话范围内的 owned 与 shared，可用 `relationship` 筛选。
   `preferred: true` 表示关联当前 workspace。保留每库的 `summary`、`topics`（overview）。
   需要更多候选时，将 `nextCursor` 作为下一次的 `cursor`，保持 `relationship` 不变；
   空页仍可能有后续结果，直到 `hasMore: false` 才表示遍历结束。目录会动态变化，按 ID 去重。
2. 按 `retrievalSelection.maxTargets` 控制单次目标数（当前为 5）。库数量达到该阈值时，结合问题与
   overview 选择最相关的至多 5 库；不足阈值时可把相关库一次提交。overview 缺失时使用 title、
   description 辅助判断，仍无法判断才向用户澄清。优先考虑相关的 workspace 库，不必凑满 5 库。
   列表候选已由服务端按当前可检索范围筛选，范围可包含配置的共享组。用 `retrieve` 提交 `targets: [{ notebookId, sourceIds? }]`；
   偏好由宿主自动注入，无需传 preference。
   单库也可用 `notebookId` 与可选 `sourceIds` 简写。`topK` 是联合召回预算，`maxResults` 是全局结果上限。
   按返回的 notebookId、sourceId、chunkId 引用证据；需要清单时用 `list_sources`。
   首次证据不足时，针对缺失信息改写 query 或换入尚未检索的相关库；不把全部库机械分批遍历。
3. `get_source` 读元数据与状态，`read_source` 读正文切片。Source 状态是 `pending` 或
   `processing` 时正文还没准备好，不要重试到超时，如实告知用户当前状态。
4. `add_source` 使用 `kind: "url"` 导入 HTTPS URL，或用 `kind: "file"` 上传本地文件。
   要上传生成内容时，先选择格式、创建有意义文件名的 `.md` 或 `.txt` 文件，再传入 MCP 进程可读的
   绝对 `filePath`；已有文件使用用户提供或明确确认的路径。`title` 是可选展示标题，实际文件名用于
   格式校验。Agent 与 MCP 不共享文件系统时，先通过宿主文件传递能力把文件送到 MCP 所在环境，
   再使用该环境的路径。路径不存在或不可读时返回 `invalid_input`，格式、大小、配额与账号权限以
   QMind Client/API 响应为准，文件访问和上传许可遵循宿主工具策略。
5. 整理目录时，先用 `list_sources` / `get_source` 确认目标 Notebook 与来源 ID。
   `create_directory` 接受单级 `title`（去除首尾空白后 1–500 字符），根目录省略
   `parentSourceId`，子目录传可写目录 ID；分层创建时逐级使用返回的 ID。
   `move_source` 只移动同一 Notebook 内的普通叶子文档，保留文件名和正文；
   `targetParentSourceId` 必传，传可写目录 ID，移回根目录传 `null`。
   目录、带子节点的文档、外部受管来源、邮件成员和 pending / processing / failed 来源会被拒绝。
   移动成功后用 `get_source` 核对 parent/path，按需刷新 `list_sources`。

## 边界

- 工具参数里不指定 Notebook 时，只会使用配置里的默认 Notebook；没有默认值时返回
  `selection_required`，此时先按上述发现与选库流程确定目标。
- `unauthenticated` 表示 QMind 登录态缺失，`permission_denied` 表示当前账号没有接口要求的权限；
  这两种都不是原样重试能解决的问题，应把处置方式告诉用户。
- 发现返回 `capability_unavailable` 时，告知用户当前接入不支持共享发现；已有明确目标仍可直接调用，由服务端校验权限。
- 工具结果本身就是有界的：列表按需继续翻页，正文只读取回答所需的切片。
- 写入返回 `outcome_unknown` 时先查询实际状态：移动用 `get_source` 核对 parent/path，
  创建目录用 `list_sources` 核对目标层级；不会自动重放写入。预检与写入不是原子操作，
  并发变化时以服务端返回和后续读取为准。
