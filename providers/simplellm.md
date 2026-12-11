**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# SimpleLLM

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> 免费模型的每小时 / 每天请求和 token 额度（数值因账号而异，未公布）

一家位于欧盟的 OpenAI 兼容对话 API，标价为零的「免费」档模型不需要积分就能用。速率限制端点会单独报告免费模型的每小时、每天请求数和 token 计数，与一般的每分钟配额分开。（部分细节来自第三方资料；在依赖这些信息之前，请先核对提供商自己的页面。）

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 因账号而异（通过 GET /v1/rate-limit 读取） |
| 每日 / 每月限额 | 免费模型的每小时 / 每天请求和 token 额度（数值因账号而异，未公布） |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.simplellm.eu/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://simplellm.eu/docs/](https://simplellm.eu/docs/) |
| 获取 API 密钥 | [https://simplellm.eu/docs/](https://simplellm.eu/docs/) |
| 最近核验 | 2026-12-10 |

## 免费模型（2）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Llama 3.1 8B Free | `free-Llama-3.1-8B-Instruct` | 对话 | 131K | — |
| Gemma E4B Free | `free-gemma-4-E4B` | 对话 | 50K | — |

## 快速开始

### curl

```bash
export SIMPLELLM_API_KEY="你的密钥"
curl https://api.simplellm.eu/v1/chat/completions \
  -H "Authorization: Bearer $SIMPLELLM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "free-Llama-3.1-8B-Instruct", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.simplellm.eu/v1", api_key=os.environ["SIMPLELLM_API_KEY"])
reply = client.chat.completions.create(
    model="free-Llama-3.1-8B-Instruct",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-28 | ➖ 模型不再免费 | 在 SimpleLLM 已不再免费提供。 |
| 2026-11-04 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20SimpleLLM%EF%BC%88https%3A%2F%2Fsimplellm.eu%2Fdocs%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.simplellm.eu%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%9B%A0%E8%B4%A6%E5%8F%B7%E8%80%8C%E5%BC%82%EF%BC%88%E9%80%9A%E8%BF%87%20GET%20%2Fv1%2Frate-limit%20%E8%AF%BB%E5%8F%96%EF%BC%89%EF%BC%9B%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B%E7%9A%84%E6%AF%8F%E5%B0%8F%E6%97%B6%20%2F%20%E6%AF%8F%E5%A4%A9%E8%AF%B7%E6%B1%82%E5%92%8C%20token%20%E9%A2%9D%E5%BA%A6%EF%BC%88%E6%95%B0%E5%80%BC%E5%9B%A0%E8%B4%A6%E5%8F%B7%E8%80%8C%E5%BC%82%EF%BC%8C%E6%9C%AA%E5%85%AC%E5%B8%83%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
