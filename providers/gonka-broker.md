**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Gonka Broker

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E6%89%8B%E6%9C%BA-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 短信验证后每月赠送免费 token（不累积）

Gonka Broker 通过 OpenAI 兼容 API 转售去中心化 Gonka 网络上的推理（文档里也有 Anthropic 格式的 API）。验证过手机号的账号每月获得一笔免费 token，可用于任意模型，在每个公历月开始时续上（未用完的 token 会过期）。每个手机号只有一笔免费赠送；VoIP 和固定电话会被拒绝。不需要信用卡。模型：GLM-5.3 Flash、DeepSeek V4 Flash、MiniMax M2.7。

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 网络限额（见 docs.gonkabroker.com 的 Limits & Quotas） |
| 每日 / 每月限额 | 短信验证后每月赠送免费 token（不累积） |
| 注册 | 需要手机验证 |
| 信用卡 | 不需要 |
| 手机验证 | 需要 |
| OpenAI 兼容 base URL | `https://proxy.gonkabroker.com/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | 支持（见提供商文档） |
| 额外设置 | 无 |
| 网站 | [https://gonkabroker.com](https://gonkabroker.com) |
| 获取 API 密钥 | [https://gonkabroker.com](https://gonkabroker.com) |
| 最近核验 | 2026-12-10 |

## 免费模型（3）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GLM-5.3 Flash | `zai-org/GLM-5.3-Flash` | 对话 | 1M | — |
| DeepSeek V4 Flash 0731 | `deepseek-ai/DeepSeek-V4-Flash-0731` | 对话 | — | — |
| MiniMax M2.7 | `MiniMaxAI/MiniMax-M2.7` | 对话 | — | — |

## 快速开始

### curl

```bash
export GONKA_BROKER_API_KEY="你的密钥"
curl https://proxy.gonkabroker.com/v1/chat/completions \
  -H "Authorization: Bearer $GONKA_BROKER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "zai-org/GLM-5.3-Flash", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://proxy.gonkabroker.com/v1", api_key=os.environ["GONKA_BROKER_API_KEY"])
reply = client.chat.completions.create(
    model="zai-org/GLM-5.3-Flash",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

该提供商也记录了一个 Anthropic 兼容端点（`/v1/messages`）：把它文档里的 URL 填进 `ANTHROPIC_BASE_URL`。完整步骤见[用免费模型跑 Claude Code](../guides/claude-code-with-free-models.md)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-04 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Gonka%20Broker%EF%BC%88https%3A%2F%2Fgonkabroker.com%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fproxy.gonkabroker.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E7%BD%91%E7%BB%9C%E9%99%90%E9%A2%9D%EF%BC%88%E8%A7%81%20docs.gonkabroker.com%20%E7%9A%84%20Limits%20%26%20Quotas%EF%BC%89%EF%BC%9B%E7%9F%AD%E4%BF%A1%E9%AA%8C%E8%AF%81%E5%90%8E%E6%AF%8F%E6%9C%88%E8%B5%A0%E9%80%81%E5%85%8D%E8%B4%B9%20token%EF%BC%88%E4%B8%8D%E7%B4%AF%E7%A7%AF%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
