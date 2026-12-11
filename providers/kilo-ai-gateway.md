**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Kilo AI Gateway

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-11-D97757?style=flat-square)

> 仅默认免费模型

Kilo Code 团队做的通用 OpenAI 兼容 AI 网关（380 多个模型；Kilo 于 2026 年被 Anaconda 收购）。Nemotron 3.5 Lightning、Nemotron 3 Ultra、Cohere North Mini Code、Beam 和 kilo-auto/free 等免费模型可以匿名使用，也可以用密钥，限制为每 IP 每小时 200 次请求。Base URL：https://ai-gateway.kilo.ai/api/v1。免费名单会轮换；付费选项是按量付费和 Kilo Pass。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 免费模型每 IP 每小时 200 次请求（允许匿名） |
| 每日 / 每月限额 | 仅默认免费模型 |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://ai-gateway.kilo.ai/api/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://kilo.ai/gateway](https://kilo.ai/gateway) |
| 获取 API 密钥 | [https://kilo.ai/gateway](https://kilo.ai/gateway) |
| 最近核验 | 2026-12-10 |

## 免费模型（11）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Nemotron 3.5 Lightning | `nvidia/nemotron-3.5-lightning:free` | 对话 | 1M | — |
| Nemotron 3 Nano Omni Reasoning | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 对话 | 256K | ✅ |
| Reflection Beam 1.0 | `reflection/beam-free` | 对话 | 1M | — |
| Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl:free` | 对话 | 1M | ✅ |
| Nemotron 3 Ultra 550B A55B | `nvidia/nemotron-3-ultra-550b-a55b:free` | 对话 | 1M | — |
| Kilo Auto (Free) | `kilo-auto/free` | 对话 | 256K | — |
| Glyph Cluster (stealth) | `stealth/glyph-cluster` | 对话 | 256K | — |
| ERNIE 5.5 Flash Preview | `baidu/ernie-5.5-flash-preview:free` | 对话 | 1M | — |
| LFM3 1.7B | `liquid/lfm-3-1.7b:free` | 对话 | 262K | — |
| Particle-1 | `particle-ai/particle-1:free` | 对话 | 1.1M | — |
| Recursive Flint v1.0 | `recursive/flint-v1.0:free` | 对话 | 262K | — |

## 快速开始

### curl

```bash
export KILO_AI_GATEWAY_API_KEY="你的密钥"
curl https://ai-gateway.kilo.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $KILO_AI_GATEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "nvidia/nemotron-3.5-lightning:free", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://ai-gateway.kilo.ai/api/v1", api_key=os.environ["KILO_AI_GATEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="nvidia/nemotron-3.5-lightning:free",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-28 | ➖ 模型不再免费 | 在 Kilo AI Gateway 已不再免费提供。 |
| 2026-11-23 | ➖ 模型不再免费 | 已不在 Kilo Gateway 的模型列表中。 |
| 2026-11-18 | ➖ 模型不再免费 | 已不再列出（已对照 Kilo AI Gateway 自己的模型目录核验）。 |
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | ➖ 模型不再免费 | 在 Kilo Gateway 目录中已不再标为免费（api.kilo.ai/api/gateway/models，2026 年 11 月 4 日）。 |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➖ 模型不再免费 | 在 Kilo Gateway 上已改为付费（实时目录，Oct 21 2026）。 |
| 2026-10-21 | ➕ 新增免费模型 | — |

## 核验说明

2026-12-10 的网关页面确认有免费档，并写有「Access to default free models」。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Kilo%20AI%20Gateway%EF%BC%88https%3A%2F%2Fkilo.ai%2Fgateway%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fai-gateway.kilo.ai%2Fapi%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B%E6%AF%8F%20IP%20%E6%AF%8F%E5%B0%8F%E6%97%B6%20200%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%88%E5%85%81%E8%AE%B8%E5%8C%BF%E5%90%8D%EF%BC%89%EF%BC%9B%E4%BB%85%E9%BB%98%E8%AE%A4%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
