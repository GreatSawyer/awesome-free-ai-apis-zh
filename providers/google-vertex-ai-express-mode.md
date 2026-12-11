**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Google Vertex AI express mode (Gemini Enterprise Agent Platform)

![🎁 一次性试用](https://img.shields.io/badge/%E4%B8%80%E6%AC%A1%E6%80%A7%E8%AF%95%E7%94%A8-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 免费档配额访问，不需要账单账号；期限：新的 Google Cloud 用户最多 90 天

Express 模式给新的 Google Cloud 用户一把用于 Vertex AI Gemini 模型的 API 密钥，不需要「账单信息」，在免费档配额内最多 90 天。之后可以添加账单来提高配额。它使用全球端点，不需要项目 ID 或地区。

## 一览

|  |  |
|---|---|
| 类型 | 🎁 一次性试用 |
| 免费内容 | 免费档配额访问，不需要账单账号；期限：新的 Google Cloud 用户最多 90 天 |
| 速率限制 | Gemini 2.5 模型：10 RPM；Gemini 3 模型：动态限额 |
| 每日 / 每月限额 | 免费档配额（按模型） |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | — |
| 原生 base URL | `https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:generateContent` |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) |
| 获取 API 密钥 | [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) |
| 最近核验 | 2026-12-10 |

## 免费模型（5）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` | 对话 | 1M | ✅ |
| Gemini 3 Flash Preview | `gemini-3-flash-preview` | 对话 | 1M | ✅ |
| Gemini 2.5 Pro | `gemini-2.5-pro` | 对话 | 1M | ✅ |
| Gemini 2.5 Flash | `gemini-2.5-flash` | 对话 | 1M | ✅ |
| Gemini 2.5 Flash-Lite | `gemini-2.5-flash-lite` | 对话 | 1M | ✅ |

## 快速开始

该提供商使用自己的（非 OpenAI）API，地址为 `https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:generateContent`。请求格式见[官方文档](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview)，也可以在前面加一层 [LiteLLM](https://docs.litellm.ai)，得到 OpenAI 兼容端点。

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-04 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Google%20Vertex%20AI%20express%20mode%20%28Gemini%20Enterprise%20Agent%20Platform%29%EF%BC%88https%3A%2F%2Fdocs.cloud.google.com%2Fgemini-enterprise-agent-platform%2Fmodels%2Fstart%2Fexpress-mode%2Foverview%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9A%E8%A7%81%E6%96%87%E6%A1%A3%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88Gemini%202.5%20%E6%A8%A1%E5%9E%8B%EF%BC%9A10%20RPM%EF%BC%9BGemini%203%20%E6%A8%A1%E5%9E%8B%EF%BC%9A%E5%8A%A8%E6%80%81%E9%99%90%E9%A2%9D%EF%BC%9B%E5%85%8D%E8%B4%B9%E6%A1%A3%E9%85%8D%E9%A2%9D%EF%BC%88%E6%8C%89%E6%A8%A1%E5%9E%8B%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
