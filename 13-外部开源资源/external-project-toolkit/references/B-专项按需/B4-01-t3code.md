# 第四批 01 · T3 Code：把本机已有的编码 agent 接成一个控制台

- 来源：[pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- 核对：2026-11-02，上游 `main`（提交 `d890e5c40120769badcf18bff6d1ac983c8f40c7`）的 README；只看文档，未安装、未运行。
- 类型：Agent 控制台（iOS／Android／Web／Electron 桌面）。B-专项按需；接入成本：中。
- 许可证：MIT（Copyright (c) 2026 T3 Tools Inc.）

## 这是什么

自称「agent harness control surface」：接管你电脑上已经装好并登录的编码 agent——Codex、Claude Code、Cursor、Grok Build、OpenCode、Antigravity、fx——用你自己的订阅跑，进度和指令从手机或网页下发。开源，可自 fork。

**它不是一个 Skill，也没有可被本库调用的 `SKILL.md`。** 仓库里 `.agents/skills/` 那几份（`contribution-triage`、`test-t3-app`、`test-t3-mobile`）是给它自己这个项目开发用的，跟你的工具项目无关，因此本库不收录。

## 与已有资源的关系

和 [B2-06 Orca](B2-06-orca.md) 是同一类需求（可视化管理多个编码任务、各自独立 worktree），和 [B2-05 OpenCode](B2-05-opencode.md) 是相邻需求（换客户端 vs 统一控制已有客户端）。本机已在用 Codex CLI 与 Qoder Desktop，真要选型，Orca 与 T3 Code 二选一按实机界面定，不要两个都装。

## 接入前提

- 至少一个 provider 已安装并登录（上游逐个给了命令，例如 `codex login`、`claude auth login`）。
- 安装入口是 `curl -fsSL https://t3.codes/install.sh | sh`：管道执行远端脚本，装的是本机常驻服务与桌面端。**这条本次没有执行**，要装时先在临时目录看清脚本内容再决定。
- 手机／网页控制要把本机暴露给它的服务，属于跨网络边界，先确认自己愿意承担的范围。
- 上游自己标注「项目尚早」。

## 可复制调用

> 只在需要「离开电脑还能看进度、下发下一条指令」时启用 T3 Code；先确认哪个 provider 已登录，装完先跑一个已有项目的短任务，别一上来迁移全部工作流。

## 建议验收

1. 本机 provider 列表能被识别，且不要求额外登录。
2. 派一个已有小任务，手机与桌面同时看到同一进度。
3. 关掉控制台后本机不留常驻进程；确认端口与暴露范围。
