**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# FreeInference

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 没有公布每日上限

FreeInference 是哈佛 SEAS 的 MadSys Lab 运营的免费 LLM API，同时兼容 OpenAI 和 Anthropic，供开源、研究和教育使用。用邮箱注册，不需要信用卡。免费账号可以使用 GLM-5.3 Flash、DeepSeek V4 Flash、MiniMax M3 和 Qwen3.6 35B（较大模型有 100 万上下文），以及 bge-m3 嵌入。配额被描述为「宽裕」，但没有公布，而且请求可能因研究而被记录（实验室发表过匿名化的智能体轨迹）。它有原生 Anthropic 端点，所以不用代理就能配合 Claude Code。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 未公布（「配额宽裕」；被限速时返回 HTTP 429） |
| 每日 / 每月限额 | 没有公布每日上限 |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://freeinference.org/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | `https://freeinference.org/anthropic` |
| 额外设置 | 无 |
| 网站 | [https://freeinference.org](https://freeinference.org) |
| 获取 API 密钥 | [https://freeinference.org](https://freeinference.org) |
| 最近核验 | 2026-12-10 |

## 免费模型（3）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| DeepSeek V4 Flash | `deepseek-v4-flash` | 对话 | 1M | — |
| Qwen3.6 35B A3B | `qwen3.6-35b` | 对话 | — | — |
| BGE-M3 (embeddings) | `bge-m3` | 嵌入 | 8K | — |

## 快速开始

### curl

```bash
export FREEINFERENCE_API_KEY="你的密钥"
curl https://freeinference.org/v1/chat/completions \
  -H "Authorization: Bearer $FREEINFERENCE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4-flash", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://freeinference.org/v1", api_key=os.environ["FREEINFERENCE_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code（原生 Anthropic 端点）

```bash
export ANTHROPIC_BASE_URL="https://freeinference.org/anthropic"
export ANTHROPIC_AUTH_TOKEN="$FREEINFERENCE_API_KEY"
export ANTHROPIC_MODEL="deepseek-v4-flash"
export ANTHROPIC_SMALL_FAST_MODEL="deepseek-v4-flash"
claude
```

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-28 | ➖ 模型不再免费 | FreeInference 已不再免费提供。 |
| 2026-11-04 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20FreeInference%EF%BC%88https%3A%2F%2Ffreeinference.org%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Ffreeinference.org%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%9C%AA%E5%85%AC%E5%B8%83%EF%BC%88%E3%80%8C%E9%85%8D%E9%A2%9D%E5%AE%BD%E8%A3%95%E3%80%8D%EF%BC%9B%E8%A2%AB%E9%99%90%E9%80%9F%E6%97%B6%E8%BF%94%E5%9B%9E%20HTTP%20429%EF%BC%89%EF%BC%9B%E6%B2%A1%E6%9C%89%E5%85%AC%E5%B8%83%E6%AF%8F%E6%97%A5%E4%B8%8A%E9%99%90%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
