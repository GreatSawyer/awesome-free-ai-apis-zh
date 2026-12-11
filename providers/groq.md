**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Groq

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> gpt-oss / Qwen 上每天 1,000 次请求、每天 20 万 token（因模型而异）

GroqCloud 在 Groq 的 LPU 芯片上运行开源模型，是目前最快的推理之一。免费的 Developer 方案不需要信用卡：GPT-OSS 120B/20B 和 Qwen3.8 27B 为每分钟 30 次请求、每天 1,000 次，另外还有用于语音转文字的 Whisper。较旧的 Llama 3.x 模型和 Compound 已在 2026 年 8 月和 9 月停用。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 30 RPM；多数对话模型 8K TPM（因模型而异） |
| 每日 / 每月限额 | gpt-oss / Qwen 上每天 1,000 次请求、每天 20 万 token（因模型而异） |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.groq.com/openai/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://console.groq.com/](https://console.groq.com/) |
| 获取 API 密钥 | [https://console.groq.com/](https://console.groq.com/) |
| 最近核验 | 2026-12-10 |

## 免费模型（6）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GPT-OSS 120B | `openai/gpt-oss-120b` | 对话 | 131K | — |
| Qwen3.8 27B | `qwen/qwen3.8-27b` | 对话 | 131K | — |
| Whisper Large v3 | `whisper-large-v3` | 转写 | — | — |
| Whisper Large v3 Turbo | `whisper-large-v3-turbo` | 转写 | — | — |
| GPT-OSS 20B | `openai/gpt-oss-20b` | 对话 | 131K | — |
| GPT-OSS Safeguard 20B | `openai/gpt-oss-safeguard-20b` | 内容审核 | 131K | — |

## 快速开始

### curl

```bash
export GROQ_API_KEY="你的密钥"
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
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
| 2026-10-21 | ➖ 模型不再免费 | Groq 现在只向 Enterprise 客户提供 MiniMax M2.7（官方模型页，Oct 21 2026）。 |
| 2026-10-13 | ➖ 模型不再免费 | 已被 Groq 弃用（console.groq.com/docs/deprecations）；不在当前模型列表中。 |
| 2026-10-04 | ➖ 模型不再免费 | Groq 于 September 14, 2026 弃用；由 Qwen3.8 27B 取代。 |
| 2026-10-04 | ➕ 新增免费模型 | — |
| 2026-08-19 | ➖ 模型不再免费 | Groq 于 2026-08-16 正式弃用并关闭（经 console.groq.com/docs/deprecations 确认）。替代：openai/gpt-oss-20b 和 openai/gpt-oss-120b / qwen/qwen3.6-27b。 |

## 核验说明

速率限制文档页可以打开，并描述了 RPM/RPD/TPM/TPD 限额，但免费方案的确切数字只在登录后的控制台可见，因此 30 RPM / 1,000 RPD 未能独立确认。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Groq%EF%BC%88https%3A%2F%2Fconsole.groq.com%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.groq.com%2Fopenai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%8830%20RPM%EF%BC%9B%E5%A4%9A%E6%95%B0%E5%AF%B9%E8%AF%9D%E6%A8%A1%E5%9E%8B%208K%20TPM%EF%BC%88%E5%9B%A0%E6%A8%A1%E5%9E%8B%E8%80%8C%E5%BC%82%EF%BC%89%EF%BC%9Bgpt-oss%20%2F%20Qwen%20%E4%B8%8A%E6%AF%8F%E5%A4%A9%201%2C000%20%E6%AC%A1%E8%AF%B7%E6%B1%82%E3%80%81%E6%AF%8F%E5%A4%A9%2020%20%E4%B8%87%20token%EF%BC%88%E5%9B%A0%E6%A8%A1%E5%9E%8B%E8%80%8C%E5%BC%82%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
