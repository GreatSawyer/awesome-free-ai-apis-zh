**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

# 🇨🇳 中国平台与需手机验证的提供商（13）

这些提供商需要**手机验证**（常常是中国大陆号码），或者运行在中国区域的平台上。其中不少额度很大，但从中国境外注册可能很困难。ModelScope、SiliconFlow（.cn）、智谱 BigModel 和火山引擎通常需要实名认证。

<sub>**注册：** 🔓 无需账号 · ✉️ 仅邮箱或 OAuth · 📱 手机验证 · 💳 需绑定信用卡（通常不会扣款）。**Anthropic API** = 可直接用于 Claude Code。🆕 = 本月新增。</sub>

| 提供商 | 类型 | 免费内容 | 限额 | 注册 | OpenAI API | Anthropic API | 免费模型 | 密钥 |
|---|---|---|---|---|---|---|---|---|
| [ModelScope](../providers/modelscope.md) | 🟢 免费额度 | 21 个免费模型，无需信用卡 | 并发随平台负载动态限制 · 按 Magicubes 计数：每次调用大约 0.5、1 或 2，取决于模型大小 | 📱 手机 | ✅ | — | 21 | [获取密钥](https://modelscope.cn) |
| [NVIDIA NIM](../providers/nvidia-nim.md) | 🟢 免费额度 | 没有公布积分数额：面向开发的免费、有速率限制的试用端点；期限：试用（未公布到期日） | 约 40 RPM（因模型而异，未公布） | 📱 手机 | ✅ | — | 16 | [获取密钥](https://build.nvidia.com/explore/discover) |
| [SiliconFlow](../providers/siliconflow.md) | 🟢 免费额度 | 1 美元；期限：一次性（所有账号的起步积分） | 免费模型有固定限额，登录后在控制台显示 · 公开网站未公布 | 📱 手机 | ✅ | — | 7 | [获取密钥](https://www.siliconflow.cn/pricing) |
| [Zhipu BigModel (China)](../providers/zhipu-bigmodel.md) | 🟢 免费额度 | 6 个免费模型，无需信用卡 | 免费 Flash 模型并发很低（据报 GLM-4.7-Flash 为 1 个并发请求） | 📱 手机 | ✅ | — | 6 | [获取密钥](https://docs.bigmodel.cn/cn/guide/start/model-overview) |
| [iFlytek Spark Lite](../providers/iflytek-spark-lite.md) | 🟢 免费额度 | 1 个免费模型，无需信用卡 | HTTP 文档未公布 | 📱 手机 | ✅ | — | 1 | [获取密钥](https://www.xfyun.cn/doc/spark/HTTP调用文档.html) |
| [SenseNova (SenseTime)](../providers/sensenova.md) | 🟢 免费额度 | 1 个免费模型，无需信用卡 | 未公布 | 📱 手机 | ✅ | — | 1 | [获取密钥](https://www.sensenova.cn/token-plan) |
| [AMD Radeon Cloud (Token Factory)](../providers/amd-radeon-cloud.md) | 🔁 会续期 | 7 个免费模型，无需信用卡 | 每账号 20 RPM，每 API 密钥 30 RPM，每 IP 120 RPM，每密钥 8 个并发请求 · 每账号以点数（pts）计的每日上限；00:00 UTC+8 重置 | 📱 手机 | ✅ | — | 7 | [获取密钥](https://developer.amd.com.cn/radeon/tokenfactory) |
| [Munito AI](../providers/munito.md) 🆕 | 🔁 会续期 | 验证过手机号的新账号，在有容量时可以使用免费档 | 每日免费额度（定价页未公布数额） | 📱 手机 | ✅ | ✅ | 5 | [获取密钥](https://console.munito.ai/) |
| [Gonka Broker](../providers/gonka-broker.md) | 🔁 会续期 | 3 个免费模型，无需信用卡 | 网络限额（见 docs.gonkabroker.com 的 Limits & Quotas） · 短信验证后每月赠送免费 token（不累积） | 📱 手机 | ✅ | ✅ | 3 | [获取密钥](https://gonkabroker.com) |
| [Moark (Gitee AI)](../providers/moark.md) | 🔁 会续期 | 3 个免费模型，无需信用卡 | 每位用户每天 100 次免费调用（免费体验访问令牌） | 📱 手机 | ✅ | ✅ | 3 | [获取密钥](https://moark.com/docs/FAQ) |
| [Hyperbolic](../providers/hyperbolic.md) | 🎁 试用 | 手机验证后 1 美元（免费档）；期限：一次性 | 每把 API 密钥每分钟 300 次请求 | 📱 手机 | ✅ | — | 5 | [获取密钥](https://app.hyperbolic.xyz/) |
| [Volcengine Ark (ByteDance Doubao)](../providers/volcengine-ark.md) | 🎁 试用 | 新账号的免费试用 token 配额（数额未公布） | 列出的模型最高 500 RPM 和 100 万 TPM（不保证） | 📱 手机 | ✅ | — | 3 | [获取密钥](https://www.volcengine.com/product/ark) |
| [Sarvam AI](../providers/sarvam-ai.md) | 🎁 试用 | 注册送 100 印度卢比免费积分；期限：一次性；积分不过期（据第三方名单） | 未公布 | 📱 手机 | ✅ | — | 2 | [获取密钥](https://www.sarvam.ai/api-pricing) |

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
