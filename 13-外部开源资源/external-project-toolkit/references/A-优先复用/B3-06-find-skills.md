# 第三批 06 · find-skills：按项目缺口寻找下一项技能

- 来源：[vercel-labs/skills](https://github.com/vercel-labs/skills)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：技能管理CLI及find-skills。A-优先复用；接入成本：低。

## 为什么适合你

以后遇到新框架、打包方式或测试需求，可按任务查找技能，而非预装大量合集。它负责发现与安装入口，不提供所有搜索结果对应的能力。

## 接入入口

```powershell
npx skills find electron packaging
npx skills find python testing
```

仓库入口为 `skills/find-skills/SKILL.md`。先核对来源仓库、具体技能、依赖与宿主，再按需安装；现有本机“查找扩展”覆盖相同需求时可继续复用。

## 可复制调用

> 用 find-skills 为当前 Windows 工具寻找合适的打包技能，先核对现有打包方案和具体缺口，再比较两项候选，给出来源、依赖及最小验收方式。

## 建议验收

搜索结果能定位到真实技能文件及依赖；安装后用当前项目样例验证。榜单安装量代表发现信号，不能代替运行验证。

