**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Vercel AI Gateway

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-10-D97757?style=flat-square)

> 每月 5 美元；期限：按月（一旦购买 AI Gateway 积分即停止）

面向数百个模型的统一 OpenAI 兼容 API，不加 token 差价。每个 Vercel 团队每月得到 5 美元免费积分，可用于符合免费档条件的模型，但每个模型的速率限制更低；少数模型（Nemotron 3.5 Lightning free、Beam free）标价为 0 美元。一旦购买 AI Gateway 积分，团队就转入付费档，每月免费积分停止。

> [!WARNING]
> - 上次核验时，部分列出的模型 ID 不在该提供商的公开模型列表中。请用你的密钥调用 `GET /models`，查看当前实际上线的模型。

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 每月 5 美元；期限：按月（一旦购买 AI Gateway 积分即停止） |
| 速率限制 | 每个模型的限额低于付费档（超出返回 429） |
| 每日 / 每月限额 | 每月 5 美元积分；仅限符合免费档条件的模型 |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://ai-gateway.vercel.sh/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://vercel.com/ai-gateway](https://vercel.com/ai-gateway) |
| 获取 API 密钥 | [https://vercel.com/ai-gateway](https://vercel.com/ai-gateway) |
| 最近核验 | 2026-12-10 |

## 免费模型（10）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Nemotron 3.5 Lightning (free) | `nvidia/nemotron-3.5-lightning-free` | 对话 | 1M | — |
| Llama 3.3 70B | `meta/llama-3.3-70b` | 对话 | 128K | — |
| MiniMax M3.1 Flash | `minimax/minimax-m3.1-flash` | 对话 | 1M | — |
| GLM-4.7 Flash | `zai/glm-4.7-flash` | 对话 | 200K | — |
| Gemini 2.5 Flash | `google/gemini-2.5-flash` | 对话 | 1M | ✅ |
| GPT-OSS 120B | `openai/gpt-oss-120b` | 对话 | 128K | — |
| Beam 1.0 (free) | `reflection/beam-free` | 对话 | 1M | — |
| Ampersand v0.1 | `humansand/ampersand-v0.1` | 对话 | 1M | — |
| Recursive Flint v1.0 | `recursive/flint-v1.0` | 对话 | 262K | — |
| Glyph Cluster | `stealth/glyph-cluster` | 对话 | 256K | — |

## 快速开始

### curl

```bash
export VERCEL_AI_GATEWAY_API_KEY="你的密钥"
curl https://ai-gateway.vercel.sh/v1/chat/completions \
  -H "Authorization: Bearer $VERCEL_AI_GATEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://ai-gateway.vercel.sh/v1", api_key=os.environ["VERCEL_AI_GATEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-04 | 🆕 新增免费提供商 | — |

## 核验说明

模型列表核验：公开模型列表中，列出的 10 个模型有 2 个未找到（reflection/beam-free、recursive/flint-v1.0）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Vercel%20AI%20Gateway%EF%BC%88https%3A%2F%2Fvercel.com%2Fai-gateway%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fai-gateway.vercel.sh%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%AF%8F%E4%B8%AA%E6%A8%A1%E5%9E%8B%E7%9A%84%E9%99%90%E9%A2%9D%E4%BD%8E%E4%BA%8E%E4%BB%98%E8%B4%B9%E6%A1%A3%EF%BC%88%E8%B6%85%E5%87%BA%E8%BF%94%E5%9B%9E%20429%EF%BC%89%EF%BC%9B%E6%AF%8F%E6%9C%88%205%20%E7%BE%8E%E5%85%83%E7%A7%AF%E5%88%86%EF%BC%9B%E4%BB%85%E9%99%90%E7%AC%A6%E5%90%88%E5%85%8D%E8%B4%B9%E6%A1%A3%E6%9D%A1%E4%BB%B6%E7%9A%84%E6%A8%A1%E5%9E%8B%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
