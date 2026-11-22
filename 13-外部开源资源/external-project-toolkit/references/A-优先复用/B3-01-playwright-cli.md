# 第三批 01 · Playwright CLI：实用网页工具验收

- 来源：[microsoft/playwright-cli](https://github.com/microsoft/playwright-cli)
- 核对：2026-10-26，上游 README 或对应 SKILL.md；仅文档核对，未安装、未运行。
- 类型：CLI及配套Skills。A-优先复用；接入成本：中。

## 为什么适合你

适合文件导入、表单校验、计算、导出等真实用户流程，可检查页面、截图和日志。优先补充现有网页验收；Windows 原生 Tkinter 窗口仍用本库原有技能。

## 接入入口

```powershell
npm install -g @playwright/cli@latest
playwright-cli install --skills
```

上游要求 Node.js 18+；浏览器能启动后才算运行环境就绪。CLI＋Skill 不是 Playwright Test 回归套件本身，长期回归需要把关键流程落成项目测试。

## 可复制调用

> 用 Playwright CLI 验收本地工具的导入→计算→导出流程，使用有效和无效两组文件，核对下载内容并保存失败截图与日志。

## 建议验收

真实上传、触发处理、下载并解析产物；不能只检查按钮存在。安装和浏览器会话按项目实际权限执行。

