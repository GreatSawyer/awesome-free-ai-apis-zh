**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# OVH AI Endpoints

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-26-D97757?style=flat-square)

> 未说明

OVHcloud 的 AI Endpoints，目前处于 Beta。可以访问托管在欧洲的开源模型，包括 Qwen3Guard、音频和图像生成模型。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 匿名免费为每 IP 每模型 2 RPM；有密钥（按量付费）为 400 RPM |
| 每日 / 每月限额 | 未说明 |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://endpoints.ai.cloud.ovh.net/](https://endpoints.ai.cloud.ovh.net/) |
| 获取 API 密钥 | [https://endpoints.ai.cloud.ovh.net/](https://endpoints.ai.cloud.ovh.net/) |
| 最近核验 | 2026-12-10 |

## 免费模型（26）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GPT OSS 120B | `gpt-oss-120b` | 对话 | 128K | — |
| BGE-M3 (embeddings) | `bge-m3` | 嵌入 | 8K | — |
| Whisper Large v3 Turbo | `whisper-large-v3-turbo` | 转写 | — | — |
| Qwen2.5 VL 72B Instruct | `Qwen2.5-VL-72B-Instruct` | 对话 | 32K | ✅ |
| Mistral Small 3.2 24B | `Mistral-Small-3.2-24B-Instruct-2506` | 对话 | 128K | — |
| Llama 3.3 70B Instruct | `Meta-Llama-3_3-70B-Instruct` | 对话 | 128K | — |
| GPT OSS 20B | `gpt-oss-20b` | 对话 | 128K | — |
| Qwen3.5 9B | `Qwen3.5-9B` | 对话 | — | — |
| Qwen3.5 397B A17B | `Qwen3.5-397B-A17B` | 对话 | — | — |
| Qwen3.6 27B | `Qwen3.6-27B` | 对话 | — | — |
| Qwen3.8 27B | `Qwen3.8-27B` | 对话 | — | — |
| Qwen3Guard-Gen-0.6B (Beta) | `Qwen3Guard-Gen-0.6B` | 内容审核 | 32K | — |
| Qwen3Guard-Gen-8B (Beta) | `Qwen3Guard-Gen-8B` | 内容审核 | 32K | — |
| stable-diffusion-xl-base-v10 | `stable-diffusion-xl-base-v10` | 图像 | — | — |
| nvr-tts-es-es | `nvr-tts-es-es` | 语音 | — | — |
| nvr-tts-de-de | `nvr-tts-de-de` | 语音 | — | — |
| nvr-tts-en-us | `nvr-tts-en-us` | 语音 | — | — |
| nvr-tts-it-it | `nvr-tts-it-it` | 语音 | — | — |
| DeepSeek V4.1 Flash 1017 | `DeepSeek-V4.1-Flash-1017` | 对话 | 1.1M | — |
| Qwen3.6 35B A3B | `qwen3.6-35b-a3b` | 对话 | 262K | — |
| Gemma 4 26B A4B | `gemma-4-26b-a4b` | 对话 | 262K | — |
| Qwen3 VL 30B A3B | `qwen3-vl-30b-a3b` | 对话 | 33K | ✅ |
| Nemotron 3 Nano 30B | `nemotron3-nano-30b` | 对话 | 262K | — |
| Nemotron 3 Nano Omni 30B | `nemotron3-omni-30b` | 对话 | 131K | ✅ |
| Laguna XS 2.1 | `laguna-xs-2.1` | 对话 | 131K | — |
| Solaria 3 | `solaria-3` | 对话 | — | — |

## 快速开始

### curl

```bash
export OVH_AI_ENDPOINTS_API_KEY="你的密钥"
curl https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions \
  -H "Authorization: Bearer $OVH_AI_ENDPOINTS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://oai.endpoints.kepler.ai.cloud.ovh.net/v1", api_key=os.environ["OVH_AI_ENDPOINTS_API_KEY"])
reply = client.chat.completions.create(
    model="gpt-oss-120b",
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
| 2026-10-04 | ➕ 新增免费模型 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20OVH%20AI%20Endpoints%EF%BC%88https%3A%2F%2Fendpoints.ai.cloud.ovh.net%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Foai.endpoints.kepler.ai.cloud.ovh.net%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%8C%BF%E5%90%8D%E5%85%8D%E8%B4%B9%E4%B8%BA%E6%AF%8F%20IP%20%E6%AF%8F%E6%A8%A1%E5%9E%8B%202%20RPM%EF%BC%9B%E6%9C%89%E5%AF%86%E9%92%A5%EF%BC%88%E6%8C%89%E9%87%8F%E4%BB%98%E8%B4%B9%EF%BC%89%E4%B8%BA%20400%20RPM%EF%BC%9B%E6%9C%AA%E8%AF%B4%E6%98%8E%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
