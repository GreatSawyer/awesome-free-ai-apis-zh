<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🤖 用免费模型跑 Claude Code

[Claude Code](https://code.claude.com/docs/en/overview) 使用的是 **Anthropic Messages API**（`/v1/messages`），不是 OpenAI Chat Completions API。因此用免费模型跑它有三条路：

| 方案 | 适用于 | 工作量 |
|---|---|---|
| **[A. 原生 Anthropic 端点](#方案-a自带-anthropic-端点的提供商)** | 自己就会说 `/v1/messages` 的提供商 | ⭐ 3 个环境变量 |
| **[B. 代理](#方案-b任意-openai-兼容提供商经代理访问)** | 本仓库里任意一家 OpenAI 兼容提供商 | ⭐⭐ 一个本地小代理 |
| **[C. 完全本地](#方案-c完全本地可离线)** | 你机器上的 Ollama / LM Studio | ⭐⭐ 一块像样的 GPU 或 Apple 芯片 |

> [!IMPORTANT]
> 免费的开源模型**不是 Claude**。它们适合日常修改、测试、文档和脚本，但在困难任务上，多步推理会弱一些。智能体会**连续发出很多次请求**，所以请选每分钟至少大约 30 次请求的提供商，或使用故障转移代理。

---

## 方案 A：自带 Anthropic 端点的提供商

设三个变量再启动：

```bash
export ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic"
export ANTHROPIC_AUTH_TOKEN="你的-z-ai-密钥"
export ANTHROPIC_MODEL="glm-4.7-flash"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="glm-4.5-flash"   # Claude Code 用于后台任务的「小而快」模型
claude
```

| 提供商 | `ANTHROPIC_BASE_URL` | 合适的免费 `ANTHROPIC_MODEL` | 说明 |
|---|---|---|---|
| [Z.AI](../providers/z-ai.md) | `https://api.z.ai/api/anthropic` | `glm-4.7-flash` | Flash 模型大约每秒 1 次、每天约 1,000 次。邮箱注册。 |
| [FreeInference](../providers/freeinference.md) | `https://freeinference.org/anthropic` | `deepseek-v4-flash` | 哈佛 SEAS 的研究服务。请求可能因研究而被记录。 |
| [OpenRouter](../providers/openrouter.md) | `https://openrouter.ai/api` | 任意 `:free` 模型，例如 `google/gemma-4-31b-it:free` | 每天免费 50 次（一次性充值 10 美元后每天 1,000 次）。 |
| [Logfare](../providers/logfare.md) | `https://logfare.ai` | `logfare/auto` | 记录每一次请求。绝不要用在私有代码上。 |
| [AIHubMix](../providers/aihubmix.md) · [Gonka Broker](../providers/gonka-broker.md) · [Moark](../providers/moark.md) · [Token Harbor](../providers/token-harbor.md) · [Munito](../providers/munito.md) · [Wallaby](../providers/wallaby.md) | 见各家文档 | 见提供商页面 | 这些也记录了 Anthropic 格式的端点。 |

始终保持最新的完整名单：**[Anthropic 兼容的提供商](../providers/anthropic-compatible.md)**。

### 让它一直生效

把同样的值写进 `~/.claude/settings.json`（所有项目）或 `.claude/settings.json`（单个项目）：

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.z.ai/api/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "你的-z-ai-密钥",
    "ANTHROPIC_MODEL": "glm-4.7-flash",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-4.5-flash"
  }
}
```

现成文件在 [`examples/claude-code/settings.free.json`](../examples/claude-code/settings.free.json)。不要提交含有密钥的设置文件：放到 `.claude/settings.local.json`，它已被 git 忽略。

---

## 方案 B：任意 OpenAI 兼容提供商，经代理访问

在你的机器上跑一个小代理：它接受 Anthropic 请求，再转发给一家 OpenAI 兼容提供商。两个常用选择：

### LiteLLM 代理（同时给你故障转移）

```bash
pip install 'litellm[proxy]'
export GROQ_API_KEY=... CEREBRAS_API_KEY=... OPENROUTER_API_KEY=...
litellm --config examples/claude-code/litellm-config.yaml --port 4000
```

然后让 Claude Code 指向它：

```bash
export ANTHROPIC_BASE_URL="http://localhost:4000"
export ANTHROPIC_AUTH_TOKEN="sk-local-anything"
export ANTHROPIC_MODEL="free-coder"        # 配置里的 model_name
claude
```

[本仓库的配置](../examples/claude-code/litellm-config.yaml) 定义了一个 `free-coder` 模型，背后是**三家免费提供商**。一家返回 HTTP 429 时，LiteLLM 会转到下一家。

### claude-code-router

[claude-code-router](https://github.com/musistudio/claude-code-router) 是专门为此做的社区代理。安装后，把提供商（base URL + 密钥 + 模型）写进它的配置，再通过它启动 Claude Code（`ccr code`）。它也可以把后台、长上下文和「思考」请求分给不同的免费模型。

---

## 方案 C：完全本地、可离线

没有限额，没有账号，数据不出本机。Ollama 和 LM Studio 都提供 Anthropic 兼容端点：

```bash
ollama pull gpt-oss:20b          # 约 13 GB；也可以按内存选 qwen3.8:27b / gemma4:12b
export ANTHROPIC_BASE_URL="http://localhost:11434"
export ANTHROPIC_AUTH_TOKEN="ollama"
export ANTHROPIC_MODEL="gpt-oss:20b"
claude
```

LM Studio：在应用里启动服务器（Developer 标签），然后把 `http://localhost:1234` 当作 base URL。更多工具和硬件建议：[本地与自托管](../local/README.md)。

---

## 排查

| 现象 | 处理 |
|---|---|
| `404` 或 `model not found` | `ANTHROPIC_MODEL` 不对。用提供商页面上的精确 ID，包括 `google/` 这样的前缀或 `:free` 这样的后缀。 |
| 任务做到一半出现 `429 Too Many Requests` | 免费额度用完了。用方案 B，接 2 到 3 家提供商，或等窗口重置。 |
| 工具调用失败或打转 | 有些小模型不擅长工具。换更大的模型（GLM-4.7-Flash、GPT-OSS 120B、Qwen3.8 27B、DeepSeek V4 Flash）。 |
| 后台任务打到了付费模型 | 把 `ANTHROPIC_DEFAULT_HAIKU_MODEL` 也设成一个免费模型。 |
| 大仓库上报上下文错误 | 选长上下文模型（Gemini Flash、Nemotron 3.5 Lightning、带 1M 上下文的 DeepSeek V4 Flash），或更常使用 `/compact`。 |

## 另见

- [编程工具配置](../tools/coding-tools.md)：Cursor、Codex CLI、OpenCode
- [故障转移与速率限制](failover-and-rate-limits.md)
- Claude Code 的技能、智能体、MCP 服务器和钩子：**[quants.md](https://quants.md)**

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
