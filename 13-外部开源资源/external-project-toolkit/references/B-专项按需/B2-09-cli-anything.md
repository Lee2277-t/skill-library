# 第二批 09 · CLI-Anything：把软件能力做成 agent 可用的 CLI

- 来源：[HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- 核对：2026-10-26，上游 README；未下载、安装或运行。
- 类型：CLI 生成工作流、插件/技能与 CLI-Hub。B 档：重复软件操作和批处理时优先评估。

## 解决什么问题

先查已有软件命令包装；没有时，根据目标软件或代码生成可测试 CLI。它不是凭空控制所有软件的万能接口，包装仍可能依赖目标应用或真实后端。

## 如何接入

已有命令生态入口：

```powershell
python -m pip install cli-anything-hub
cli-hub list
cli-hub search image
```

查明具体条目再安装。生成新 CLI 时另按宿主安装生成插件/Skill，前提包括 Python 3.10+ 和可用的目标软件或源码。Windows 下使用 Claude Code 的流程还需按上游准备 Git Bash 或 WSL。

## 可复制调用

> 用 CLI-Anything 评估给当前图片工具增加批处理 CLI。先找现成入口，缺失时只实现导入、处理、导出三个必要命令，输出结构化结果，并用真实文件验证。

## 建议验收

验证帮助、退出码、错误输入和真实输出文件；不可用 mock 或仅创建占位文件代替真实后端执行。已有稳定 CLI 时直接复用。
