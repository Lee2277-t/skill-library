# 更新记录（Changelog）

> 版本号规则：首次提交 1.0.0 起，每次修复 / 迭代递增末位；同版本号不重复提交（已上架版本号不可复用）。

## 1.0.1（2026-10-15）· 平台质检修复轮

1.0.0 已在平台上架。本轮按平台质检报告（76/100，B 级，7 项不通过）修复后升版重传：

1. **包结构扁平化**：SKILL.md 从嵌套子目录（`plain-language/SKILL.md`）移至包根（嵌套结构会导致部分平台加载失败，1.0.0 存量问题）。
2. **frontmatter 补齐 `category` 字段**（`office-efficiency`）。
3. **SKILL.md 新增代码示例块**：开头「改写成什么样」节附一段改前 / 改后对照（Markdown 围栏）——官话稿与大白话稿并排，既是规范要求的完整代码块，也是技能自身方法论的最直示范。
4. **新增依赖声明**：frontmatter `dependencies` 字段明示零外部依赖（纯提示词技能，无需安装任何库、无需 API Key）。
5. **description 三语强化动作与场景**（对应 D5）：按 03/04/11/12 实证过线骨架重写——英文版 "Use it when you want to rewrite... " 场景句式 + 8 个英文动宾触发短语（'say it in plain language' / 'explain simply' 等）+ 11 个原形动词；中文版补「当用户说「」×8 或丢来任何内容要求讲通俗时触发」句式。
6. **license 句式修正为标准句**：`MIT; 由 田紫薇/穆天膳 独立制作，中文双语适配 WorkBuddy 平台。`（1.0.0 的「收编、修改」句式与现行署名规范不符；机检只查非空，查不出句式，属人工层修复）。
7. **新增 README.md**（用户向速览）与**本文件**。

验证：pack_verify 机检 ALL GREEN（扁平结构 / SKILL.md 在根 / 无嵌套 / 无残留 / 无本机路径 / ≤3MB）；三语 description 158/158/473 字符均 ≤1000；交付面（SKILL.md + README + CHANGELOG）逐行 GBK 验证零不可编码字符。

## 1.0.0（历史版本）· 首发上架

纯提示词技能首发：说人话方法论（九条红线 / 工具箱 / 执行流程 / 验收）。已知存量问题（1.0.1 已修）：包为嵌套结构、frontmatter 缺 category 与依赖声明、正文无代码示例块、license 为旧句式、无 README / changelog、英文 description 动作/场景表述不成规模。
