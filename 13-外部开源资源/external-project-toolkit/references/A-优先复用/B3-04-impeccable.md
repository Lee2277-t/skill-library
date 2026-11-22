# 第三批 04 · Impeccable：把工具界面做清楚

- 来源：[pbakaus/impeccable](https://github.com/pbakaus/impeccable)
- 核对：2026-10-26 建档；2026-11-02 复核到提交 `e89e3ada3e875a89ac2c5d33d11e65ebef6fe285`（VERSION 0.1.18），**技能包已收录进本库** [09-设计与创意/Impeccable 界面打磨](../../../../09-设计与创意/Impeccable%20界面打磨/SKILL.md)（58 个上游文件，逐文件哈希一致；引擎二进制未随包，收录说明见同目录 `_来源.md`）。
- 类型：设计Skill及CLI。A-优先复用；接入成本：低至中。

## 为什么适合你

适合改进工具的布局、文案、空状态、错误提示和视觉层级。对实用工具优先提高操作清晰度，不必追求品牌首页式装饰。

## 接入入口

本库收的是技能包本体，按需读 `09-设计与创意/Impeccable 界面打磨/SKILL.md` 就能用其中的 reference 与命令定义，不必安装。要拿到完整体验（含设计 hook），上游当前的做法是在项目根目录运行：

```powershell
npx impeccable install
```

安装器会检测宿主、问项目级还是全局，并在支持的宿主上询问是否装设计 hook；随后重载工具、运行 `/impeccable init`。`npx impeccable update` 刷新已有安装。Node 只在这个 `npx` 步骤需要——**本次没有执行这条命令**。

真正干活的是一个自包含引擎二进制，技能包里的 `scripts/impeccable.cmd` 只是启动器。它依次找环境变量 `IMPECCABLE_BIN` → 同侧 `bin\windows-x64\impeccable.exe` → `~\.impeccable\bin\` → 版本缓存 → PATH，都没有就按 `engine-checksums.txt` 校验后从 Releases 的 `engine-v0.1.18` 下载。两点要注意：一是下载并执行第三方可执行文件这步本机没做，所以 24 个命令和「62 条确定性规则」都还只是文档核对；二是早期退役的 3.x npm CLI 也往 PATH 装过一个同名 `impeccable`，启动器对未固定的候选会先做引擎握手探测，探测不过一律不 exec，避免每个命令报 "Unknown command"。

## 可复制调用

> 用 Impeccable 检查这个文件批处理工具，优先修复主操作不清楚、进度难理解和失败后无恢复入口的问题，保留既有技术栈与设计约束。

## 建议验收

打开实际界面，检查成功、无数据、处理中和失败状态，以及中文长文案和窄窗口。截图观感不能代替功能验收。

