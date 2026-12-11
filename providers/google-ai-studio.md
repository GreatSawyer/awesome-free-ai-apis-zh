**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Google AI Studio

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-8-D97757?style=flat-square)

> 因模型而异（显示在 AI Studio）。免费：Gemini 4 Hydrogen、Gemini 3.x Flash / Flash-Lite 和 Gemma 4；Gemini 3.x Pro 和其他 Gemini 4 模型为付费

Google AI Studio 是 Google 给 Gemini 模型用的免费原型控制台和 API。免费额度覆盖当前的 Flash 家族（Gemini 3.8 Flash、3.6 Flash、3.5 Flash-Lite、3.1 Flash-Lite）、Gemini 3 Flash Preview 和 Gemini 2.5 系列；最新的 Pro 模型（Gemini 3.1 Pro 及之后）只付费。Google 不再在文档里公布免费档每个模型的速率限制，这些数字显示在 AI Studio 里。Gemini 2.5 保留给现有用户，Google 建议新项目用 3.5 Flash-Lite 或 3.8 Flash。免费额度的提示可能被用来改进 Google 产品。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 因模型而异（每个模型的限额现在只在 AI Studio 里显示） |
| 每日 / 每月限额 | 因模型而异（显示在 AI Studio）。免费：Gemini 4 Hydrogen、Gemini 3.x Flash / Flash-Lite 和 Gemma 4；Gemini 3.x Pro 和其他 Gemini 4 模型为付费 |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://generativelanguage.googleapis.com/v1beta/openai` |
| 原生 base URL | `https://generativelanguage.googleapis.com/v1beta` |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://aistudio.google.com/](https://aistudio.google.com/) |
| 获取 API 密钥 | [https://aistudio.google.com/](https://aistudio.google.com/) |
| 最近核验 | 2026-12-10 |

## 免费模型（8）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Gemini 3.8 Flash | `gemini-3.8-flash` | 对话 | 1M | ✅ |
| Gemma 4 26B A4B IT | `gemma-4-26b-a4b-it` | 对话 | 256K | — |
| Gemma 4 31B IT | `gemma-4-31b-it` | 对话 | 256K | — |
| Gemini 3 Flash Preview | `gemini-3-flash-preview` | 对话 | 1M | ✅ |
| Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite` | 对话 | 1M | ✅ |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | 对话 | 1M | ✅ |
| Gemini 3.6 Flash | `gemini-3.6-flash` | 对话 | 1M | ✅ |
| Gemini 4 Hydrogen | `gemini-4-hydrogen` | 对话 | — | ✅ |

## 快速开始

### curl

```bash
export GOOGLE_AI_STUDIO_API_KEY="你的密钥"
curl https://generativelanguage.googleapis.com/v1beta/openai/chat/completions \
  -H "Authorization: Bearer $GOOGLE_AI_STUDIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gemma-4-31b-it", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai", api_key=os.environ["GOOGLE_AI_STUDIO_API_KEY"])
reply = client.chat.completions.create(
    model="gemma-4-31b-it",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-23 | ➖ 模型不再免费 | Google 的答复是「新用户已不可用」（404），并指向 Gemini 3.5 Flash-Lite。 |
| 2026-11-21 | ➖ 模型不再免费 | — |
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➖ 模型不再免费 | 已弃用：现在自动路由到 gemini-3.6-flash，不能再手动选择（ai.google.dev deprecations）。 |
| 2026-10-04 | ➖ 模型不再免费 | 模型 ID 已不在 Gemini API 定价 / 弃用页面中；由 Gemini 3.5–3.8 取代。 |
| 2026-10-04 | ➕ 新增免费模型 | — |

## 核验说明

2026-12-10 在 Gemini API 定价页确认免费档（受支持模型的输入和输出 token 免费）。最新的高级模型（例如 Gemini 4 Carbon、Gemini 4 Neon）写明不在免费档提供；每个模型的配额只在 AI Studio 里显示。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Google%20AI%20Studio%EF%BC%88https%3A%2F%2Faistudio.google.com%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fgenerativelanguage.googleapis.com%2Fv1beta%2Fopenai%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%9B%A0%E6%A8%A1%E5%9E%8B%E8%80%8C%E5%BC%82%EF%BC%88%E6%AF%8F%E4%B8%AA%E6%A8%A1%E5%9E%8B%E7%9A%84%E9%99%90%E9%A2%9D%E7%8E%B0%E5%9C%A8%E5%8F%AA%E5%9C%A8%20AI%20Studio%20%E9%87%8C%E6%98%BE%E7%A4%BA%EF%BC%89%EF%BC%9B%E5%9B%A0%E6%A8%A1%E5%9E%8B%E8%80%8C%E5%BC%82%EF%BC%88%E6%98%BE%E7%A4%BA%E5%9C%A8%20AI%20Studio%EF%BC%89%E3%80%82%E5%85%8D%E8%B4%B9%EF%BC%9AGemini%204%20Hydrogen%E3%80%81Gemini%203.x%20Flash%20%2F%20Flash-Lite%20%E5%92%8C%20Gemma%204%EF%BC%9BGemini%203.x%20Pro%20%E5%92%8C%E5%85%B6%E4%BB%96%20Gemini%204%20%E6%A8%A1%E5%9E%8B%E4%B8%BA%E4%BB%98%E8%B4%B9%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
