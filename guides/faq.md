<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# ❓ 常见问题

### 这些 API 真的免费吗？

是的，但有限额。没有一家是不限量的：每家免费额度都有速率限制、每日上限或积分数额，写在各自的[提供商页面](../providers/README.md)上。唯一真正不限量的办法，是在[本地](../local/README.md)跑模型。

### 三种类型有什么区别？

- 🟢 **永久免费额度：** 持续的免费访问；配额每分钟 / 每天 / 每月重置。
- 🔁 **可续期积分：** 一笔会重新加满的免费额度（每日 token、每 4 周 1 美元、每月 5 美元……）。
- 🎁 **一次性试用：** 注册时赠送的积分或 token。用完就没了。

### 为什么没有［某家知名提供商］？

要么它现在没有免费 API 额度，要么免费额度已经结束。去[坟场](../changelog/graveyard.md)看看：DeepSeek、Mistral、Together、SambaNova、Hugging Face 积分、GitHub Models、xAI 等，都在 2026 年变过。如果哪一家恢复了，请提交 issue。

### 为什么不收录免费的 GPT / Claude / Grok API？

发放「免费」闭源模型的网站，几乎都是在转卖共享的、泄露的或被滥用的密钥。它们违反模型所有者的条款，会消失，还可能记录你发送的一切。这份名单只收录提供**自己的模型**或**开源权重模型**的提供商，以及模型所有者自己的官方免费额度（例如 Google AI Studio 里的 Gemini）。

### 我的密钥突然不能用了。怎么回事？

按可能性从高到低：（1）你撞上了每日上限，等它重置；（2）你调用的模型改成付费或已下线，调用 `GET /models` 再换一个；（3）免费额度变了，查看提供商页面和[变更记录](../changelog/free-tier-changes.md)。

### 「OpenAI 兼容」是什么意思？

提供商接受与 OpenAI Chat Completions API 相同的请求格式，所以官方 `openai` SDK（以及几乎所有框架）只要改 `base_url` 就能用。上次核验时，这里 89 家提供商中有 84 家是 OpenAI 兼容的。

### 「Anthropic 兼容」是什么意思？

提供商也接受 Anthropic Messages API（`/v1/messages`）。**Claude Code** 用的就是这个，所以这些提供商不用代理就能在 Claude Code 里使用。见[用免费模型跑 Claude Code](claude-code-with-free-models.md)。

### 免费额度能用于生产环境吗？

可以，但要准备好它会变。选条款允许商用的提供商，至少在两家之间做[故障转移](failover-and-rate-limits.md)，并留一个付费后备。请阅读[隐私与商用](privacy-and-commercial-use.md)。

### 多注册几个账号来换更多配额，可以吗？

不行。这几乎违反每家提供商的条款，而滥用是免费额度被关掉的首要原因。改成叠**不同的**提供商。

### 哪个免费模型「最好」？

每个月都在变。2026 年 12 月的经验是：**Gemini 3.8 Flash**（Google AI Studio）做全能选手，**GPT-OSS 120B** 和 **Qwen3.8 27B** 覆盖面广，**GLM-4.7-Flash** 和 **DeepSeek V4 Flash** 适合编程智能体，**Nemotron 3.5 Lightning** / **Nemotron 3 Ultra** 适合长上下文。见[多家都有的模型](../models/multi-provider.md)。

### 这份名单多久核验一次？

每家提供商都有「最近核验」日期。数据在 [`data/`](../data)，每月一次的 CI 任务会检查每个链接，变更记在[变更记录](../changelog/free-tier-changes.md)里。发现过时了？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)。

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
