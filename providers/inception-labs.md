**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Inception Labs

![🎁 一次性试用](https://img.shields.io/badge/%E4%B8%80%E6%AC%A1%E6%80%A7%E8%AF%95%E7%94%A8-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 1 亿 token；期限：一次性（新账号）

Inception Labs 做 Mercury，一种基于扩散的语言模型，可以并行生成很多 token，是目前最快的之一。每个新账号或每把 API 密钥获得 1 亿免费 token，不需要支付信息（2026 年 10 月 19 日从 1000 万提高到 1 亿，免费档速率限制也提高了 10 倍）；快用完时再添加账单即可。这是一次性的注册赠送，不是每月额度。API 兼容 OpenAI。

> [!WARNING]
> - 上次核验时，部分列出的模型 ID 不在该提供商的公开模型列表中。请用你的密钥调用 `GET /models`，查看当前实际上线的模型。

## 一览

|  |  |
|---|---|
| 类型 | 🎁 一次性试用 |
| 免费内容 | 1 亿 token；期限：一次性（新账号） |
| 速率限制 | 1,000 RPM，每分钟 100 万输入 token、10 万输出 token（免费档） |
| 每日 / 每月限额 | 没有每日上限：一次性赠送 1 亿 token |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.inceptionlabs.ai/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://www.inceptionlabs.ai/](https://www.inceptionlabs.ai/) |
| 获取 API 密钥 | [https://www.inceptionlabs.ai/](https://www.inceptionlabs.ai/) |
| 最近核验 | 2026-12-10 |

## 免费模型（3）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Mercury 3 | `mercury-3` | 对话 | 1M | — |
| Mercury 2.5 | `mercury-2.5` | 对话 | 260K | — |
| Mercury 2 | `mercury-2` | 对话 | 128K | — |

## 快速开始

### curl

```bash
export INCEPTION_LABS_API_KEY="你的密钥"
curl https://api.inceptionlabs.ai/v1/chat/completions \
  -H "Authorization: Bearer $INCEPTION_LABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "mercury-3", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.inceptionlabs.ai/v1", api_key=os.environ["INCEPTION_LABS_API_KEY"])
reply = client.chat.completions.create(
    model="mercury-3",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-10-21 | 🆕 新增免费提供商 | — |

## 核验说明

模型列表核验：公开模型列表中，列出的 3 个模型有 2 个未找到（mercury-2.5、mercury-2）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Inception%20Labs%EF%BC%88https%3A%2F%2Fwww.inceptionlabs.ai%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.inceptionlabs.ai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%881%2C000%20RPM%EF%BC%8C%E6%AF%8F%E5%88%86%E9%92%9F%20100%20%E4%B8%87%E8%BE%93%E5%85%A5%20token%E3%80%8110%20%E4%B8%87%E8%BE%93%E5%87%BA%20token%EF%BC%88%E5%85%8D%E8%B4%B9%E6%A1%A3%EF%BC%89%EF%BC%9B%E6%B2%A1%E6%9C%89%E6%AF%8F%E6%97%A5%E4%B8%8A%E9%99%90%EF%BC%9A%E4%B8%80%E6%AC%A1%E6%80%A7%E8%B5%A0%E9%80%81%201%20%E4%BA%BF%20token%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
