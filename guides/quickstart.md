<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🚀 快速开始：2 分钟发出第一次免费 AI API 调用

本仓库里几乎每家提供商都使用 **OpenAI Chat Completions** 格式。换提供商时，你只改**三样东西**：

| 是什么 | 去哪里找 |
|---|---|
| **Base URL** | 每个[提供商页面](../providers/README.md)上 |
| **API 密钥** | 提供商页面上的「获取密钥」链接 |
| **模型 ID** | 提供商页面上的「免费模型」表 |

## 1. 领一把免费密钥（不用信用卡）

挑一家。每家大约 2 分钟：

- **[Google AI Studio](../providers/google-ai-studio.md)**：Gemini Flash 模型，长上下文，支持图像。用 Google 账号登录。
- **[Groq](../providers/groq.md)**：响应最快（GPT-OSS 120B、Qwen3.8 27B、Whisper）。
- **[OpenRouter](../providers/openrouter.md)**：一把密钥后面有几十个 `:free` 模型。
- **完全不用账号：** [BlockRun](../providers/blockrun.md)（无密钥）或 [Kilo AI Gateway](../providers/kilo-ai-gateway.md)（匿名，每 IP 每小时 200 次请求）。

写进环境变量：

```bash
export GROQ_API_KEY="gsk_..."        # 绝不要把密钥提交进 git
```

## 2. 发出调用

### curl

```bash
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "用一句话解释速率限制"}]}'
```

### Python

```bash
pip install openai
```

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "用一句话解释速率限制"}],
)
print(reply.choices[0].message.content)
```

### JavaScript / TypeScript

```bash
npm install openai
```

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.groq.com/openai/v1", apiKey: process.env.GROQ_API_KEY });
const reply = await client.chat.completions.create({
  model: "openai/gpt-oss-120b",
  messages: [{ role: "user", content: "用一句话解释速率限制" }],
});
console.log(reply.choices[0].message.content);
```

### 零注册（现在就能试）

```bash
curl https://blockrun.ai/api/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "nvidia/nemotron-3.5-lightning", "messages": [{"role": "user", "content": "你好"}]}'
```

## 3. 改一行就能换提供商

同一份代码，换一家提供商：改 base URL、密钥和模型。

| 提供商 | `base_url` | 示例 `model` |
|---|---|---|
| [Google AI Studio](../providers/google-ai-studio.md) | `https://generativelanguage.googleapis.com/v1beta/openai` | `gemini-3.8-flash` |
| [Groq](../providers/groq.md) | `https://api.groq.com/openai/v1` | `openai/gpt-oss-120b` |
| [OpenRouter](../providers/openrouter.md) | `https://openrouter.ai/api/v1` | `google/gemma-4-31b-it:free` |
| [NVIDIA NIM](../providers/nvidia-nim.md) | `https://integrate.api.nvidia.com/v1` | `z-ai/glm-5.3-flash` |
| [Z.AI](../providers/z-ai.md) | `https://api.z.ai/api/paas/v4` | `glm-4.7-flash` |
| [Cloudflare Workers AI](../providers/cloudflare-workers-ai.md) | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | `@cf/openai/gpt-oss-120b` |
| [Ollama（本地）](../local/README.md) | `http://localhost:11434/v1` | `gpt-oss:20b` |

## 4. 列出你的密钥能用的模型

免费模型名单每周都在变。直接问提供商：

```bash
curl https://api.groq.com/openai/v1/models -H "Authorization: Bearer $GROQ_API_KEY"
```

## 下一步

- 撞上限了？→ [故障转移与速率限制](failover-and-rate-limits.md)（以及现成的[故障转移客户端](../examples/python/failover.py)）
- 想放进 Claude Code？→ [用免费模型跑 Claude Code](claude-code-with-free-models.md)
- 在做智能体或 RAG 应用？→ [框架](frameworks.md)

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
