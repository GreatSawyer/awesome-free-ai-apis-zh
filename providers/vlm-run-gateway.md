**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# VLM Run Gateway

![🎁 一次性试用](https://img.shields.io/badge/%E4%B8%80%E6%AC%A1%E6%80%A7%E8%AF%95%E7%94%A8-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 注册送 100 免费积分（约 1 美元，每积分 0.01 美元）；期限：一次性，之后按量付费

面向视觉、文字识别和语言模型的 OpenAI 兼容网关。调用可以匿名进行（不带 Authorization 头，或使用「Bearer vlmrun」），受每 IP 限额约束。免费账号额外有 100 积分（大约 1 美元）和更高的速率限制。每次调用仍按 token 或图像计价，最低 0.001 美元。

## 一览

|  |  |
|---|---|
| 类型 | 🎁 一次性试用 |
| 免费内容 | 注册送 100 免费积分（约 1 美元，每积分 0.01 美元）；期限：一次性，之后按量付费 |
| 速率限制 | 匿名：每 IP 每分钟 10 次、每小时 30 次；有免费密钥：每分钟 240 次、每小时 10,000 次 |
| 每日 / 每月限额 | 匿名：每 IP 每天 100 次请求 |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://gateway.vlm.run/v1/openai` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://docs.vlm.run/gateway/rate-limits](https://docs.vlm.run/gateway/rate-limits) |
| 获取 API 密钥 | [https://docs.vlm.run/gateway/rate-limits](https://docs.vlm.run/gateway/rate-limits) |
| 最近核验 | 2026-12-10 |

## 免费模型（5）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Qwen3.8 27B | `qwen/qwen3.8-27b` | 对话 | 168K | — |
| Gemma 4 26B A4B IT | `google/gemma4-26b-a4b-it` | 对话 | 82K | — |
| Qwen3.5 0.8B | `qwen/qwen3.5-0.8b` | 对话 | 82K | — |
| DiffusionGemma 26B A4B | `google/diffusiongemma-26b-a4b-it` | 对话 | 82K | — |
| GLM OCR | `zai-org/glm-ocr` | 文字识别 | 8K | — |

## 快速开始

### curl

```bash
export VLM_RUN_GATEWAY_API_KEY="你的密钥"
curl https://gateway.vlm.run/v1/openai/chat/completions \
  -H "Authorization: Bearer $VLM_RUN_GATEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.8-27b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://gateway.vlm.run/v1/openai", api_key=os.environ["VLM_RUN_GATEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-04 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20VLM%20Run%20Gateway%EF%BC%88https%3A%2F%2Fdocs.vlm.run%2Fgateway%2Frate-limits%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fgateway.vlm.run%2Fv1%2Fopenai%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%8C%BF%E5%90%8D%EF%BC%9A%E6%AF%8F%20IP%20%E6%AF%8F%E5%88%86%E9%92%9F%2010%20%E6%AC%A1%E3%80%81%E6%AF%8F%E5%B0%8F%E6%97%B6%2030%20%E6%AC%A1%EF%BC%9B%E6%9C%89%E5%85%8D%E8%B4%B9%E5%AF%86%E9%92%A5%EF%BC%9A%E6%AF%8F%E5%88%86%E9%92%9F%20240%20%E6%AC%A1%E3%80%81%E6%AF%8F%E5%B0%8F%E6%97%B6%2010%2C000%20%E6%AC%A1%EF%BC%9B%E5%8C%BF%E5%90%8D%EF%BC%9A%E6%AF%8F%20IP%20%E6%AF%8F%E5%A4%A9%20100%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
