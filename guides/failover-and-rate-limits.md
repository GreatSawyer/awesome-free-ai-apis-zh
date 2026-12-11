<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🔁 故障转移与速率限制

每家免费额度都有限制。办法不是去找一家不限量的（没有），而是**叠几家**，一家拒绝时换下一家。

## 这些限额是什么意思

| 术语 | 含义 | 免费档常见值 |
|---|---|---|
| **RPM** | 每分钟请求数 | 5–60 |
| **RPD** | 每天请求数 | 50–14,400 |
| **TPM / TPD** | 每分钟 / 每天 token 数 | 8K TPM，20 万–100 万 TPD |
| **并发** | 同时在途的请求数 | 1–5 |
| **Neurons / 积分** | 提供商自己的单位（Cloudflare 的 neurons、ModelScope 的 Magicubes……） | 各不相同 |

超出之后，你会收到 **HTTP 429 Too Many Requests**，常常还带一个 `Retry-After` 头，告诉你要等多少秒。

## 规则 1：有礼貌地退避

只在短的、按分钟计算的限额上重试**同一家**提供商，使用指数退避和 `Retry-After`：

```python
import time, random

def with_backoff(call, tries=4):
    for i in range(tries):
        try:
            return call()
        except Exception as e:                      # SDK 里是 openai.RateLimitError
            status = getattr(e, "status_code", None)
            if status != 429 or i == tries - 1:
                raise
            retry_after = float(getattr(getattr(e, "response", None), "headers", {}).get("retry-after", 0) or 0)
            time.sleep(retry_after or (2 ** i + random.random()))
```

## 规则 2：故障转移到另一家提供商

每日上限等也没用：换一家。同一个模型常常在多家主机上免费（见[多家都有的模型](../models/multi-provider.md)）。例如 **GPT-OSS 120B** 在 Groq、Cloudflare Workers AI、OVH、Inferbase、Runcrate、NLP Cloud 等处免费（Cerebras、Fireworks 和 Scaleway 还有试用）。

一个完整、依赖很少的客户端在 **[`examples/python/failover.py`](../examples/python/failover.py)**：

```bash
export GROQ_API_KEY=... GEMINI_API_KEY=... OPENROUTER_API_KEY=...
python examples/python/failover.py "写一首关于速率限制的俳句"
```

它按顺序尝试每家提供商，跳过没有密钥的，在 429 / 5xx / 超时后继续，并记住哪一家正在冷却。

## 规则 3：让路由器来做

[LiteLLM](https://docs.litellm.ai) 可以把几家免费提供商放在同一个既兼容 OpenAI、**也**兼容 Anthropic 的端点后面，带重试、冷却和回退：

```yaml
# examples/claude-code/litellm-config.yaml（节选）
model_list:
  - model_name: free-coder
    litellm_params: { model: groq/openai/gpt-oss-120b, api_key: os.environ/GROQ_API_KEY }
  - model_name: free-coder
    litellm_params: { model: openrouter/google/gemma-4-31b-it:free, api_key: os.environ/OPENROUTER_API_KEY }
router_settings:
  routing_strategy: simple-shuffle
  num_retries: 2
  allowed_fails: 1
  cooldown_time: 60
```

[OpenRouter](../providers/openrouter.md)、[Requesty](../providers/requesty.md) 和 [Kilo](../providers/kilo-ai-gateway.md) 这类网关也内置了模型之间的回退。

## 规则 4：少发请求

- **缓存**相同的提示（开发时，一个 dict 或 SQLite 缓存就能省下很多）。
- **合并**：一次请求要 10 条，而不是发 10 次请求。
- **小活给小模型**：分类和抽取不需要 120B 的模型。
- **流式输出**，拿到需要的内容就停。
- **裁剪上下文**：通常先撞上的是每分钟 token 上限，而不是每分钟请求数。

## 请不要滥用免费额度

注册很多账号或轮换密钥来绕过限额，违反大多数提供商的条款，也是免费额度消失的原因（见[坟场](../changelog/graveyard.md)）。叠**不同的**提供商，不要叠虚假账号。

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
