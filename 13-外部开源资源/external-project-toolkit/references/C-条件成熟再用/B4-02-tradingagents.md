# 第四批 02 · TradingAgents：多 agent 模拟一家交易公司

- 来源：[TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)
- 核对：2026-11-02，上游 `main`（提交 `c4544913a14ed3df5f1ed7b9e8483270ce20682a`）的 README；只看文档，未安装、未运行。
- 类型：Python 多 agent 研究框架（LangGraph）。C-条件成熟再用；接入成本：高。
- 许可证：Apache-2.0
- 论文：arXiv 2412.20138

## 这是什么

把一个交易公司的角色分工写成图：基本面／情绪／新闻／技术面分析师并行出报告，多空双方辩论，交易员给出可执行决策，风控和组合经理收口。回测按「每个决策只用当日之前公开的数据」对齐时间口径，决策只按最终收盘价计分，并会记下每次运行的设置。

**它不是一个 Skill，也没有 `SKILL.md`。** 是一份要装 Python 依赖、配 LLM 凭据、连市场数据源才能跑起来的框架；上游自己写明是研究框架，不是投资建议。

## 为什么放在 C 档

- 要真金白银的接口才有意义，而本库现有项目（小程序、桌面工具、双语 PDF、审计对账、游戏素材）没有一个需要它。
- 依赖不轻：LLM provider 凭据（或 ChatGPT Plus／Pro 登录）、Alpha Vantage／FRED／Polymarket／Yahoo／SEC EDGAR 等数据源，任何一个缺凭据就会退化。
- 时间口径与计分规则是它的核心卖点，验证成本高于「读论文＋读代码」的收益。

真正可用的场合：你要研究多 agent 怎么分工、怎么防 look-ahead 泄漏，或者要做一份「agent 协作如何落进金融流程」的说明。这时读它的 `agents/`、`backtest` 与 point-in-time 校验代码，比跑它更划算。

## 接入前提

- Python 环境＋`requirements.txt`；上游发布 wheel 与 Docker Compose 两条路。
- 至少两个不同 tier 的模型 API（分析师和管理者可分别配 provider）。
- 市场数据源的 key 与调用额度。
- 首次运行只回测一只票、一天，别直接铺时间网格。

## 可复制调用

> 不要把它当选股工具。用它研究「多 agent 如何做角色隔离、如何保证只用历史可见数据」，把结论写成流程约束，再落到我自己的工具项目里。

## 建议验收

1. 单票单日跑通，报告里能看到每个 agent 的输入边界。
2. 故意把日期往前挪，确认回测不会读到当日之后的数据。
3. 记录实际 token 与 API 花费——这类框架的成本主要在这一项。
