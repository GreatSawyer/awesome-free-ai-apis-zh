<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🧪 示例

可运行、尽量小、不依赖框架。每个文件开头都写了它需要哪把免费密钥。

| 文件 | 做什么 | 需要 |
|---|---|---|
| [`python/basic.py`](python/basic.py) | 尽可能小的一次调用 | `GROQ_API_KEY` |
| [`python/streaming.py`](python/streaming.py) | 边到边输出 token | `GEMINI_API_KEY` |
| [`python/failover.py`](python/failover.py) | 在 6 家免费提供商之间**自动故障转移**（429 / 5xx / 超时） | 你有的任意密钥（有一家完全不需要） |
| [`python/embeddings.py`](python/embeddings.py) | 免费嵌入 + 一个很小的语义搜索 | 什么都不用（OVH 匿名）或 `OVH_API_KEY` |
| [`node/basic.mjs`](node/basic.mjs) | Node.js 里尽可能小的一次调用 | `OPENROUTER_API_KEY` |
| [`curl.sh`](curl.sh) | 从终端打几家提供商 | 你有的任意密钥 |
| [`claude-code/settings.free.json`](claude-code/settings.free.json) | 让 Claude Code 用一家免费的 Anthropic 兼容提供商 | 一把免费的 Z.AI 密钥 |
| [`claude-code/litellm-config.yaml`](claude-code/litellm-config.yaml) | 一个本地端点、四家免费提供商、故障转移，可在 Claude Code 里用 | 你有的任意密钥 |

```bash
pip install openai
export GROQ_API_KEY=...                  # 免费领取：providers/groq.md
python examples/python/basic.py
```

> [!TIP]
> 把密钥放进 `.env`，用 `set -a; source .env; set +a` 加载。`.env` 已经在 `.gitignore` 里：绝不要提交密钥。

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
