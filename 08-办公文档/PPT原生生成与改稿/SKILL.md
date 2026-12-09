---
name: ppt-master
description: 使用本库收录的 PPT Master 从材料生成原生可编辑 PPTX、复用模板、定向改稿或添加备注旁白与动画。用于明确要求 ppt-master 或需要其原生 SVG/DrawingML 工作流的演示文稿任务；仅查看普通 PPT 时优先已有宿主能力。
when-not-to-use: 不替代宿主已有 PPT 查看能力；本库不保证依赖齐全或全路线实测
---

# PPT 原生生成与改稿

> **upstream 不再随本仓库分发，首次使用先安装。** 在本技能目录运行
> `pwsh -NoProfile -ExecutionPolicy Bypass -File ./scripts/install-upstream.ps1`，
> 脚本把 [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)（MIT）浅克隆到 `upstream/`；
> 已安装时重复运行会执行 `git pull --ff-only` 更新。Windows PowerShell 5.1 把 `pwsh` 换成 `powershell`。
> 上游为 MIT 许可，来源与许可见 [_来源.md](_来源.md)；本库不修改上游内容。

这是 PPT Master 的本地入口。上游完整技能包此前以 `upstream/` vendored 随库分发，现改为按需安装：运行安装脚本后，`upstream/` 是上游仓库浅克隆，技能本体位于 `upstream/skills/ppt-master/`。其工作流、脚本、模板、许可证和署名保持原样；本入口提供中文选用与环境边界，不改写上游保护文件。未安装时，下文指向 `upstream/` 的链接暂不可用。

## 安装上游

首次使用、或提示 `upstream/` 缺失时，先在本技能目录执行（需要 Git 和访问 github.com 的网络）：

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File ./scripts/install-upstream.ps1
```

- 脚本行为：`upstream/` 不存在时执行 `git clone --depth 1 https://github.com/hugohe3/ppt-master.git upstream`；已存在且是 git 检出时执行 `git pull --ff-only`。上游重写历史会让 `pull` 失败，此时删除 `upstream/` 后重跑脚本即可。
- 安装后技能根目录是 `upstream/skills/ppt-master/`，`SKILL.md`、`requirements.txt`、`scripts/`、`templates/`、`workflows/` 都在该目录下。
- 手动等价命令：在本技能目录执行 `git clone --depth 1 https://github.com/hugohe3/ppt-master.git upstream`。
- `upstream/` 已被 `.gitignore` 忽略，安装结果不会进入本仓库的提交；不要修改其中任何文件，需要定制时在用户项目里覆盖。

## 选路线

先确定用户要交付的对象，以及文字、图表和形状是否必须独立编辑；这比先选主题风格更重要。

- 从文档/主题生成新稿：生成路线，根据材料先组织论点再设计页面。
- 复用已有品牌与版式：模板创建或原生模板填充路线，明确哪些页面和元素需要保留。
- 修改现有原生 PPTX：定向编辑路线，只处理指定页面和相关对象。
- 将图片/参考页重建为可编辑稿：按上游图片重建路线，核对 OCR、图表数据和可编辑性；不能把整页图片直接打包称为原生重建。
- 旁白/动画/自播放视频：先明确用户要 PPTX 还是视频文件。给 PPTX 添加备注、音频和计时不代表已经导出 MP4；按当前工具实际能力验收。

需要比较 HTML 转换、图片式 PPT 及已有宿主工具时，读 [方案选择](references/方案选择.md)。不要同时加载多个完整 PPT 工作流。

## 调用上游

1. 读取 [上游 SKILL.md](https://github.com/hugohe3/ppt-master/blob/main/skills/ppt-master/SKILL.md)，将其所在的 `upstream/skills/ppt-master` **绝对路径**作为上游 `SKILL_DIR`，不是本入口所在目录。Windows 使用本机实际 Python；没有 `python3` 时用 `python`。
2. 先检查其完整性脚本，再按 `workflows/routing.md` 选择一条适用路线，只读该路线触发的资源。完整性失败时报告来源与缺失项，不篡改署名、许可证或校验器以绕过。
3. 执行前核对 [上游依赖](https://github.com/hugohe3/ppt-master/blob/main/skills/ppt-master/requirements.txt) 与本机可用环境。Python 3.10+；SVG 导出、路径合并、文档转换、旁白等各有依赖，按路线选择。不要自动向全局环境安装整套依赖或运行更新脚本。
4. 上游的角色是工作职责，不代表本次自动创建多个对话。遵守当前宿主与项目的调用规则；用户已确认的大纲、风格、范围和有效执行授权应继续使用，不重复询问同一决策。若实际路线仍要求一个尚未获准的检查点，明确说明对应文件与理由。
5. 在用户项目的独立输出目录保存材料、大纲、设计说明、源文件、PPTX 和验证结果，不写入本技能包。素材、模型或语音服务需要外部请求时，按当前授权、数据范围和成本约束选择；不会因上游推荐就改模型、支付或上传资料。

## 制作与验证重点

- 先判断哪些内容支撑核心结论，压缩无关背景，不把每段原文平均分配成同等权重的幻灯片。
- 固定语义、数字、单位和来源后再布局；图表尽量保留数据与原生编辑能力。图像、字体和模板各自的使用条件需要核对。
- 建立统一视觉约束但允许不同页型。复杂样式先验证代表页，后续只修相关页与共享样式的影响范围。
- 交付前用实际可用渲染器检查所有交付页的文字、中文换行、遮挡、溢出及图表；改稿时额外核对指定保留页和对象。结构校验通过不能替代渲染检查。
- 对声称可编辑的对象实际检查 PPTX 内的文字、图表/表格或形状结构；不承诺所有 SVG 特性都无损映射。
- 旁白要检查音频、备注、计时与导出目标。未试听、未用目标 PowerPoint 验证或未导出视频时如实列为未验证。

交付列出文件路径、页数、保留的编辑能力、实际检查与限制。来源、固定提交和收录验证见 [_来源.md](_来源.md)。此目录为资料库收录，不代表已全局安装、依赖齐全或所有路线均实测通过。
