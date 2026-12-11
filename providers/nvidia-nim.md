**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# NVIDIA NIM

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E6%89%8B%E6%9C%BA-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-16-D97757?style=flat-square)

> 没有公布积分数额：面向开发的免费、有速率限制的试用端点；期限：试用（未公布到期日）

NVIDIA 的 API 目录（build.nvidia.com）通过 OpenAI 兼容 API，为几十个模型提供免费、有速率限制的试用端点，包括 Nemotron 3.5、Nemotron 3 Ultra 和 DeepSeek V4.1 Flash。需要手机验证。限额大约是每分钟 40 次请求，官方没有公布。NVIDIA 经常停用端点，请查看模型页面上的弃用通知。

> [!WARNING]
> - 上次核验时，部分列出的模型 ID 不在该提供商的公开模型列表中。请用你的密钥调用 `GET /models`，查看当前实际上线的模型。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 没有公布积分数额：面向开发的免费、有速率限制的试用端点；期限：试用（未公布到期日） |
| 速率限制 | 约 40 RPM（因模型而异，未公布） |
| 每日 / 每月限额 | — |
| 注册 | 需要手机验证 |
| 信用卡 | 不需要 |
| 手机验证 | 需要 |
| OpenAI 兼容 base URL | `https://integrate.api.nvidia.com/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://build.nvidia.com/explore/discover](https://build.nvidia.com/explore/discover) |
| 获取 API 密钥 | [https://build.nvidia.com/explore/discover](https://build.nvidia.com/explore/discover) |
| 最近核验 | 2026-12-10 |

## 免费模型（16）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| GLM-5.3 Flash | `z-ai/glm-5.3-flash` | 对话 | 1M | — |
| Riva Translate 4B v2 | `nvidia/riva-translate-4b-instruct-v2` | 对话 | — | — |
| Cosmos Reason 2 8B | `nvidia/cosmos-reason2-8b` | 对话 | — | — |
| Muse Glimmer 30B | `meta/muse-glimmer-30b` | 对话 | — | — |
| Gemma 3 12B IT | `google/gemma-3-12b-it` | 对话 | 128K | ✅ |
| Nemotron 3.5 Bolt E4B (vision) | `nvidia/nemotron-3.5-bolt-e4b` | 对话 | 128K | ✅ |
| Nemotron 3 Nano Omni 30B (reasoning) | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | 对话 | 256K | ✅ |
| Gemma 4 31B IT | `google/gemma-4-31b-it` | 对话 | 262K | — |
| MiniMax M3.1 Flash | `minimaxai/minimax-m3.1-flash` | 对话 | 1M | — |
| Mistral Large 4 | `mistralai/mistral-large-4-1t-a52b` | 对话 | 1M | — |
| Step 5 Preview | `stepfun-ai/step-5-preview` | 对话 | 1M | — |
| Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl-120b-a12b` | 对话 | 1M | ✅ |
| Nemotron 3 Ultra 550B A55B | `nvidia/nemotron-3-ultra-550b-a55b` | 对话 | 1M | — |
| Nemotron 3.5 Lightning 30B A3B | `nvidia/nemotron-3.5-lightning-30b-a3b` | 对话 | 1M | — |
| Kimi K3.1 Pro | `moonshotai/kimi-k3.1-pro` | 对话 | — | — |
| Laguna XS 2.1 | `poolside/laguna-xs-2.1` | 对话 | — | — |

## 快速开始

### curl

```bash
export NVIDIA_NIM_API_KEY="你的密钥"
curl https://integrate.api.nvidia.com/v1/chat/completions \
  -H "Authorization: Bearer $NVIDIA_NIM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "google/gemma-4-31b-it", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=os.environ["NVIDIA_NIM_API_KEY"])
reply = client.chat.completions.create(
    model="google/gemma-4-31b-it",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-11-18 | ➖ 模型不再免费 | 端点已由 NVIDIA 停用（已对照 NVIDIA NIM 自己的模型目录核验）。 |
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➖ 模型不再免费 | Jan 26, 2026 之后不再支持（build.nvidia.com 弃用通知）。 |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➖ 模型不再免费 | — |
| 2026-10-04 | ➕ 新增免费模型 | — |

## 核验说明

build.nvidia.com 确认有「Free serverless APIs for development」，模型页上有 Free Endpoint 标签。约 40 RPM 的数字 NVIDIA 没有公布。模型列表核验：公开模型列表中，列出的 16 个模型有 2 个未找到（google/gemma-4-31b-it、meta/muse-glimmer-30b）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20NVIDIA%20NIM%EF%BC%88https%3A%2F%2Fbuild.nvidia.com%2Fexplore%2Fdiscover%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Fintegrate.api.nvidia.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E7%BA%A6%2040%20RPM%EF%BC%88%E5%9B%A0%E6%A8%A1%E5%9E%8B%E8%80%8C%E5%BC%82%EF%BC%8C%E6%9C%AA%E5%85%AC%E5%B8%83%EF%BC%89%EF%BC%9B%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
