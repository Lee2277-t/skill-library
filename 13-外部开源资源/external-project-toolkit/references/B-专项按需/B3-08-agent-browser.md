# 第三批 08 · agent-browser：任务型网页操作

- 来源：[vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：浏览器CLI及Skill。B-专项按需；接入成本：中。

## 为什么适合你

适合真实页面的浏览、填表、下载和探索式验证。若已有可用浏览器工具，优先复用；需要稳定长期回归时，再落成项目测试，避免只保留操作日志。

## 接入入口

```powershell
npm install -g agent-browser
agent-browser install
npx skills add vercel-labs/agent-browser
```

CLI、浏览器与 Skill 是三项不同检查。页面变化后刷新 snapshot，再使用元素引用。运行时技能与已安装 CLI 应匹配，不要使用过时复制件。

## 可复制调用

> 用 agent-browser 检查本地工具的搜索和批量选择流程，输入真实样例，验证筛选结果与下载内容，并记录失败步骤。

## 建议验收

真实完成一次输入到产物的流程；元素可点击不代表结果正确。与 Playwright CLI 二选一做当前任务的浏览器入口即可。

