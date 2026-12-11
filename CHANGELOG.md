# 变更记录

仓库本身的变化。免费额度的变化（新提供商、模型改为付费、额度结束）见 [changelog/free-tier-changes.md](changelog/free-tier-changes.md)。

## 2026-12-10：发布

- 89 家已核验提供商（32 家永久免费额度、29 家积分会续期、28 家一次性试用）和 458 条免费模型路线，另有 10 个本地运行器
- 每家提供商一页：限额、注册门槛、base URL、每一个免费模型 ID，以及 curl、Python 和 Claude Code 片段
- 11 家新提供商已在其官方页面核验：AnyAPI、NovAI、Synap、BlockRun、Merkium、Munito AI、Logfare、BeatAPI、KRAFTON Raon、Mixedbread、Wallaby
- 移除了发放自己并不拥有的闭源模型的提供商（AetherComputee）；UnoRouter 因同样原因被拒绝
- 指南：快速开始、如何选择提供商、用免费模型跑 Claude Code、编程工具、框架、故障转移与速率限制、隐私与商用、常见问题
- 可运行示例，包括自动故障转移客户端，以及一份给 Claude Code 用的 LiteLLM 配置
- 数据在 `data/*.json`，生成器（`scripts/build.py`）、校验器、端点检查器，以及带每月链接检查的 CI
- Claude Code 斜杠命令：`/find-free-model`、`/setup-provider`、`/compare`、`/verify-provider`、`/add-provider`
