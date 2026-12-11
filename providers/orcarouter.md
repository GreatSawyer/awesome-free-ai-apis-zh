**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# OrcaRouter

![🔁 可续期积分](https://img.shields.io/badge/%E5%8F%AF%E7%BB%AD%E6%9C%9F%E7%A7%AF%E5%88%86-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E9%82%AE%E7%AE%B1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 未充值时每天 50 次请求（Hy4 预览版：每天 250 次），00:00 UTC 重置

## 一览

|  |  |
|---|---|
| 类型 | 🔁 可续期积分 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 未充值时 10 RPM（Hy4 预览版：50 RPM） |
| 每日 / 每月限额 | 未充值时每天 50 次请求（Hy4 预览版：每天 250 次），00:00 UTC 重置 |
| 注册 | 免费账号，无需信用卡 |
| 信用卡 | 不需要 |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://api.orcarouter.ai/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://www.orcarouter.ai/](https://www.orcarouter.ai/) |
| 获取 API 密钥 | [https://www.orcarouter.ai/](https://www.orcarouter.ai/) |
| 最近核验 | 2026-12-10 |

## 免费模型（5）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| DeepSeek V4.1 Flash (Free) | `deepseek/deepseek-v4.1-flash-free` | 对话 | 1M | — |
| DeepSeek V4 Flash (Free) | `deepseek/deepseek-v4-flash-free` | 对话 | 1M | — |
| GLM 5.3 Flash (Free) | `z-ai/glm-5.3-flash-free` | 对话 | 1M | — |
| Tencent Hy4 preview (Free) | `tencent/hy4-preview-free` | 对话 | 1M | — |
| Tencent Hy3 (Free) | `tencent/hy3-free` | 对话 | 256K | — |

## 快速开始

### curl

```bash
export ORCAROUTER_API_KEY="你的密钥"
curl https://api.orcarouter.ai/v1/chat/completions \
  -H "Authorization: Bearer $ORCAROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek/deepseek-v4.1-flash-free", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.orcarouter.ai/v1", api_key=os.environ["ORCAROUTER_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek/deepseek-v4.1-flash-free",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-29 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20OrcaRouter%EF%BC%88https%3A%2F%2Fwww.orcarouter.ai%2F%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi.orcarouter.ai%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%9C%AA%E5%85%85%E5%80%BC%E6%97%B6%2010%20RPM%EF%BC%88Hy4%20%E9%A2%84%E8%A7%88%E7%89%88%EF%BC%9A50%20RPM%EF%BC%89%EF%BC%9B%E6%9C%AA%E5%85%85%E5%80%BC%E6%97%B6%E6%AF%8F%E5%A4%A9%2050%20%E6%AC%A1%E8%AF%B7%E6%B1%82%EF%BC%88Hy4%20%E9%A2%84%E8%A7%88%E7%89%88%EF%BC%9A%E6%AF%8F%E5%A4%A9%20250%20%E6%AC%A1%EF%BC%89%EF%BC%8C00%3A00%20UTC%20%E9%87%8D%E7%BD%AE%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
