**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# ModelScope

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E6%89%8B%E6%9C%BA-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-21-D97757?style=flat-square)

> 按 Magicubes 计数：每次调用大约 0.5、1 或 2，取决于模型大小

阿里巴巴的开源模型社区推理平台（与 Qwen / DashScope 不是同一个）——每天提供 2,000 次免费 API 请求（每个模型每天 500 次），并能较早用到最新的 Qwen。不需要信用卡，但需要带实名 / 手机验证的阿里云账号，对海外用户来说这是实实在在的门槛。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 免费额度，限额见下 |
| 速率限制 | 并发随平台负载动态限制 |
| 每日 / 每月限额 | 按 Magicubes 计数：每次调用大约 0.5、1 或 2，取决于模型大小 |
| 注册 | 需要手机验证 |
| 信用卡 | 不需要 |
| 手机验证 | 需要 |
| OpenAI 兼容 base URL | `https://api-inference.modelscope.cn/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://modelscope.cn](https://modelscope.cn) |
| 获取 API 密钥 | [https://modelscope.cn](https://modelscope.cn) |
| 最近核验 | 2026-12-10 |

## 免费模型（21）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| Qwen3.8 27B | `Qwen/Qwen3.8-27B` | 对话 | — | — |
| Nex N2.5 Pro | `nex-agi/Nex-N2.5-Pro` | 对话 | — | — |
| LongCat Flash Lite | `meituan-longcat/LongCat-Flash-Lite` | 对话 | — | — |
| ERNIE 4.5 300B A47B | `PaddlePaddle/ERNIE-4.5-300B-A47B-PT` | 对话 | — | — |
| Intern-S2 Preview | `Shanghai_AI_Laboratory/Intern-S2-Preview` | 对话 | — | — |
| InternVL3.5 241B A28B | `OpenGVLab/InternVL3_5-241B-A28B` | 对话 | — | ✅ |
| GLM-4.7 Flash | `ZhipuAI/GLM-4.7-Flash` | 对话 | — | — |
| Step 3.5 Flash | `stepfun-ai/Step-3.5-Flash` | 对话 | — | — |
| Qwen3.5 122B A10B | `Qwen/Qwen3.5-122B-A10B` | 对话 | — | — |
| Qwen3.5 35B A3B | `Qwen/Qwen3.5-35B-A3B` | 对话 | — | — |
| Qwen3.5 27B | `Qwen/Qwen3.5-27B` | 对话 | — | — |
| Qwen3.8 Flash Next | `Qwen/Qwen3.8-Flash-Next` | 对话 | — | — |
| DeepSeek V4 Pro 0813 | `deepseek-ai/DeepSeek-V4-Pro-0813` | 对话 | — | — |
| DeepSeek V4 Flash 0731 | `deepseek-ai/DeepSeek-V4-Flash-0731` | 对话 | — | — |
| Step 5 Preview | `stepfun-ai/Step-5-Preview` | 对话 | — | — |
| DeepSeek V4.1 Flash (1017) | `deepseek-ai/DeepSeek-V4.1-Flash-1017` | 对话 | — | — |
| Step 3.7 Flash | `stepfun-ai/Step-3.7-Flash` | 对话 | — | — |
| MiniMax M3 | `MiniMax/MiniMax-M3` | 对话 | — | — |
| GLM-5.2 | `ZhipuAI/GLM-5.2` | 对话 | — | — |
| DeepSeek V4.1 Flash | `deepseek-ai/DeepSeek-V4.1-Flash` | 对话 | — | — |
| Qwen3.5 397B A17B | `Qwen/Qwen3.5-397B-A17B` | 对话 | — | — |

## 快速开始

### curl

```bash
export MODELSCOPE_API_KEY="你的密钥"
curl https://api-inference.modelscope.cn/v1/chat/completions \
  -H "Authorization: Bearer $MODELSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "ZhipuAI/GLM-4.7-Flash", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api-inference.modelscope.cn/v1", api_key=os.environ["MODELSCOPE_API_KEY"])
reply = client.chat.completions.create(
    model="ZhipuAI/GLM-4.7-Flash",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-08-19 | 🆕 新增免费提供商 | — |

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20ModelScope%EF%BC%88https%3A%2F%2Fmodelscope.cn%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fapi-inference.modelscope.cn%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E5%B9%B6%E5%8F%91%E9%9A%8F%E5%B9%B3%E5%8F%B0%E8%B4%9F%E8%BD%BD%E5%8A%A8%E6%80%81%E9%99%90%E5%88%B6%EF%BC%9B%E6%8C%89%20Magicubes%20%E8%AE%A1%E6%95%B0%EF%BC%9A%E6%AF%8F%E6%AC%A1%E8%B0%83%E7%94%A8%E5%A4%A7%E7%BA%A6%200.5%E3%80%811%20%E6%88%96%202%EF%BC%8C%E5%8F%96%E5%86%B3%E4%BA%8E%E6%A8%A1%E5%9E%8B%E5%A4%A7%E5%B0%8F%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
