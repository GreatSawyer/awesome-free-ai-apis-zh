**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# NovAI 🆕

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 5 个免费模型（文本、视觉、图像、视频），有每日调用上限

面向中文模型的香港 OpenAI 兼容网关。免费档：GLM-4.7-Flash、GLM-4.1V-Thinking-Flash、GLM-4.6V-Flash、CogView-3-Flash（图像）和 CogVideoX-Flash（视频）。不需要信用卡、押金或手机号。限额以机器可读形式公布在 aiapi-pro.com/transparency.json。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 5 个免费模型（文本、视觉、图像、视频），有每日调用上限 |
| 速率限制 | 每分钟 5 次请求 |
| 每日 / 每月限额 | 每天 10 次免费模型调用（每天 5 次免费视频生成），00:00 UTC+8 重置 |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://aiapi-pro.com/v1` |
| 原生 base URL | — |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://aiapi-pro.com/free](https://aiapi-pro.com/free) |
| 获取 API 密钥 | [https://aiapi-pro.com/register](https://aiapi-pro.com/register) |
| 最近核验 | 2026-12-10 |

## 免费模型（5）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GLM-4.7-Flash | `glm-4.7-flash` | 对话 | 202K | — |
| GLM-4.1V-Thinking-Flash | `glm-4.1v-thinking-flash` | 对话 | 128K | ✅ |
| GLM-4.6V-Flash | `glm-4.6v-flash` | 对话 | — | ✅ |
| CogView-3-Flash | `cogview-3-flash` | 图像 | — | — |
| CogVideoX-Flash | `cogvideox-flash` | 视频 | — | — |

## 快速开始

### curl

```bash
export NOVAI_API_KEY="你的密钥"
curl https://aiapi-pro.com/v1/chat/completions \
  -H "Authorization: Bearer $NOVAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "glm-4.7-flash", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://aiapi-pro.com/v1", api_key=os.environ["NOVAI_API_KEY"])
reply = client.chat.completions.create(
    model="glm-4.7-flash",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-12-10 | 🆕 新增免费提供商 | 5 个免费中文模型（GLM-4.7-Flash、GLM-4.6V-Flash、CogView-3-Flash、CogVideoX-Flash……），每天 10 次调用，5 RPM，无需信用卡。 |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20NovAI%EF%BC%88https%3A%2F%2Faiapi-pro.com%2Ffree%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Faiapi-pro.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%AF%8F%E5%88%86%E9%92%9F%205%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%9B%E6%AF%8F%E5%A4%A9%2010%20%E6%AC%A1%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B%E8%B0%83%E7%94%A8%EF%BC%88%E6%AF%8F%E5%A4%A9%205%20%E6%AC%A1%E5%85%8D%E8%B4%B9%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90%EF%BC%89%EF%BC%8C00%3A00%20UTC%2B8%20%E9%87%8D%E7%BD%AE%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
