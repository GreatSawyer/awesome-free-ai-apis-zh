**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# AIHubMix (free models)

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-8-D97757?style=flat-square)

> 每账号每天 100 次请求、每天 100 万 token（有些为 500 RPD，例如 glm-4.7-flash-free、coding-minimax-m3-free）

一个 OpenAI 兼容的模型网关，在付费目录旁边列出大约 35 条标价为零的「-free」路线。每条免费路线的说明里写了每账号限额，通常是 5 RPM、每天 100 次请求和每天 100 万 token。AIHubMix 还有一个给编程客户端用的 Anthropic 格式端点。

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 大多数 *-free 路线每账号 5 RPM |
| 每日 / 每月限额 | 每账号每天 100 次请求、每天 100 万 token（有些为 500 RPD，例如 glm-4.7-flash-free、coding-minimax-m3-free） |
| 注册 | 邮箱 / 账号注册（无需信用卡） |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://aihubmix.com/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | 支持（见提供商文档） |
| 额外设置 | 无 |
| 网站 | [https://aihubmix.com](https://aihubmix.com) |
| 获取 API 密钥 | [https://aihubmix.com](https://aihubmix.com) |
| 最近核验 | 2026-12-10 |

## 免费模型（8）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Coding GLM 5.3 (free) | `coding-glm-5.3-free` | 对话 | 1M | — |
| Coding GLM 5.3 Flash (free) | `coding-glm-5.3-flash-free` | 对话 | 1M | — |
| Coding Kimi K3 (free) | `coding-kimi-k3-free` | 对话 | 1M | — |
| Coding MiniMax M3 (free) | `coding-minimax-m3-free` | 对话 | 1M | — |
| Xiaomi MiMo V2.6 Pro (free) | `xiaomi-mimo-v2.6-pro-free` | 对话 | 1M | — |
| Nemotron 3 Ultra 550B A55B (free) | `nemotron-3-ultra-550b-a55b-free` | 对话 | 1M | — |
| Gemma 4 31B IT (free) | `gemma-4-31b-it-free` | 对话 | 262K | — |
| GLM 4.7 Flash (free) | `glm-4.7-flash-free` | 对话 | 200K | — |

## 快速开始

### curl

```bash
export AIHUBMIX_API_KEY="你的密钥"
curl https://aihubmix.com/v1/chat/completions \
  -H "Authorization: Bearer $AIHUBMIX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "glm-4.7-flash-free", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://aihubmix.com/v1", api_key=os.environ["AIHUBMIX_API_KEY"])
reply = client.chat.completions.create(
    model="glm-4.7-flash-free",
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

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20AIHubMix%20%28free%20models%29%EF%BC%88https%3A%2F%2Faihubmix.com%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Faihubmix.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%A4%A7%E5%A4%9A%E6%95%B0%20%2A-free%20%E8%B7%AF%E7%BA%BF%E6%AF%8F%E8%B4%A6%E5%8F%B7%205%20RPM%EF%BC%9B%E6%AF%8F%E8%B4%A6%E5%8F%B7%E6%AF%8F%E5%A4%A9%20100%20%E6%AC%A1%E8%AF%B7%E6%B1%82%E3%80%81%E6%AF%8F%E5%A4%A9%20100%20%E4%B8%87%20token%EF%BC%88%E6%9C%89%E4%BA%9B%E4%B8%BA%20500%20RPD%EF%BC%8C%E4%BE%8B%E5%A6%82%20glm-4.7-flash-free%E3%80%81coding-minimax-m3-free%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
