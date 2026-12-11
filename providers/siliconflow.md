**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# SiliconFlow

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E6%89%8B%E6%9C%BA-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-7-D97757?style=flat-square)

> 1 美元；期限：一次性（所有账号的起步积分）

中国的推理平台。免费（0 美元）模型，例如 Qwen3-8B、GLM-4-9B 和 DeepSeek-R1 蒸馏版，在中国平台上（siliconflow.cn，用中国手机号做手机验证）。国际站（siliconflow.com）没有 0 美元模型，只有 1 美元的起步积分。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 1 美元；期限：一次性（所有账号的起步积分） |
| 速率限制 | 免费模型有固定限额，登录后在控制台显示 |
| 每日 / 每月限额 | 公开网站未公布 |
| 注册 | 需要手机验证 |
| 信用卡 | 不需要 |
| 手机验证 | 需要 |
| OpenAI 兼容 base URL | `https://api.siliconflow.cn/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://www.siliconflow.cn/pricing](https://www.siliconflow.cn/pricing) |
| 获取 API 密钥 | [https://www.siliconflow.cn/pricing](https://www.siliconflow.cn/pricing) |
| 最近核验 | 2026-12-10 |

## 免费模型（7）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GLM-Z1 9B | `THUDM/GLM-Z1-9B-0414` | 对话 | — | — |
| Qwen2.5 7B Instruct | `Qwen/Qwen2.5-7B-Instruct` | 对话 | — | — |
| Xing4.0 29B A4B | `XingChenAGI/Xing4.0-29B` | 对话 | 256K | — |
| GLM-4 9B 0414 | `THUDM/GLM-4-9B-0414` | 对话 | 32K | — |
| DeepSeek R1 0528 Qwen3 8B | `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` | 对话 | 131K | — |
| Qwen3.5 4B | `Qwen/Qwen3.5-4B` | 对话 | 262K | — |
| Qwen3 8B | `Qwen/Qwen3-8B` | 对话 | 128K | — |

## 快速开始

### curl

```bash
export SILICONFLOW_API_KEY="你的密钥"
curl https://api.siliconflow.cn/v1/chat/completions \
  -H "Authorization: Bearer $SILICONFLOW_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "THUDM/GLM-Z1-9B-0414", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.siliconflow.cn/v1", api_key=os.environ["SILICONFLOW_API_KEY"])
reply = client.chat.completions.create(
    model="THUDM/GLM-Z1-9B-0414",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-10-21 | ➖ 模型不再免费 | SiliconFlow 的价格表现在把 GLM-5.3-Flash 列为付费（CNY 0.80 in / 2.80 out per 1M）（Oct 21 2026）。 |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➖ 模型不再免费 | 已不在 SiliconFlow 的定价页上。 |
| 2026-10-13 | ➕ 新增免费模型 | — |
| 2026-10-04 | ➕ 新增免费模型 | — |
| 2026-08-19 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20SiliconFlow%EF%BC%88https%3A%2F%2Fwww.siliconflow.cn%2Fpricing%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.siliconflow.cn%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B%E6%9C%89%E5%9B%BA%E5%AE%9A%E9%99%90%E9%A2%9D%EF%BC%8C%E7%99%BB%E5%BD%95%E5%90%8E%E5%9C%A8%E6%8E%A7%E5%88%B6%E5%8F%B0%E6%98%BE%E7%A4%BA%EF%BC%9B%E5%85%AC%E5%BC%80%E7%BD%91%E7%AB%99%E6%9C%AA%E5%85%AC%E5%B8%83%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
