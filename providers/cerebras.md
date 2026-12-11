**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Cerebras

![🎁 一次性试用](https://img.shields.io/badge/%E4%B8%80%E6%AC%A1%E6%80%A7%E8%AF%95%E7%94%A8-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E4%BF%A1%E7%94%A8%E5%8D%A1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> 添加已验证的支付方式后获得 5 美元（30 天后过期）；期限：30 天

Cerebras Systems 提供由晶圆级引擎（WSE-3）驱动的高速 AI 推理服务，开源模型的响应很快，适合实时应用和复杂推理。截至 2026 年 8 月，不需要信用卡的免费档已经结束——新账号在添加已验证的支付方式后获得 5 美元免费积分，自发放起 30 天过期。在添加支付方式之前，API 访问保持未激活。

## 一览

|  |  |
|---|---|
| 类型 | 🎁 一次性试用 |
| 免费内容 | 添加已验证的支付方式后获得 5 美元（30 天后过期）；期限：30 天 |
| 速率限制 | 5 RPM，未缓存 30K / 合计 90K TPM，每小时和每天 100 万 token（免费试用） |
| 每日 / 每月限额 | 每天 100 万 token |
| 注册 | 需要信用卡（通常不会扣款） |
| 信用卡 | 需要（通常不会扣款） |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.cerebras.ai/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://cerebras.ai/inference](https://cerebras.ai/inference) |
| 获取 API 密钥 | [https://cerebras.ai/inference](https://cerebras.ai/inference) |
| 最近核验 | 2026-12-10 |

## 免费模型（2）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GPT OSS 120B | `gpt-oss-120b` | 对话 | 128K | — |
| Qwen 3.8 27B | `qwen-3.8-27b` | 对话 | 128K | — |

## 快速开始

### curl

```bash
export CEREBRAS_API_KEY="你的密钥"
curl https://api.cerebras.ai/v1/chat/completions \
  -H "Authorization: Bearer $CEREBRAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.cerebras.ai/v1", api_key=os.environ["CEREBRAS_API_KEY"])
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
| 2026-10-04 | ➖ 模型不再免费 | 已被 Cerebras 弃用（替代：GPT OSS 120B）。 |
| 2026-10-04 | ➕ 新增免费模型 | — |

## 核验说明

2026-12-10 在官方文档确认：5 美元免费试用积分，需要已验证的支付方式，发放后 30 天过期。文档说没有永久免费档，因此把它列为一次性试用是对的。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Cerebras%EF%BC%88https%3A%2F%2Fcerebras.ai%2Finference%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.cerebras.ai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%885%20RPM%EF%BC%8C%E6%9C%AA%E7%BC%93%E5%AD%98%2030K%20%2F%20%E5%90%88%E8%AE%A1%2090K%20TPM%EF%BC%8C%E6%AF%8F%E5%B0%8F%E6%97%B6%E5%92%8C%E6%AF%8F%E5%A4%A9%20100%20%E4%B8%87%20token%EF%BC%88%E5%85%8D%E8%B4%B9%E8%AF%95%E7%94%A8%EF%BC%89%EF%BC%9B%E6%AF%8F%E5%A4%A9%20100%20%E4%B8%87%20token%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
