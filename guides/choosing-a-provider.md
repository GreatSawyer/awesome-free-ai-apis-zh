<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🧭 如何选择免费提供商

没有单一的「最好」免费 API。回答四个问题，你就会落到 2 到 3 家。**至少选两家**，这样一家限速时你可以切走。

```mermaid
flowchart TD
    A["你需要什么？"] --> B{"能绑定信用卡<br/>或验证手机吗？"}
    B -->|不能| C["不用信用卡的提供商<br/>Google AI Studio · Groq · OpenRouter · Cohere · Z.AI"]
    B -->|能| D["还能解锁 NVIDIA NIM · ModelScope<br/>SiliconFlow · Cerebras 试用 · Hyperbolic"]
    A --> E{"你最在意什么？"}
    E -->|速度| F["Groq · Cerebras · Inception Labs"]
    E -->|长上下文 / 图像| G["Google AI Studio · Kilo/OpenRouter 上的 Nemotron"]
    E -->|模型多、一把密钥| H["OpenRouter · Kilo · AIHubMix · Requesty"]
    E -->|隐私 / 欧盟| I["OVH AI Endpoints · Munito · Regolo · 本地 Ollama"]
    E -->|Claude Code| J["Z.AI · FreeInference · OpenRouter<br/>Anthropic 兼容名单"]
    E -->|不限量| K["本地：Ollama · LM Studio · llama.cpp"]
```

## 按用途

| 用途 | 首选 | 备用 | 原因 |
|---|---|---|---|
| 聊天机器人 / 原型 | [Google AI Studio](../providers/google-ai-studio.md) | [Groq](../providers/groq.md) | Gemini Flash 模型强，限额宽裕，不用信用卡 |
| 实时 / 语音应用 | [Groq](../providers/groq.md) | [Cerebras](../providers/cerebras.md)（试用） | 每秒 token 最快；Whisper 做语音转文字 |
| 编程智能体 | [Z.AI](../providers/z-ai.md)（GLM-4.7-Flash） | [NVIDIA NIM](../providers/nvidia-nim.md) · [OpenRouter](../providers/openrouter.md) | 工具调用好，有给 Claude Code 用的 Anthropic 端点 |
| 多试几个模型 | [OpenRouter](../providers/openrouter.md) | [Kilo AI Gateway](../providers/kilo-ai-gateway.md) | 一把密钥后面有几十个 `:free` 模型 |
| RAG / 嵌入 | [Voyage AI](../providers/voyage-ai.md)（2 亿免费 token） | [Jina AI](../providers/jina-ai.md) · [Cloudflare](../providers/cloudflare-workers-ai.md) | 见[嵌入模型](../models/embeddings.md) |
| 图像生成 | [Cloudflare Workers AI](../providers/cloudflare-workers-ai.md)（FLUX.2） | [Pollinations](../providers/pollinations-ai.md) · [NovAI](../providers/novai.md) | 见[图像与视频模型](../models/image-and-video.md) |
| 东南亚语言 | [SEA-LION API](../providers/sea-lion-api.md) | [Cloudflare](../providers/cloudflare-workers-ai.md)（SEA-LION v4） | 针对东南亚语言调过 |
| 泰语 | [OpenTyphoon](../providers/opentyphoon.md) | — | 泰英 Typhoon 模型 |
| 印度语言 | [Sarvam AI](../providers/sarvam-ai.md)（试用） | — | 印度语言的对话、语音和翻译 |
| 韩语 | [KRAFTON Raon](../providers/krafton-raon.md) | — | Raon-1 mini，限时免费 |
| 欧盟数据驻留 | [OVH AI Endpoints](../providers/ovh-ai-endpoints.md) | [Munito](../providers/munito.md) · [Regolo](../providers/regolo-ai.md) | 欧盟托管；Munito 和 Regolo 零数据保留 |
| 私人数据 / 离线 | [Ollama](../local/README.md) | LM Studio | 数据不出本机 |

## 看清细则

| 要核对的 | 为什么重要 |
|---|---|
| **速率限制（RPM）** | 智能体和循环很快就会用完每分钟 20–30 次请求。 |
| **每日上限（RPD / 每日 token）** | 每天 50 次是演示，每天 1,000 次以上才够一个小项目。 |
| **信用卡 / 手机** | 💳 通常是一笔 0 美元的授权；📱 可能需要本地号码（例如中国号码）。 |
| **数据用途** | 有些免费额度会用你的提示做训练，或把它们记下来。见[隐私与商用](privacy-and-commercial-use.md)。 |
| **商用** | 试用密钥（例如 Cohere）可能只允许评估。 |
| **稳定性** | 网关经常轮换免费模型。查看[变更记录](../changelog/free-tier-changes.md)。 |

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
