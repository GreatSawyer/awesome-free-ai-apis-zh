**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Cloudflare Workers AI

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-16-D97757?style=flat-square)

> 每天 10,000 neurons

在 Cloudflare 的全球网络上运行开源模型。Workers AI 对每个账号（免费和付费方案都算）每天包含 10,000 个免费 neurons，不需要信用卡，在整个目录里共用：DeepSeek V4.1 Flash、Qwen3.8 27B、GLM-5.3 Flash、Kimi K2.6、GPT-OSS、Gemma 4、Llama 等。请求需要把你的账号 ID 放进 URL。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 因模型而异 |
| 每日 / 每月限额 | 每天 10,000 neurons |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` |
| 原生 base URL | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/` |
| Anthropic 兼容 URL | — |
| 额外设置 | Cloudflare 账号 ID（写进 base URL） |
| 网站 | [https://dash.cloudflare.com/](https://dash.cloudflare.com/) |
| 获取 API 密钥 | [https://dash.cloudflare.com/](https://dash.cloudflare.com/) |
| 最近核验 | 2026-12-10 |

## 免费模型（16）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| FLUX.2 Dev (image) | `@cf/black-forest-labs/flux-2-dev` | 图像 | — | — |
| Whisper Large v3 Turbo | `@cf/openai/whisper-large-v3-turbo` | 转写 | — | — |
| EuroLLM 9B | `@cf/utter-project/eurollm-9b-it` | 对话 | 32K | — |
| Apertus v1.5 8B | `@cf/swiss-ai/apertus-v1.5-8b` | 对话 | 262K | — |
| Granite 4.0 H Micro | `@cf/ibm-granite/granite-4.0-h-micro` | 对话 | 131K | — |
| Gemma SEA-LION v4 27B | `@cf/aisingapore/gemma-sea-lion-v4-27b-it` | 对话 | 128K | — |
| Qwen2.5 Coder 32B | `@cf/qwen/qwen2.5-coder-32b-instruct` | 对话 | 32K | — |
| Llama 3.2 11B Vision | `@cf/meta/llama-3.2-11b-vision-instruct` | 对话 | 128K | ✅ |
| Llama 3.3 70B Instruct (fp8 fast) | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | 对话 | 24K | — |
| Qwen3.8 27B | `@cf/qwen/qwen3.8-27b` | 对话 | 262K | — |
| GLM 4.7 Flash | `@cf/zai-org/glm-4.7-flash` | 对话 | 131K | — |
| Mistral Small 3.1 24B | `@cf/mistralai/mistral-small-3.1-24b-instruct` | 对话 | 128K | — |
| Gemma 4 26B A4B | `@cf/google/gemma-4-26b-a4b-it` | 对话 | 256K | — |
| Llama 4 Scout 17B | `@cf/meta/llama-4-scout-17b-16e-instruct` | 对话 | 131K | ✅ |
| GPT OSS 20B | `@cf/openai/gpt-oss-20b` | 对话 | 128K | — |
| GPT OSS 120B | `@cf/openai/gpt-oss-120b` | 对话 | 128K | — |

## 快速开始

### curl

```bash
export CLOUDFLARE_WORKERS_AI_API_KEY="你的密钥"
curl https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1/chat/completions \
  -H "Authorization: Bearer $CLOUDFLARE_WORKERS_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "@cf/openai/gpt-oss-120b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1", api_key=os.environ["CLOUDFLARE_WORKERS_AI_API_KEY"])
reply = client.chat.completions.create(
    model="@cf/openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-12-04 | ➖ 模型不再免费 | Cloudflare 于 2026 年 11 月 20 日停用该模型（请求现在会以 HTTP 410「Model has been deprecated」失败）。 |
| 2026-11-18 | ➖ 模型不再免费 | Cloudflare 的 Workers AI 定价页现在把它列在需要付费账单方式的模型中，因此没有信用卡的免费账号已不能使用。 |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➖ 模型不再免费 | Cloudflare 将该模型标为不可用（-fp8 变体仍在）（Oct 21 2026）。 |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➖ 模型不再免费 | Cloudflare 于 2025-10-01 弃用（Workers AI 变更记录）。 |
| 2026-10-04 | ➕ 新增免费模型 | — |

## 核验说明

2026-12-10 确认：Workers 免费方案包含每天 10,000 Neurons。若干模型已停用或改为付费（见免费额度变更表）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Cloudflare%20Workers%20AI%EF%BC%88https%3A%2F%2Fdash.cloudflare.com%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.cloudflare.com%2Fclient%2Fv4%2Faccounts%2F%7Baccount_id%7D%2Fai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%9B%A0%E6%A8%A1%E5%9E%8B%E8%80%8C%E5%BC%82%EF%BC%9B%E6%AF%8F%E5%A4%A9%2010%2C000%20neurons%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
