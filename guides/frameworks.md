<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🧱 在框架里使用免费模型

下面每个框架都能访问 **OpenAI 兼容**端点，所以本仓库里的每家提供商都能用。模式始终一样：**base URL + API 密钥 + 模型 ID**。示例用的是 [Groq](../providers/groq.md)；可以换成[名单](../providers/README.md)里的任意一家。

## Python

### OpenAI SDK（其他一切的基础）

```python
from openai import OpenAI
client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
```

### LangChain

```python
from langchain_openai import ChatOpenAI  # pip install langchain-openai
llm = ChatOpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"], model="openai/gpt-oss-120b")
print(llm.invoke("hello").content)
```

### LlamaIndex

```python
from llama_index.llms.openai_like import OpenAILike  # pip install llama-index-llms-openai-like
llm = OpenAILike(api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"],
                 model="openai/gpt-oss-120b", is_chat_model=True)
```

### Pydantic AI

```python
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

model = OpenAIChatModel("openai/gpt-oss-120b",
    provider=OpenAIProvider(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"]))
agent = Agent(model)
```

### CrewAI

```python
from crewai import LLM
llm = LLM(model="openai/openai/gpt-oss-120b", base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
```

<sub>CrewAI 经由 LiteLLM 路由：第一个 `openai/` 告诉它使用 OpenAI 兼容客户端，剩下的是提供商的模型 ID。</sub>

### LiteLLM

```python
import litellm
r = litellm.completion(model="openai/openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1",
                       api_key=os.environ["GROQ_API_KEY"], messages=[{"role": "user", "content": "hi"}])
```

LiteLLM 对很多提供商还有原生前缀（`groq/`、`gemini/`、`openrouter/`、`cerebras/`、`nvidia_nim/`……），以及带故障转移的代理服务器：见[故障转移与速率限制](failover-and-rate-limits.md)。

### OpenAI Agents SDK

```python
from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled
from openai import AsyncOpenAI

client = AsyncOpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
set_tracing_disabled(True)   # 追踪默认会上传到 OpenAI
agent = Agent(name="helper", model=OpenAIChatCompletionsModel(model="openai/gpt-oss-120b", openai_client=client))
print(Runner.run_sync(agent, "hello").final_output)
```

### smolagents · DSPy · Agno · Google ADK

```python
# smolagents
from smolagents import OpenAIServerModel
model = OpenAIServerModel(model_id="openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])

# DSPy
import dspy
dspy.configure(lm=dspy.LM("openai/openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"]))

# Agno
from agno.models.openai.like import OpenAILike
model = OpenAILike(id="openai/gpt-oss-120b", base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])

# Google ADK（经由 LiteLLM）
from google.adk.models.lite_llm import LiteLlm
model = LiteLlm(model="openai/openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
```

## JavaScript / TypeScript

### Vercel AI SDK

```ts
import { createOpenAICompatible } from "@ai-sdk/openai-compatible";
import { generateText } from "ai";

const groq = createOpenAICompatible({ name: "groq", baseURL: "https://api.groq.com/openai/v1", apiKey: process.env.GROQ_API_KEY });
const { text } = await generateText({ model: groq("openai/gpt-oss-120b"), prompt: "hello" });
```

### LangChain.js

```ts
import { ChatOpenAI } from "@langchain/openai";
const llm = new ChatOpenAI({ model: "openai/gpt-oss-120b", apiKey: process.env.GROQ_API_KEY,
  configuration: { baseURL: "https://api.groq.com/openai/v1" } });
```

## 无代码

| 工具 | 在哪里设置 |
|---|---|
| **n8n** | 凭据 → *OpenAI* → 把 **Base URL** 设成提供商的 URL；在节点里按 ID 选择模型。 |
| **Dify** | 设置 → 模型供应商 → **OpenAI-API-compatible** → 填入 base URL、密钥和模型名。 |
| **Open WebUI** | 管理 → 设置 → 连接 → **OpenAI API** → 添加 base URL 和密钥。模型会自动出现。 |

## 提示

- 如果框架坚持要一个它认识的模型名，找「OpenAI-like」或「OpenAI-compatible」类（上面已经列出）。
- 工具调用、JSON 模式和视觉取决于**模型**，不取决于框架。查看提供商页面。
- 做嵌入时，同一个 base URL 通常也提供 `/embeddings`：见[嵌入模型](../models/embeddings.md)。

更多工具（Claude Code、Cursor、Codex CLI、OpenCode）：**[编程工具配置](../tools/coding-tools.md)**。

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
