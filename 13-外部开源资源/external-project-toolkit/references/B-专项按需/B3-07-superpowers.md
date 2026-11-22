# 第三批 07 · Superpowers：较完整的工程工作流

- 来源：[obra/superpowers](https://github.com/obra/superpowers)
- 核对：2026-10-26 建档；2026-11-02 复核到提交 `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b`，**已整包收录进本库** [00-通用技能/Superpowers 开发流程](../../../../00-通用技能/Superpowers%20开发流程/SKILL.md)（15 个子技能、84 个文件，逐文件哈希与上游一致）。本卡继续作为选型说明，实际使用读本地目录。
- 类型：工程Skill框架。B-专项按需；接入成本：中。

## 为什么适合你

覆盖需求、计划、调试、测试与完成前验证。适合较复杂工具；与已收录 mattpocock/skills 重叠，应先选一套主流程，避免重复计划和审查。

## 接入入口

确认仓库是 `obra/superpowers`；同名仓库不属于同一项目。按上游 README 的具体宿主章节安装，Claude Code 可使用官方市场里的 superpowers 插件。其他宿主的加载和 hooks 不应类推。

优先了解 `systematic-debugging` 与 `verification-before-completion`。完整方法包含设计确认和协作流程，接入前评估是否符合项目节奏。

## 可复制调用

> 用 Superpowers 的调试与完成验证流程处理当前导出缺陷，先复现并定位根因，完成最小修复，交付真实导出文件与回归结果。

## 建议验收

修改前后行为有证据，失败测试确实能识别缺陷；不要把所有步骤完成当作软件可用的替代。

