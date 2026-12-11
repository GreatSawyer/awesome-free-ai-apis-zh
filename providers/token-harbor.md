**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Token Harbor

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 免费额度，按滚动 7 天重置

Token Harbor 是统一的 OpenAI 与 Anthropic 兼容 API 网关，一把密钥，按 token 按量付费，也可以选 Pass 订阅。0 美元的免费方案（不用信用卡）包含一笔按滚动 7 天重置的免费额度，以及一份会轮换的免费模型（目前是 MiMo V2.6 Flash、DeepSeek V4.1 Flash 和 TH-Rudder）。免费模型必须在控制台里启用；启用期间，提示和回复可能被保留，用于诊断和模型改进。

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 每账号每分钟 60 次、每小时 1,800 次（每 IP 每分钟 100 次、每小时 3,000 次） |
| 每日 / 每月限额 | 免费额度，按滚动 7 天重置 |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://tokenharbor.ai/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | 支持（见提供商文档） |
| 额外设置 | 无 |
| 网站 | [https://tokenharbor.ai](https://tokenharbor.ai) |
| 获取 API 密钥 | [https://tokenharbor.ai](https://tokenharbor.ai) |
| 最近核验 | 2026-12-10 |

## 免费模型（3）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash:free` | 对话 | — | — |
| MiMo V2.6 Flash | `mimo-v2.6-flash:free` | 对话 | — | — |
| TH-Rudder | `th-rudder` | 对话 | — | — |

## 快速开始

### curl

```bash
export TOKEN_HARBOR_API_KEY="你的密钥"
curl https://tokenharbor.ai/v1/chat/completions \
  -H "Authorization: Bearer $TOKEN_HARBOR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash:free", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://tokenharbor.ai/v1", api_key=os.environ["TOKEN_HARBOR_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash:free",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

该提供商也记录了一个 Anthropic 兼容端点（`/v1/messages`）：把它文档里的 URL 填进 `ANTHROPIC_BASE_URL`。完整步骤见[用免费模型跑 Claude Code](../guides/claude-code-with-free-models.md)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-10-13 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Token%20Harbor%EF%BC%88https%3A%2F%2Ftokenharbor.ai%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Ftokenharbor.ai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%AF%8F%E8%B4%A6%E5%8F%B7%E6%AF%8F%E5%88%86%E9%92%9F%2060%20%E6%AC%A1%E3%80%81%E6%AF%8F%E5%B0%8F%E6%97%B6%201%2C800%20%E6%AC%A1%EF%BC%88%E6%AF%8F%20IP%20%E6%AF%8F%E5%88%86%E9%92%9F%20100%20%E6%AC%A1%E3%80%81%E6%AF%8F%E5%B0%8F%E6%97%B6%203%2C000%20%E6%AC%A1%EF%BC%89%EF%BC%9B%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%EF%BC%8C%E6%8C%89%E6%BB%9A%E5%8A%A8%207%20%E5%A4%A9%E9%87%8D%E7%BD%AE%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
