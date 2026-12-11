**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Voyage AI (embeddings & rerankers)

![🎁 一次性试用](https://img.shields.io/badge/%E4%B8%80%E6%AC%A1%E6%80%A7%E8%AF%95%E7%94%A8-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> 每个模型前 2 亿 token 免费（voyage-4 家族、rerank-2.5）；领域模型为 5000 万；期限：每个账号每个模型一次性

Voyage AI 给每个账号在其当前每个嵌入和重排序模型上的前 2 亿 token 免费（金融 / 法律 / 多语言模型为 5000 万），多模态另有 1500 亿像素。注意：只有嵌入和重排序，没有对话。这些免费 token 不适用于 Batch API。

## 一览

|  |  |
|---|---|
| 类型 | 🎁 一次性试用 |
| 免费内容 | 每个模型前 2 亿 token 免费（voyage-4 家族、rerank-2.5）；领域模型为 5000 万；期限：每个账号每个模型一次性 |
| 速率限制 | 添加支付方式之前会降低（Tier 1 = 2000 RPM，200 万–1600 万 TPM） |
| 每日 / 每月限额 | 按 token |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.voyageai.com/v1` |
| 原生 base URL | `https://api.voyageai.com/v1/embeddings` |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://docs.voyageai.com/docs/pricing](https://docs.voyageai.com/docs/pricing) |
| 获取 API 密钥 | [https://docs.voyageai.com/docs/pricing](https://docs.voyageai.com/docs/pricing) |
| 最近核验 | 2026-12-10 |

## 免费模型（6）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Voyage 4 Large | `voyage-4-large` | 嵌入 | — | — |
| Voyage 4 | `voyage-4` | 嵌入 | — | — |
| Voyage 4 Lite | `voyage-4-lite` | 嵌入 | — | — |
| Voyage Code 3 | `voyage-code-3` | 嵌入 | — | — |
| Rerank 2.5 | `rerank-2.5` | 重排序 | — | — |
| Voyage Multimodal 3.5 | `voyage-multimodal-3.5` | 嵌入 | — | — |

## 快速开始

### curl

```bash
export VOYAGE_AI_API_KEY="你的密钥"
curl https://api.voyageai.com/v1/chat/completions \
  -H "Authorization: Bearer $VOYAGE_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "MODEL_ID", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.voyageai.com/v1", api_key=os.environ["VOYAGE_AI_API_KEY"])
reply = client.chat.completions.create(
    model="MODEL_ID",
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

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Voyage%20AI%20%28embeddings%20%26%20rerankers%29%EF%BC%88https%3A%2F%2Fdocs.voyageai.com%2Fdocs%2Fpricing%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.voyageai.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%B7%BB%E5%8A%A0%E6%94%AF%E4%BB%98%E6%96%B9%E5%BC%8F%E4%B9%8B%E5%89%8D%E4%BC%9A%E9%99%8D%E4%BD%8E%EF%BC%88Tier%201%20%3D%202000%20RPM%EF%BC%8C200%20%E4%B8%87%E2%80%931600%20%E4%B8%87%20TPM%EF%BC%89%EF%BC%9B%E6%8C%89%20token%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
