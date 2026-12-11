**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# 🛠️ 在你的工具里使用免费模型（19）

几乎每个工具都只需要同样三样东西：**base URL**、**API 密钥**、**模型 ID**。这三项都写在每个[提供商页面](../providers/README.md)上。

## 编程助手

### [Claude Code](https://code.claude.com/docs/en/overview) · 命令行

需要 Anthropic Messages API（/v1/messages），不是 OpenAI Chat Completions。使用带原生 Anthropic 端点的提供商（OpenRouter、Z.AI、FreeInference、本地 Ollama、LM Studio），或在只支持 OpenAI 的提供商前面加一个转换代理（LiteLLM、claude-code-router）。务必设置 ANTHROPIC_MODEL。

```text
export ANTHROPIC_BASE_URL=<Anthropic 兼容 URL>; export ANTHROPIC_AUTH_TOKEN=<密钥>; export ANTHROPIC_MODEL=<模型 id>  （例如 Z.AI：https://api.z.ai/api/anthropic + glm-4.7-flash）
```

### [Codex CLI](https://github.com/openai/codex) · 命令行

在 ~/.codex/config.toml 里加一个提供商块，wire_api = "chat"。

```text
~/.codex/config.toml
```

### [Cursor](https://cursor.com) · IDE

设置 > Models > 打开「Override OpenAI Base URL」，粘贴提供商的 base URL 和密钥，再用模型 ID 添加模型（例如 Groq 的 https://api.groq.com/openai/v1 + openai/gpt-oss-120b）。一次只能启用一个自定义 base URL；补全仍然使用 Cursor 的模型。

```text
Settings > Models
```

### [OpenCode](https://opencode.ai) · 命令行

使用 /connect，或按提供商设置环境变量（例如 GROQ_API_KEY、GOOGLE_API_KEY）。

```text
/connect 或环境变量
```

## 框架 / 应用

### [LangChain (Python)](https://docs.langchain.com/oss/python/langchain/overview) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install langchain-openai
```

### [LangChain.js](https://docs.langchain.com/oss/javascript/langchain/overview) · JavaScript / TypeScript

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
npm install @langchain/openai
```

### [LlamaIndex](https://www.llamaindex.ai) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install llama-index-llms-openai-like
```

### [CrewAI](https://www.crewai.com) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install crewai
```

### [Pydantic AI](https://pydantic.dev/docs/ai/overview/) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install pydantic-ai
```

### [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install openai-agents
```

### [Vercel AI SDK](https://ai-sdk.dev) · JavaScript / TypeScript

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
npm install ai @ai-sdk/openai-compatible
```

### [LiteLLM](https://www.litellm.ai) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install litellm
```

### [Agno](https://www.agno.com) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install agno openai
```

### [smolagents (Hugging Face)](https://huggingface.co/docs/smolagents) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install smolagents openai
```

### [DSPy](https://dspy.ai/current/) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install dspy
```

### [Google ADK](https://adk.dev/) · Python

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
pip install google-adk litellm
```

### [n8n](https://n8n.io) · 无代码

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
仅在设置中
```

### [Dify](https://dify.ai) · 无代码

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
仅在设置中
```

### [Open WebUI](https://openwebui.com) · 无代码

把 OpenAI 兼容客户端指向任意免费提供商的 base URL，并填上它的密钥和一个免费模型 ID。

```text
仅在设置中
```


---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
