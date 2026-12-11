**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# OpenRouter

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-14-D97757?style=flat-square)

> 每天 50 次请求（充值 10 美元后最多 1000 次）

OpenRouter 是放在数百个模型前面的单一 OpenAI 兼容 API。id 以 :free 结尾的模型不收费：每分钟 20 次、每天 50 次请求；一旦买过至少 10 美元积分，就变成每天 1,000 次。免费名单经常轮换；有些免费模型公布了结束日期（Poolside Laguna S/XS 2.1 免费：2026 年 10 月 31 日）。

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 每分钟 20 次请求 |
| 每日 / 每月限额 | 每天 50 次请求（充值 10 美元后最多 1000 次） |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://openrouter.ai/api/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | `https://openrouter.ai/api` |
| 额外设置 | 无 |
| 网站 | [https://openrouter.ai/](https://openrouter.ai/) |
| 获取 API 密钥 | [https://openrouter.ai/](https://openrouter.ai/) |
| 最近核验 | 2026-12-10 |

## 免费模型（14）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Gemma 4 31B IT | `google/gemma-4-31b-it:free` | 对话 | 262K | — |
| NVIDIA Nemotron 3 Ultra | `nvidia/nemotron-3-ultra-550b-a55b:free` | 对话 | 1M | — |
| Recursive Flint v1.0 (free) | `recursive/flint-v1.0:free` | 对话 | 262K | — |
| Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl:free` | 对话 | 1M | ✅ |
| Nemotron 3 Nano Omni 30B A3B Reasoning | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 对话 | 256K | ✅ |
| Gemma 4 26B A4B IT | `google/gemma-4-26b-a4b-it:free` | 对话 | 262K | — |
| Cohere North Mini Code | `cohere/north-mini-code:free` | 对话 | 256K | — |
| Dots3-Note Preview | `dots-studio/dots-3-note-preview:free` | 对话 | 512K | — |
| NVIDIA Nemotron 3.5 Lightning | `nvidia/nemotron-3.5-lightning:free` | 对话 | 1M | — |
| ERNIE 5.5 Flash Preview | `baidu/ernie-5.5-flash-preview:free` | 对话 | 1M | — |
| Ling 3.2 Flash | `inclusionai/ling-3.2-flash:free` | 对话 | 1.1M | — |
| LFM3 1.7B | `liquid/lfm-3-1.7b:free` | 对话 | 262K | — |
| Particle-1 | `particle-ai/particle-1:free` | 对话 | 1.1M | — |
| Inkling 2 Small | `thinkingmachines/inkling-2-small:free` | 视频 | 1.1M | — |

## 快速开始

### curl

```bash
export OPENROUTER_API_KEY="你的密钥"
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "google/gemma-4-31b-it:free", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
reply = client.chat.completions.create(
    model="google/gemma-4-31b-it:free",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code（原生 Anthropic 端点）

```bash
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY"
export ANTHROPIC_MODEL="google/gemma-4-31b-it:free"
export ANTHROPIC_SMALL_FAST_MODEL="google/gemma-4-31b-it:free"
claude
```

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-18 | ➖ 模型不再免费 | 已不在免费列表中（已对照 OpenRouter 自己的模型目录核验）。 |
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | ➖ 模型不再免费 | 免费的 :free 变体已不在 OpenRouter 的公开模型列表中，只剩下付费版本。来源：https://openrouter.ai/api/v1/models（核验于 2026-11-04） |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➖ 模型不再免费 | — |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➖ 模型不再免费 | :free 变体已从 OpenRouter 移除（实时 /api/v1/models，Oct 13 2026）。 |
| 2026-10-13 | ➕ 新增免费模型 | — |

## 核验说明

2026-12-10 在官方限额页确认：「:free」模型限制为每分钟 20 次请求、每天 50 次（一旦买过至少 10 美元积分，则为每天 1,000 次）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20OpenRouter%EF%BC%88https%3A%2F%2Fopenrouter.ai%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fopenrouter.ai%2Fapi%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%AF%8F%E5%88%86%E9%92%9F%2020%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%9B%E6%AF%8F%E5%A4%A9%2050%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%88%E5%85%85%E5%80%BC%2010%20%E7%BE%8E%E5%85%83%E5%90%8E%E6%9C%80%E5%A4%9A%201000%20%E6%AC%A1%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
