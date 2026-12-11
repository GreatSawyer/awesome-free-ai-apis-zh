**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# IBM watsonx.ai (Lite plan)

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E4%BF%A1%E7%94%A8%E5%8D%A1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 每月 30 万 token + 每月 20 CUH

IBM 的免费档（「Toolbox playground」/ watsonx.ai Runtime Lite）每月最多包含 30 万个基础模型 token 和 20 个 Capacity Unit Hours。推理走 watsonx REST API，需要 IBM Cloud IAM 令牌以及一个项目或 space ID。（部分细节来自第三方资料；在依赖这些信息之前，请先核对提供商自己的页面。）

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 约每秒 2 次请求（Lite） |
| 每日 / 每月限额 | 每月 30 万 token + 每月 20 CUH |
| 注册 | 需要信用卡（通常不会扣款） |
| 信用卡 | 需要（通常不会扣款） |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | — |
| 原生 base URL | `https://us-south.ml.cloud.ibm.com/ml/v1/text/chat?version=2025-02-11` |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://www.ibm.com/products/watsonx-ai/pricing](https://www.ibm.com/products/watsonx-ai/pricing) |
| 获取 API 密钥 | [https://www.ibm.com/products/watsonx-ai/pricing](https://www.ibm.com/products/watsonx-ai/pricing) |
| 最近核验 | 2026-12-10 |

## 免费模型（5）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Granite 4 H Small | `ibm/granite-4-h-small` | 对话 | 131K | — |
| Llama 3.3 70B Instruct | `meta-llama/llama-3-3-70b-instruct` | 对话 | 131K | — |
| Llama 4 Maverick | `meta-llama/llama-4-maverick-17b-128e-instruct-fp8` | 对话 | 131K | ✅ |
| GPT-OSS 120B | `openai/gpt-oss-120b` | 对话 | 131K | — |
| Mistral Small 3.1 24B | `mistralai/mistral-small-3-1-24b-instruct-2503` | 对话 | 128K | — |

## 快速开始

该提供商使用自己的（非 OpenAI）API，地址为 `https://us-south.ml.cloud.ibm.com/ml/v1/text/chat?version=2025-02-11`。请求格式见[官方文档](https://www.ibm.com/products/watsonx-ai/pricing)，也可以在前面加一层 [LiteLLM](https://docs.litellm.ai)，得到 OpenAI 兼容端点。

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-04 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20IBM%20watsonx.ai%20%28Lite%20plan%29%EF%BC%88https%3A%2F%2Fwww.ibm.com%2Fproducts%2Fwatsonx-ai%2Fpricing%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9A%E8%A7%81%E6%96%87%E6%A1%A3%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E7%BA%A6%E6%AF%8F%E7%A7%92%202%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%88Lite%EF%BC%89%EF%BC%9B%E6%AF%8F%E6%9C%88%2030%20%E4%B8%87%20token%20%2B%20%E6%AF%8F%E6%9C%88%2020%20CUH%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
