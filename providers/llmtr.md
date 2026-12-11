**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# LLMTR

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-9-D97757?style=flat-square)

> 按模型的每日额度（例如带日期的预览版每天 20 万 token）

土耳其的 OpenAI 兼容网关。其条款写明，免费对话模型「可以在任何充值之前，用余额为零的新账号调用」。付费使用是预付费，充值时抽取 8% 的差价。不需要密钥的 /v1/models 目录把这些模型标为 0 美元。（部分细节来自第三方资料；在依赖这些信息之前，请先核对提供商自己的页面。）

> [!WARNING]
> - 上次核验时，部分列出的模型 ID 不在该提供商的公开模型列表中。请用你的密钥调用 `GET /models`，查看当前实际上线的模型。

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 未公布；账号注册后的前 24 小时额度更低 |
| 每日 / 每月限额 | 按模型的每日额度（例如带日期的预览版每天 20 万 token） |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://llmtr.com/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://llmtr.com/en/terms](https://llmtr.com/en/terms) |
| 获取 API 密钥 | [https://llmtr.com/en/terms](https://llmtr.com/en/terms) |
| 最近核验 | 2026-12-10 |

## 免费模型（9）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Nemotron 3 Ultra 550B | `nvidia/nemotron-3-ultra-550b-a55b` | 对话 | 1M | — |
| Nemotron 3.5 Super VL (free) | `nvidia/nemotron-3.5-super-vl-free` | 对话 | 1M | ✅ |
| Qwen3.8 27B (free) | `qwen/qwen3.8-27b-free` | 对话 | 131K | — |
| GPT-OSS Safeguard 20B | `openai/gpt-oss-safeguard-20b` | 内容审核 | 131K | — |
| DeepSeek V4.1 Flash | `evren/deepseek-v4.1-flash-tr` | 对话 | 1.1M | — |
| GLM-5.3 | `evren/glm-5.3-fp8` | 对话 | 512K | — |
| Gemma 4 31B | `evren/gemma-4-31b` | 对话 | 256K | — |
| Qwen3.8 Flash Next | `evren/qwen3.8-flash-next` | 对话 | 256K | — |
| K-EXAONE 2.5 | `lgai/k-exaone-2.5` | 对话 | 524K | — |

## 快速开始

### curl

```bash
export LLMTR_API_KEY="你的密钥"
curl https://llmtr.com/v1/chat/completions \
  -H "Authorization: Bearer $LLMTR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "evren/deepseek-v4.1-flash-tr", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://llmtr.com/v1", api_key=os.environ["LLMTR_API_KEY"])
reply = client.chat.completions.create(
    model="evren/deepseek-v4.1-flash-tr",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-28 | ➖ 模型不再免费 | 已不再列入 LLMTR 的公开模型目录。 |
| 2026-11-18 | ➖ 模型不再免费 | 已不再列出（已对照 LLMTR 自己的模型目录核验）。 |
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | 🆕 新增免费提供商 | — |

## 核验说明

模型列表核验：公开模型列表中，列出的 9 个模型有 1 个未找到（lgai/k-exaone-2.5）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20LLMTR%EF%BC%88https%3A%2F%2Fllmtr.com%2Fen%2Fterms%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fllmtr.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%9C%AA%E5%85%AC%E5%B8%83%EF%BC%9B%E8%B4%A6%E5%8F%B7%E6%B3%A8%E5%86%8C%E5%90%8E%E7%9A%84%E5%89%8D%2024%20%E5%B0%8F%E6%97%B6%E9%A2%9D%E5%BA%A6%E6%9B%B4%E4%BD%8E%EF%BC%9B%E6%8C%89%E6%A8%A1%E5%9E%8B%E7%9A%84%E6%AF%8F%E6%97%A5%E9%A2%9D%E5%BA%A6%EF%BC%88%E4%BE%8B%E5%A6%82%E5%B8%A6%E6%97%A5%E6%9C%9F%E7%9A%84%E9%A2%84%E8%A7%88%E7%89%88%E6%AF%8F%E5%A4%A9%2020%20%E4%B8%87%20token%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
