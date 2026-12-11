**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Scaleway Generative APIs

![🎁 一次性试用](https://img.shields.io/badge/%E4%B8%80%E6%AC%A1%E6%80%A7%E8%AF%95%E7%94%A8-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-19-D97757?style=flat-square)

> 100 万 token（外加 60 分钟音频转写），全部无服务器模型；期限：一次性

欧洲云厂商，在法国托管、兼容 OpenAI 的生成式 API。每个账号在全部无服务器模型上获得 100 万免费 token（外加 60 分钟音频转写），包括 GPT-OSS 120B、DeepSeek V4.1 Flash、GLM-5.3、Gemma 4、Qwen3.8 和 Mistral 模型。对 GDPR 友好，数据留在欧盟。

## 一览

|  |  |
|---|---|
| 类型 | 🎁 一次性试用 |
| 免费内容 | 100 万 token（外加 60 分钟音频转写），全部无服务器模型；期限：一次性 |
| 速率限制 | 组织配额，单位是每分钟 token（见控制台） |
| 每日 / 每月限额 | 按积分 |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.scaleway.ai/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://console.scaleway.com/generative-api/models](https://console.scaleway.com/generative-api/models) |
| 获取 API 密钥 | [https://console.scaleway.com/generative-api/models](https://console.scaleway.com/generative-api/models) |
| 最近核验 | 2026-12-10 |

## 免费模型（19）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GPT-OSS 120B | `gpt-oss-120b` | 对话 | 128K | — |
| Whisper Large v3 | `whisper-large-v3` | 转写 | — | — |
| Voxtral Small 24B | `voxtral-small-24b-2507` | 对话 | 32K | — |
| Holo2 30B A3B | `holo2-30b-a3b` | 对话 | 22K | — |
| Pixtral 12B | `pixtral-12b-2409` | 对话 | 128K | ✅ |
| Gemma 3 27B IT | `gemma-3-27b-it` | 对话 | 40K | ✅ |
| Qwen3 Coder 30B A3B | `qwen3-coder-30b-a3b-instruct` | 对话 | 128K | — |
| Devstral 2 123B | `devstral-2-123b-instruct-2512` | 对话 | 200K | — |
| DeepSeek V4.1 Flash (1017) | `deepseek-v4.1-flash-1017` | 对话 | 256K | — |
| Qwen3 235B A22B Instruct 2507 | `qwen3-235b-a22b-instruct-2507` | 对话 | 250K | — |
| GLM 5.3 | `glm-5.3` | 对话 | 256K | — |
| Gemma 4 26B A4B IT | `gemma-4-26b-a4b-it` | 对话 | 256K | — |
| Qwen3.6 35B A3B | `qwen3.6-35b-a3b` | 对话 | 256K | — |
| DeepSeek V4 Flash (0731) | `deepseek-v4-flash-0731` | 对话 | 256K | — |
| Mistral Medium 3.5 128B | `mistral-medium-3.5-128b` | 对话 | 128K | — |
| Mistral Small 3.2 24B | `mistral-small-3.2-24b-instruct-2506` | 对话 | 128K | — |
| Llama 3.3 70B Instruct | `llama-3.3-70b-instruct` | 对话 | 128K | — |
| Qwen3.5 397B A17B | `qwen3.5-397b-a17b` | 对话 | — | — |
| Qwen3.8 27B | `qwen3.8-27b` | 对话 | — | — |

## 快速开始

### curl

```bash
export SCALEWAY_GENERATIVE_APIS_API_KEY="你的密钥"
curl https://api.scaleway.ai/v1/chat/completions \
  -H "Authorization: Bearer $SCALEWAY_GENERATIVE_APIS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.scaleway.ai/v1", api_key=os.environ["SCALEWAY_GENERATIVE_APIS_API_KEY"])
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
| 2026-11-04 | ➖ 模型不再免费 | Scaleway 于 2026 年 10 月 16 日弃用；2026 年 11 月 16 日停止服务，请求被路由到 glm-5.3。 |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➕ 新增免费模型 | — |
| 2026-10-04 | ➖ 模型不再免费 | 目录里只剩下 Mistral Large 3（2512），而且它不在无服务器上提供。 |
| 2026-10-04 | ➕ 新增免费模型 | — |

## 核验说明

控制台登录页挡住了自动访问；免费 token 的说法未重新核验。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Scaleway%20Generative%20APIs%EF%BC%88https%3A%2F%2Fconsole.scaleway.com%2Fgenerative-api%2Fmodels%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.scaleway.ai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E7%BB%84%E7%BB%87%E9%85%8D%E9%A2%9D%EF%BC%8C%E5%8D%95%E4%BD%8D%E6%98%AF%E6%AF%8F%E5%88%86%E9%92%9F%20token%EF%BC%88%E8%A7%81%E6%8E%A7%E5%88%B6%E5%8F%B0%EF%BC%89%EF%BC%9B%E6%8C%89%E7%A7%AF%E5%88%86%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
