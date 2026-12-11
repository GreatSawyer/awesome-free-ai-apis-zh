<!-- nav -->
**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**
<!-- /nav -->

# 🔒 隐私与商用

「免费」常常是用**数据**换的。在发送任何真实内容之前，先弄清谁能看到它，以及你是否被允许拿它去上线。

## 短版本

| 情况 | 稳妥的选择 |
|---|---|
| 个人、客户或公司数据 | **本地**（[Ollama、LM Studio](../local/README.md)），或一家书面承诺**零保留**的提供商 |
| 欧盟个人数据（GDPR） | 欧盟托管：[OVH AI Endpoints](../providers/ovh-ai-endpoints.md)、[Munito](../providers/munito.md)、[Regolo](../providers/regolo-ai.md)、[Scaleway](../providers/scaleway-generative-apis.md) |
| 开源代码、公开数据、学习 | 本仓库里的任意提供商 |
| 商业产品 | 条款允许生产使用的提供商，**并准备好付费后备** |

## 自称会记录或使用提示的提供商

这些是核验时写进提供商备注的。请始终自己阅读当前条款。

| 提供商 | 他们怎么说 |
|---|---|
| [Logfare](../providers/logfare.md) | 记录每一次请求（提示、补全、元数据）；去除个人身份信息后，可能用于内部评估数据集。有退出页面。 |
| [FreeInference](../providers/freeinference.md) | 研究服务；请求可能因研究而被记录，匿名化的智能体轨迹也曾被发表。 |
| [Google AI Studio](../providers/google-ai-studio.md) | 免费额度的提示可能被用来改进 Google 产品。 |
| [OpenTyphoon](../providers/opentyphoon.md) | 收集使用数据以改进模型。 |
| [BlockRun](../providers/blockrun.md) | 免费模型跑在上游免费额度上，那些条款可能允许主机使用提示。 |
| 网关的 `:free` 模型（[OpenRouter](../providers/openrouter.md)、[Kilo](../providers/kilo-ai-gateway.md)、[AIHubMix](../providers/aihubmix.md)……） | 免费路线的上游主机可能记录输入或拿去训练。请核对每个模型的数据政策。 |

宣传**零数据保留**的提供商包括 [Munito](../providers/munito.md)、[Regolo](../providers/regolo-ai.md) 和 [Wallaby](../providers/wallaby.md)（不记录内容）。

## 商用

- **试用密钥可能只允许评估。** 例如：[Cohere](../providers/cohere.md) 的试用密钥（每月 1,000 次调用）用于测试，不用于生产。
- **有些模型自带许可证**（例如某些开源权重模型的非商业研究许可）。提供商免费，并不改变模型许可证。
- **没有人保证免费额度的可用性。** 生产应用需要付费后备，或者至少在多家提供商之间做[故障转移](failover-and-rate-limits.md)。
- **地区限制：** 有些免费额度在部分国家不可用（例如 Gemini API 的地区可用性），中国平台往往需要实名认证。

## 好习惯

1. 把密钥放在环境变量或密钥管理器里，**绝不要放进 git**（本仓库的 `.gitignore` 已经忽略 `.env`）。
2. 每个应用用自己的密钥，这样撤销一把不会弄坏其余的。
3. 不需要时，把姓名、邮箱和 ID 从提示里去掉。
4. 优先选公布了数据政策的提供商，免费额度变化时再核对一次。

> [!NOTE]
> 本页是实用指引，不是法律意见。条款会变；始终以提供商自己的条款为准。

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
