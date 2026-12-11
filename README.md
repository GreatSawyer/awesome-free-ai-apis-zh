<div align="center">

<a href="https://github.com/RitOnchain/awesome-free-ai-apis">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome Free AI APIs：值得拥有的每一个免费 LLM API 密钥，已核验，并附带 Claude Code 配置" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-free-ai-apis)
[![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=flat-square&logo=github&color=D97757&label=%E6%A0%87%E6%98%9F)](https://github.com/RitOnchain/awesome-free-ai-apis/stargazers)
[![提供商](https://img.shields.io/badge/%E5%85%8D%E8%B4%B9%E6%8F%90%E4%BE%9B%E5%95%86-89-D97757?style=flat-square)](providers/README.md)
[![模型](https://img.shields.io/badge/%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B-458-D97757?style=flat-square)](models/README.md)
[![无需信用卡](https://img.shields.io/badge/%E6%97%A0%E9%9C%80%E4%BF%A1%E7%94%A8%E5%8D%A1-82-D97757?style=flat-square)](providers/no-card.md)
[![最近核验](https://img.shields.io/badge/%E6%9C%80%E8%BF%91%E6%A0%B8%E9%AA%8C-2026--12--10-1f7a5a?style=flat-square)](changelog/free-tier-changes.md)
[![检查](https://img.shields.io/github/actions/workflow/status/RitOnchain/awesome-free-ai-apis/checks.yml?branch=main&style=flat-square&label=%E6%A3%80%E6%9F%A5&logo=github)](https://github.com/RitOnchain/awesome-free-ai-apis/actions/workflows/checks.yml)
[![许可](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![学数学](https://img.shields.io/badge/%E5%AD%A6%E6%95%B0%E5%AD%A6-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code 工具](https://img.shields.io/badge/Claude_Code_%E5%B7%A5%E5%85%B7-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🔑 提供商](providers/README.md)** &nbsp;·&nbsp;
**[🧠 模型](models/README.md)** &nbsp;·&nbsp;
**[🤖 Claude Code](guides/claude-code-with-free-models.md)** &nbsp;·&nbsp;
**[🚀 快速开始](guides/quickstart.md)** &nbsp;·&nbsp;
**[🔁 故障转移](guides/failover-and-rate-limits.md)** &nbsp;·&nbsp;
**[💻 本地](local/README.md)** &nbsp;·&nbsp;
**[🪦 坟场](changelog/graveyard.md)**

<sub>⭐ 如果这份名单帮你省了钱，请给仓库标星，让更多人能找到它，并关注 <a href="https://x.com/RitOnchain">@RitOnchain</a>，几乎每天都有新的免费 AI API。</sub><br/><br/><a href="https://oneclickaeo.ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/oneclickaeo-supported-dark.png"><img alt="由 OneClick AEO 支持" src="assets/sponsors/oneclickaeo-supported-light.png" width="100%"></picture></a>

</div>

> **非官方简体中文译本。** 本仓库是 [Awesome Free AI APIs](https://github.com/RitOnchain/awesome-free-ai-apis) 的非官方中文翻译。原文署名：Awesome Free AI APIs by @RitOnchain - https://github.com/RitOnchain/awesome-free-ai-apis 。正文与数据已译为简体中文；代码、命令、模型名、提供商名称与链接保持原样。许可与原文相同（代码 MIT，文字与数据 CC BY 4.0），转载请保留上述署名。

---

## ⚡ 这是什么？

一份最完整、**人工核验过**的免费 AI API 名单，外加真正用起来需要的一切：base URL、模型 ID、真实限额、可复制的代码，以及 **Claude Code**、Cursor、Codex 和各主流框架的配置。

- 🔑 **89 家提供商**：32 家永久免费额度，29 家积分会续期，28 家一次性试用。**82 家不需要信用卡。**
- 🧠 **458 条免费模型路线**（263 个不同模型）：对话、推理、编程、视觉、嵌入、语音、图像和视频
- 🤖 **10 家提供商使用 Anthropic API**，可以直接接进 **Claude Code**
- 📄 **每家提供商一页**：什么免费、限额、注册门槛、base URL、每一个模型 ID，以及 curl、Python 和 Claude Code 片段
- 🔁 **方便做故障转移**：同一个模型最多在 15 家主机上免费，另有一个可运行的路由器，遇到 429 就轮换
- 🪦 **对变化诚实**：记录了 259 次变更，坟场里有 26 个已经结束的免费额度
- 🚫 **没有闭源模型的转卖商。** 这里不会出现用偷来或共享的密钥发放的「免费 GPT / Claude」。

> [!TIP]
> **最快的路径：** 从 [Google AI Studio](providers/google-ai-studio.md)、[Groq](providers/groq.md) 或 [OpenRouter](providers/openrouter.md) 领一把免费密钥（不用信用卡，大约 2 分钟），然后运行 [`examples/python/basic.py`](examples/python/basic.py)。想完全不注册？[BlockRun](providers/blockrun.md) 和 [Kilo AI Gateway](providers/kilo-ai-gateway.md) **连账号都不需要**。

[![问 Claude](https://img.shields.io/badge/%E9%97%AE_Claude%EF%BC%9A_%E6%90%AD%E5%BB%BA%E6%88%91%E7%9A%84%E5%85%8D%E8%B4%B9_AI_%E6%A0%88-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E5%88%9A%E7%9C%8B%E5%88%B0%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%EF%BC%8C%E4%B8%80%E4%BB%BD%E5%B7%B2%E6%A0%B8%E9%AA%8C%E7%9A%84%E5%90%8D%E5%8D%95%EF%BC%8C%E6%94%B6%E5%BD%95%E4%BA%86%2089%20%E5%AE%B6%E5%85%8D%E8%B4%B9%20AI%20API%20%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82%E8%AF%B7%E4%B8%80%E6%AC%A1%E5%8F%AA%E9%97%AE%E6%88%91%203%20%E4%B8%AA%E7%AE%80%E7%9F%AD%E9%97%AE%E9%A2%98%EF%BC%88%E6%88%91%E5%9C%A8%E5%81%9A%E4%BB%80%E4%B9%88%E3%80%81%E6%88%91%E6%89%80%E5%9C%A8%E7%9A%84%E5%9B%BD%E5%AE%B6%E6%88%96%E5%9C%B0%E5%8C%BA%E3%80%81%E8%83%BD%E5%90%A6%E7%BB%91%E5%AE%9A%E4%BF%A1%E7%94%A8%E5%8D%A1%E6%88%96%E9%AA%8C%E8%AF%81%E6%89%8B%E6%9C%BA%EF%BC%89%E3%80%82%E7%84%B6%E5%90%8E%E4%BB%8E%E8%BF%99%E4%BB%BD%E5%90%8D%E5%8D%95%E9%87%8C%E6%8C%89%E6%95%85%E9%9A%9C%E8%BD%AC%E7%A7%BB%E9%A1%BA%E5%BA%8F%E9%80%89%E5%87%BA%E6%9C%80%E9%80%82%E5%90%88%E6%88%91%E7%9A%84%203%20%E5%AE%B6%E5%85%8D%E8%B4%B9%E6%8F%90%E4%BE%9B%E5%95%86%EF%BC%8C%E5%91%8A%E8%AF%89%E6%88%91%E6%AF%8F%E6%8A%8A%E5%AF%86%E9%92%A5%E5%85%B7%E4%BD%93%E5%8E%BB%E5%93%AA%E9%A2%86%EF%BC%8C%E5%B9%B6%E7%BB%99%E6%88%91%E4%B8%80%E4%B8%AA%20Python%20%E6%96%87%E4%BB%B6%EF%BC%9A%E9%81%87%E5%88%B0%20HTTP%20429%20%E6%97%B6%E8%87%AA%E5%8A%A8%E5%88%87%E6%8D%A2%E5%88%B0%E4%B8%8B%E4%B8%80%E5%AE%B6%E3%80%82)

---

## 🧭 选一条路

| 我想… | 从这里开始 | 然后 |
|---|---|---|
| 🚀 **2 分钟拿到免费密钥** | [快速开始](guides/quickstart.md) | [如何选择提供商](guides/choosing-a-provider.md) |
| 🤖 **在 Claude Code 里用免费模型** | [用免费模型跑 Claude Code](guides/claude-code-with-free-models.md) | [Anthropic 兼容的提供商](providers/anthropic-compatible.md) |
| 🛠️ **Cursor / Codex / OpenCode / Cline** | [编程工具配置](tools/coding-tools.md) | [故障转移与速率限制](guides/failover-and-rate-limits.md) |
| 🧱 **做应用或智能体** | [框架](guides/frameworks.md) | [Python 示例](examples/README.md) |
| 💳 **不要信用卡、不要手机、不要折腾** | [不用信用卡的提供商](providers/no-card.md) | [永久免费额度](providers/permanent-free.md) |
| 🔢 **免费做嵌入 / RAG** | [嵌入模型](models/embeddings.md) | [隐私与商用](guides/privacy-and-commercial-use.md) |
| 🔒 **不限量且私密** | [本地与自托管](local/README.md) | [Claude Code 离线](guides/claude-code-with-free-models.md#方案-c完全本地可离线) |
| 🇪🇺 **欧盟托管 / GDPR** | [OVH AI Endpoints](providers/ovh-ai-endpoints.md) · [Munito](providers/munito.md) · [Regolo](providers/regolo-ai.md) | [隐私指南](guides/privacy-and-commercial-use.md) |

[![在 Claude Code 中打开](https://img.shields.io/badge/%E5%9C%A8_Claude_Code_%E4%B8%AD%E6%89%93%E5%BC%80-→-191919?style=for-the-badge&logo=claude&logoColor=D97757)](https://claude.ai/code/new?q=%E8%AF%B7%E9%98%85%E8%AF%BB%20README.md%E3%80%81data%2Fproviders.json%20%E5%92%8C%20guides%2Fchoosing-a-provider.md%E3%80%82%E4%B8%80%E6%AC%A1%E5%8F%AA%E9%97%AE%E6%88%91%203%20%E4%B8%AA%E7%AE%80%E7%9F%AD%E9%97%AE%E9%A2%98%EF%BC%88%E6%88%91%E5%9C%A8%E5%81%9A%E4%BB%80%E4%B9%88%E3%80%81%E6%88%91%E6%89%80%E5%9C%A8%E7%9A%84%E5%9B%BD%E5%AE%B6%E6%88%96%E5%9C%B0%E5%8C%BA%E3%80%81%E8%83%BD%E5%90%A6%E7%BB%91%E5%AE%9A%E4%BF%A1%E7%94%A8%E5%8D%A1%E6%88%96%E9%AA%8C%E8%AF%81%E6%89%8B%E6%9C%BA%EF%BC%89%EF%BC%8C%E7%84%B6%E5%90%8E%E6%8C%89%E6%95%85%E9%9A%9C%E8%BD%AC%E7%A7%BB%E9%A1%BA%E5%BA%8F%E6%8E%A8%E8%8D%90%E6%9C%80%E9%80%82%E5%90%88%E6%88%91%E7%9A%84%203%20%E4%B8%AA%E5%85%8D%E8%B4%B9%E6%8F%90%E4%BE%9B%E5%95%86%EF%BC%8C%E5%B9%B6%E5%86%99%E5%A5%BD%E5%8F%AF%E7%94%A8%E7%9A%84%20.env%20%E5%92%8C%E4%B8%80%E4%B8%AA%E4%BC%9A%E5%9C%A8%E5%AE%83%E4%BB%AC%E4%B9%8B%E9%97%B4%E8%BD%AE%E6%8D%A2%E7%9A%84%20Python%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E3%80%82&repo=GreatSawyer%2Fawesome-free-ai-apis-zh)

<sub>☝️ 在 Claude Code 里打开本仓库。Claude 会读完每家提供商，再给你搭一套能跑的个人免费 API 方案。</sub>

---

## 🏆 按需求挑选

| 如果你想要… | 用 | 注册 | 免费模型 |
|---|---|---|---|
| **最好的全能选手（长上下文、图像）** | [Google AI Studio](providers/google-ai-studio.md) | 无需信用卡 | Gemini 3.8 Flash, Gemini 3 Flash Preview, Gemini 3.1 Flash-Lite |
| **响应最快** | [Groq](providers/groq.md) | 无需信用卡 | GPT-OSS 120B, Qwen3.8 27B, GPT-OSS 20B |
| **一把密钥后面有很多免费模型** | [OpenRouter](providers/openrouter.md) | 无需信用卡 | Gemma 4 31B IT, Gemma 4 26B A4B IT, Nemotron 3.5 Super VL |
| **大型开源模型（GLM、Mistral Large、Nemotron）** | [NVIDIA NIM](providers/nvidia-nim.md) | 手机验证 | GLM-5.3 Flash, Gemma 4 31B IT, MiniMax M3.1 Flash |
| **完全不用账号就能试** | [Kilo AI Gateway](providers/kilo-ai-gateway.md) | 无需信用卡 | Nemotron 3.5 Super VL, Nemotron 3 Ultra 550B A55B, Nemotron 3.5… |
| **Claude Code（原生 Anthropic 端点）** | [Z.AI (GLM)](providers/z-ai.md) | 邮箱注册 | GLM-4.6V-Flash (vision), GLM-4.5-Flash, GLM-4.7-Flash |
| **一个免费方案里同时有文本、图像和语音模型** | [Cloudflare Workers AI](providers/cloudflare-workers-ai.md) | 无需信用卡 | GPT OSS 120B, Qwen3.8 27B, GLM 4.7 Flash |
| **托管在欧盟** | [OVH AI Endpoints](providers/ovh-ai-endpoints.md) | 邮箱注册 | GPT OSS 120B, Qwen3.8 27B, Gemma 4 26B A4B |
| **不限量且私密（在你的电脑上跑）** | [Ollama](local/README.md) | 无需信用卡 | GPT-OSS 120B, Qwen3.8 27B, GPT-OSS 20B |

---

## 🟢 永久免费额度（32）

持续可用的免费访问，速率限制会**重置**。适合在上面做东西。

<sub>**注册：** 🔓 无需账号 · ✉️ 仅邮箱或 OAuth · 📱 手机验证 · 💳 需绑定信用卡（通常不会扣款）。**Anthropic API** = 可直接用于 Claude Code。🆕 = 本月新增。</sub>

| 提供商 | 免费内容 | 限额 | 注册 | OpenAI API | Anthropic API | 免费模型 |
|---|---|---|---|---|---|---|
| [OVH AI Endpoints](providers/ovh-ai-endpoints.md) | 26 个免费模型，无需信用卡 | 匿名免费为每 IP 每模型 2 RPM；有密钥（按量付费）为 400 RPM | ✉️ 邮箱 | ✅ | — | 26 |
| [Cloudflare Workers AI](providers/cloudflare-workers-ai.md) | 16 个免费模型，无需信用卡 | 因模型而异 · 每天 10,000 neurons | ✉️ 邮箱 | ✅ | — | 16 |
| [Kilo AI Gateway](providers/kilo-ai-gateway.md) | 11 个免费模型，无需信用卡 | 免费模型每 IP 每小时 200 次请求（允许匿名） · 仅默认免费模型 | ✉️ 邮箱 | ✅ | — | 11 |
| [Cohere](providers/cohere.md) | 10 个免费模型，无需信用卡 | 每分钟 20 次请求 · 每月 1,000 次 API 调用（试用密钥） | ✉️ 邮箱 | ✅ | — | 10 |
| [BlockRun](providers/blockrun.md) 🆕 | 9 个开源模型免费，不需要密钥、不需要注册、不需要钱包 | 没有公布上限 | 🔓 无需账号 | ✅ | — | 9 |
| [Google AI Studio](providers/google-ai-studio.md) | 8 个免费模型，无需信用卡 | 因模型而异（每个模型的限额现在只在 AI Studio 里显示） · 因模型而异（显示在 AI Studio）。免费：Gemini 4… | ✉️ 邮箱 | ✅ | — | 8 |
| [Merkium](providers/merkium.md) 🆕 | Merkium 自己的全部模型都可以通过 API 免费使用 | 每把 API 密钥每分钟 30 次请求（HTTP 429，带 Retry-After） | ✉️ 邮箱 | ✅ | — | 7 |
| [Groq](providers/groq.md) | 6 个免费模型，无需信用卡 | 30 RPM；多数对话模型 8K TPM（因模型而异） · gpt-oss / Qwen 上每天 1,000 次请求、每天 20 万 token（因模型而异） | ✉️ 邮箱 | ✅ | — | 6 |
| [LLM.kiwi](providers/llm-kiwi.md) | 5 个免费模型，无需信用卡 | 基线速率限制（数字未公布） | ✉️ 邮箱 | ✅ | — | 5 |
| [NovAI](providers/novai.md) 🆕 | 5 个免费模型（文本、视觉、图像、视频），有每日调用上限 | 每分钟 5 次请求 · 每天 10 次免费模型调用（每天 5 次免费视频生成），00:00 UTC+8 重置 | ✉️ 邮箱 | ✅ | — | 5 |
| [Pollinations.ai](providers/pollinations-ai.md) | 5 个免费模型，无需信用卡 | 需要 API 密钥（匿名访问已取消）；无需信用卡 · 免费用量从控制台赚到的 Quest Pollen 中扣除 | ✉️ 邮箱 | ✅ | — | 5 |
| [AI Horde (OpenAI-compatible front)](providers/ai-horde.md) | 4 个免费模型，无需信用卡 | 按队列；匿名请求优先级最低，注册用户靠 kudos 提高优先级 · 没有固定上限（取决于志愿者容量） | ✉️ 邮箱 | ✅ | — | 4 |
| [SEA-LION API](providers/sea-lion-api.md) | 4 个免费模型，无需信用卡 | 每用户每分钟 10 次请求（可申请提高：sealion@aisingapore.org） | ✉️ 邮箱 | ✅ | — | 4 |
| [Agnes AI](providers/agnes-ai.md) | 3 个免费模型，无需信用卡 | 每账号约 30 RPM（视频 2 RPM），据第三方资料 | ✉️ 邮箱 | ✅ | — | 3 |
| [Aion Labs](providers/aion-labs.md) | 3 个免费模型，无需信用卡 | 每日免费积分额度（Aion Labs 未公布数额） | ✉️ 邮箱 | ✅ | — | 3 |
| [FreeInference](providers/freeinference.md) | 3 个免费模型，无需信用卡 | 没有公布每日上限 | ✉️ 邮箱 | ✅ | ✅ | 3 |
| [Logfare](providers/logfare.md) 🆕 | 有合理使用限制的免费标准档模型 | 合理使用限制（数字未公布） | ✉️ 邮箱 | ✅ | ✅ | 3 |
| [NLP Cloud](providers/nlp-cloud.md) | 免费方案，吞吐很低，无需信用卡 | 不固定，吞吐很低；2 个并行请求 | ✉️ 邮箱 | ✅ | — | 3 |
| [Z.AI (GLM)](providers/z-ai.md) | 3 个免费模型，无需信用卡 | 约每秒 1 次请求（Flash 模型） · 约每天 1,000 次请求（Flash 档） | ✉️ 邮箱 | ✅ | ✅ | 3 |
| [Kado](providers/kado.md) | 2 个免费模型，无需信用卡 | 每终端用户每分钟 60 次请求、5 个并发 · 每个终端用户每个 UTC 日 1,000 次请求（超过 200 次后转入溢出） | ✉️ 邮箱 | ✅ | — | 2 |
| [OpenTyphoon (Typhoon API)](providers/opentyphoon.md) | 2 个免费模型，无需信用卡 | 文本模型每秒 5 次、200 RPM；OCR 为 20 RPM · 没有公布每日上限 | ✉️ 邮箱 | ✅ | — | 2 |
| [Plugsky](providers/plugsky.md) | 2 个免费模型，无需信用卡 | 30 RPM · 每天 500 次请求（2026 年 11 月 2 日起创建的账号大约每天 100 次） | ✉️ 邮箱 | ✅ | — | 2 |
| [KRAFTON Raon](providers/krafton-raon.md) 🆕 | Raon-1 mini API 限时免费 | 未公布 | ✉️ 邮箱 | ✅ | — | 1 |
| [Mixlayer](providers/mixlayer.md) | 1 个免费模型，无需信用卡 | 按组织、按模型的 RPM/TPM（数值只在控制台显示） | ✉️ 邮箱 | ✅ | — | 1 |
| [Routeway](providers/routeway.md) | 1 个免费模型，无需信用卡 | :free 模型 5 RPM · 每天 200 次请求 | ✉️ 邮箱 | ✅ | — | 1 |
| [ModelScope](providers/modelscope.md) | 21 个免费模型，无需信用卡 | 并发随平台负载动态限制 · 按 Magicubes 计数：每次调用大约 0.5、1 或 2，取决于模型大小 | 📱 手机 | ✅ | — | 21 |
| [NVIDIA NIM](providers/nvidia-nim.md) | 没有公布积分数额：面向开发的免费、有速率限制的试用端点；期限：试用（未公布到期日） | 约 40 RPM（因模型而异，未公布） | 📱 手机 | ✅ | — | 16 |
| [SiliconFlow](providers/siliconflow.md) | 1 美元；期限：一次性（所有账号的起步积分） | 免费模型有固定限额，登录后在控制台显示 · 公开网站未公布 | 📱 手机 | ✅ | — | 7 |
| [Zhipu BigModel (China)](providers/zhipu-bigmodel.md) | 6 个免费模型，无需信用卡 | 免费 Flash 模型并发很低（据报 GLM-4.7-Flash 为 1 个并发请求） | 📱 手机 | ✅ | — | 6 |
| [iFlytek Spark Lite](providers/iflytek-spark-lite.md) | 1 个免费模型，无需信用卡 | HTTP 文档未公布 | 📱 手机 | ✅ | — | 1 |
| [SenseNova (SenseTime)](providers/sensenova.md) | 1 个免费模型，无需信用卡 | 未公布 | 📱 手机 | ✅ | — | 1 |
| [Nous Portal](providers/nous-portal.md) | 0 美元方案，但注册时需要绑定支付方式（Stripe 的 0 美元结账） | 标准速率限制（数字未公布） · 仅免费模型（没有每月积分） | 💳 信用卡 | ✅ | — | 4 |

<sub>每个提供商名称都链到它自己的页面，上面有 base URL、全部模型 ID 和可复制的代码。完整名单：[全部提供商](providers/README.md)。</sub>

## 🔁 可续期积分（29）

一笔免费额度，每天、每周或每月**重新加满**。

| 提供商 | 免费内容 | 限额 | 注册 | OpenAI API | Anthropic API | 免费模型 |
|---|---|---|---|---|---|---|
| [OpenRouter](providers/openrouter.md) | 14 个免费模型，无需信用卡 | 每分钟 20 次请求 · 每天 50 次请求（充值 10 美元后最多 1000 次） | ✉️ 邮箱 | ✅ | ✅ | 14 |
| [MegaNova AI](providers/meganova-ai.md) | 10 个免费模型，无需信用卡 | Tier 1（免费）：20–200 RPM · Tier 1：免费模型每天 50–500 次请求（因模型而异） | ✉️ 邮箱 | ✅ | — | 10 |
| [Vercel AI Gateway](providers/vercel-ai-gateway.md) | 每月 5 美元；期限：按月（一旦购买 AI Gateway 积分即停止） | 每个模型的限额低于付费档（超出返回 429） · 每月 5 美元积分；仅限符合免费档条件的模型 | ✉️ 邮箱 | ✅ | — | 10 |
| [LLMTR](providers/llmtr.md) | 9 个免费模型，无需信用卡 | 按模型的每日额度（例如带日期的预览版每天 20 万 token） | ✉️ 邮箱 | ✅ | — | 9 |
| [AIHubMix (free models)](providers/aihubmix.md) | 8 个免费模型，无需信用卡 | 大多数 *-free 路线每账号 5 RPM · 每账号每天 100 次请求、每天 100 万 token（有些为 500 RPD，例如… | ✉️ 邮箱 | ✅ | ✅ | 8 |
| [Requesty](providers/requesty.md) | 8 个免费模型，无需信用卡 | 免费模型 20 RPM（付费组织 60 RPM） · 每天 200 次请求（新组织）/ 每天 1,000 次（付费组织），各免费模型共用 | ✉️ 邮箱 | ✅ | — | 8 |
| [Hanzo AI](providers/hanzo-ai.md) | 5 个免费模型，无需信用卡 | 每天 50 次请求（提供商公布的数字） | ✉️ 邮箱 | ✅ | — | 5 |
| [Inpherio](providers/inpherio.md) | 5 个免费模型，无需信用卡 | 每个模型最多每小时 50 次调用（每个模型各自有限额）；一次一个免费请求 · 全部免费模型合计每天最多 100 次免费调用 | ✉️ 邮箱 | ✅ | — | 5 |
| [OrcaRouter](providers/orcarouter.md) | 5 个免费模型，无需信用卡 | 未充值时 10 RPM（Hy4 预览版：50 RPM） · 未充值时每天 50 次请求（Hy4 预览版：每天 250 次），00:00 UTC 重置 | ✉️ 邮箱 | ✅ | — | 5 |
| [Runcrate (free inference)](providers/runcrate.md) | 选定开源模型上的免费推理（限额显示在控制台） | 未公布 | ✉️ 邮箱 | ✅ | — | 5 |
| [BazaarLink](providers/bazaarlink.md) | 4 个免费模型，无需信用卡 | 10 RPM（有任意积分则为 20 RPM），2 个并发请求 · 每天 60 个加权单位（有积分则为 120），00:00 UTC 重置 | ✉️ 邮箱 | ✅ | — | 4 |
| [Inferbase](providers/inferbase.md) | 4 个免费模型，无需信用卡 | 每天 100 次托管请求 · 每天 0.50 美元托管模型用量；每月 5,000 次请求 | ✉️ 邮箱 | ✅ | — | 4 |
| [BeatAPI](providers/beatapi.md) 🆕 | 限时 3 个免费文本模型，不需要充值 | 第一次充值前每分钟 1 次成功的免费请求（之后最多 10 次） · 每日额度（可能变化） | ✉️ 邮箱 | ✅ | — | 3 |
| [Kiosapi.id](providers/kiosapi-id.md) | 3 个免费模型，无需信用卡 | 每分钟 5 次请求（免费模型） · 每账号每天 50 次请求，各免费模型共用，07:00 WIB 重置 | ✉️ 邮箱 | ✅ | — | 3 |
| [Token Harbor](providers/token-harbor.md) | 3 个免费模型，无需信用卡 | 每账号每分钟 60 次、每小时 1,800 次（每 IP 每分钟 100 次、每小时 3,000 次） · 免费额度，按滚动 7 天重置 | ✉️ 邮箱 | ✅ | ✅ | 3 |
| [AnyAPI](providers/anyapi.md) 🆕 | 免费方案：每天 10 万 AnyTokens，外加所有标为 (free) 的模型 | 免费方案上的 API 调用有限制（数字未公布） · 每天 10 万 AnyTokens | ✉️ 邮箱 | ✅ | — | 2 |
| [SimpleLLM](providers/simplellm.md) | 2 个免费模型，无需信用卡 | 因账号而异（通过 GET /v1/rate-limit 读取） · 免费模型的每小时 / 每天请求和 token 额度（数值因账号而异，未公布） | ✉️ 邮箱 | ✅ | — | 2 |
| [CheapLLM](providers/cheapllm.md) | DeepSeek V4.1 Flash 1017 上的每日免费额度（数额未公布） | 没有每密钥的 RPM/TPM 上限；每个账号一次一个请求 | ✉️ 邮箱 | ✅ | — | 1 |
| [Synap](providers/synap.md) 🆕 | Qwen3 Coder 30B 上的每日免费 token 额度，跑在它自己的 GPU 上 | 每把密钥每分钟 10 次请求；每次请求最多 4,096 个输出 token · 前 7 天每天 10 万 token + 50 次请求，之后每天 5 万… | ✉️ 邮箱 | ✅ | — | 1 |
| [Zro (MoonMath)](providers/zro.md) | 1 个免费模型，无需信用卡 | 每日用量额度（数额未公布） · 每天重置（仅 Flash 模型） | ✉️ 邮箱 | ✅ | — | 1 |
| [Bytez](providers/bytez.md) | 每 4 周 1 美元免费积分（每笔发放在 4 周后过期） | 开源模型 1 个并发请求；闭源模型每秒 10 次请求 · 按积分（每 4 周 1 美元） | ✉️ 邮箱 | ✅ | — | — |
| [AMD Radeon Cloud (Token Factory)](providers/amd-radeon-cloud.md) | 7 个免费模型，无需信用卡 | 每账号 20 RPM，每 API 密钥 30 RPM，每 IP 120 RPM，每密钥 8 个并发请求 · 每账号以点数（pts）计的每日上限；00:00… | 📱 手机 | ✅ | — | 7 |
| [Munito AI](providers/munito.md) 🆕 | 验证过手机号的新账号，在有容量时可以使用免费档 | 每日免费额度（定价页未公布数额） | 📱 手机 | ✅ | ✅ | 5 |
| [Gonka Broker](providers/gonka-broker.md) | 3 个免费模型，无需信用卡 | 网络限额（见 docs.gonkabroker.com 的 Limits & Quotas） · 短信验证后每月赠送免费 token（不累积） | 📱 手机 | ✅ | ✅ | 3 |
| [Moark (Gitee AI)](providers/moark.md) | 3 个免费模型，无需信用卡 | 每位用户每天 100 次免费调用（免费体验访问令牌） | 📱 手机 | ✅ | ✅ | 3 |
| [Sail Research](providers/sail-research.md) | 绑定支付方式后每月 5 美元免费积分；期限：按月续期 | 免费方案未公布（flex 窗口最宽松） | 💳 信用卡 | ✅ | — | 6 |
| [IBM watsonx.ai (Lite plan)](providers/ibm-watsonx-ai.md) | 5 个免费模型 | 约每秒 2 次请求（Lite） · 每月 30 万 token + 每月 20 CUH | 💳 信用卡 | — | — | 5 |
| [Modal](providers/modal.md) | Starter 方案上每月的免费算力积分（数额见 modal.com/pricing） | 没有按 token 的配额；Starter 最多 10 块并发 GPU | 💳 信用卡 | — | — | 5 |
| [AxForge](providers/axforge.md) | 每 30 天 300 万免费无服务器 token（上线优惠；信用卡做 0 美元校验） | 每把密钥每种调用每分钟 120 次；免费账号 1 个并发调用 | 💳 信用卡 | ✅ | — | 4 |

<details>
<summary><b>🎁 一次性试用积分（28）</b>：点击展开</summary>

<br/>

新账号的一次性积分或 token 赠送。适合试大模型，不适合生产环境。

| 提供商 | 免费内容 | 限额 | 注册 | OpenAI API | Anthropic API | 免费模型 |
|---|---|---|---|---|---|---|
| [Scaleway Generative APIs](providers/scaleway-generative-apis.md) | 100 万 token（外加 60 分钟音频转写），全部无服务器模型；期限：一次性 | 组织配额，单位是每分钟 token（见控制台） | ✉️ 邮箱 | ✅ | — | 19 |
| [UncensoredLabs](providers/uncensoredlabs.md) | 新账号的免费试用（数额未公布） | 没有公布每日配额 | ✉️ 邮箱 | ✅ | — | 8 |
| [Baseten](providers/baseten.md) | 新账号的免费积分（数额未公布） | 15 RPM（Basic 未验证）；120 RPM（Basic 已验证）；可能因模型而异 | ✉️ 邮箱 | ✅ | — | 7 |
| [BF16](providers/bf16.md) | 新账号的免费起步积分（数额未公布） | 每分钟 180 次请求，3 个并发 | ✉️ 邮箱 | ✅ | — | 7 |
| [Fireworks AI](providers/fireworks-ai.md) | 新账号的免费起步积分（Fireworks 已不再写明数额；历史上是 1 美元）；期限：一次性 | 10 RPM（无支付方式）/ 最高 6,000 RPM（有信用卡和积分） | ✉️ 邮箱 | ✅ | — | 7 |
| [AMD Token Lab](providers/amd-token-lab.md) | 通过 AMD Developer 会员权益免费使用（数额未公布） | 每把密钥每分钟 20 次请求 | ✉️ 邮箱 | ✅ | — | 6 |
| [Baichuan AI](providers/baichuan-ai.md) | 新账号的试用积分（条款未公布） | 未公布 | ✉️ 邮箱 | ✅ | — | 6 |
| [Regolo.ai](providers/regolo-ai.md) | 30 天试用，每天 100 万 token，无需信用卡；期限：30 天 | 30 天试用期内每天 100 万 token | ✉️ 邮箱 | ✅ | — | 6 |
| [Voyage AI (embeddings & rerankers)](providers/voyage-ai.md) | 每个模型前 2 亿 token 免费（voyage-4 家族、rerank-2.5）；领域模型为 5000 万；期限：每个账号每个模型一次性 | 添加支付方式之前会降低（Tier 1 = 2000 RPM，200 万–1600 万 TPM） | ✉️ 邮箱 | ✅ | — | 6 |
| [Google Vertex AI express mode (Gemini Enterprise Agent Platform)](providers/google-vertex-ai-express-mode.md) | 免费档配额访问，不需要账单账号；期限：新的 Google Cloud 用户最多 90 天 | Gemini 2.5 模型：10 RPM；Gemini 3 模型：动态限额 · 免费档配额（按模型） | ✉️ 邮箱 | — | — | 5 |
| [Jina AI (Embeddings / Reader API)](providers/jina-ai.md) | 自动生成的密钥上的免费 token（页面未写数额）；期限：密钥不过期 | 免费密钥：100 RPM、100K TPM（嵌入）；IP 限制为 60 秒 10,000 次请求 | ✉️ 邮箱 | ✅ | — | 5 |
| [VLM Run Gateway](providers/vlm-run-gateway.md) | 注册送 100 免费积分（约 1 美元，每积分 0.01 美元）；期限：一次性，之后按量付费 | 匿名：每 IP 每分钟 10 次、每小时 30 次；有免费密钥：每分钟 240 次、每小时 10,000 次 · 匿名：每 IP 每天 100 次请求 | ✉️ 邮箱 | ✅ | — | 5 |
| [Qwen (Alibaba)](providers/qwen.md) | 每个模型约 100 万 token，90 天（新加坡；2026 年 10 月 29 日起只有较新模型）；期限：每个模型一次性 | 60 RPM | ✉️ 邮箱 | ✅ | — | 4 |
| [Dahl Inference](providers/dahl-inference.md) | 1 亿免费 token（一次性上线促销） | 没有每日上限：一次性 1 亿 token 促销 | ✉️ 邮箱 | ✅ | — | 3 |
| [Friendli AI](providers/friendli-ai.md) | 注册引导时的试用积分（数额未公布）；期限：一次性 | Tier 0：自适应（从 Tier 1 起为 60 RPM） | ✉️ 邮箱 | ✅ | — | 3 |
| [Inception Labs](providers/inception-labs.md) | 1 亿 token；期限：一次性（新账号） | 1,000 RPM，每分钟 100 万输入 token、10 万输出 token（免费档） · 没有每日上限：一次性赠送 1 亿 token | ✉️ 邮箱 | ✅ | — | 3 |
| [Novita AI](providers/novita-ai.md) | 没有自动的注册积分；每成功推荐一次双方各 10 美元；期限：一次性 | 60 RPM | ✉️ 邮箱 | ✅ | — | 3 |
| [Wallaby](providers/wallaby.md) 🆕 | 0.50 美元免费试用积分，无需信用卡 | 未公布 | ✉️ 邮箱 | ✅ | ✅ | 2 |
| [HPC-AI Model APIs](providers/hpc-ai-model-apis.md) | 注册送 2 美元免费代金券（有邀请码为 4 美元，据第三方名单）；期限：一次性 | 未公布 | ✉️ 邮箱 | ✅ | — | 1 |
| [Cerebrium](providers/cerebrium.md) | 定价页上没有显示注册积分（Hobby 方案：平台免费，算力按秒计费）；期限：一次性 | 按秒计费的算力 | ✉️ 邮箱 | — | — | — |
| [Mixedbread](providers/mixedbread.md) 🆕 | 免费 Starter 方案上 5 美元一次性积分，无需信用卡 | Starter 上有限制 | ✉️ 邮箱 | ✅ | — | — |
| [Replicate](providers/replicate.md) | 选定模型上有限的免费运行次数；期限：一次性 | 因模型而异 | ✉️ 邮箱 | — | — | — |
| [Upstage](providers/upstage.md) | 10 美元注册积分（Upstage 宣布过；定价页上没写，请核对）；期限：3 个月 | 按使用档位的每秒限额（见 upstage.ai/pricing） | ✉️ 邮箱 | ✅ | — | — |
| [Hyperbolic](providers/hyperbolic.md) | 手机验证后 1 美元（免费档）；期限：一次性 | 每把 API 密钥每分钟 300 次请求 | 📱 手机 | ✅ | — | 5 |
| [Volcengine Ark (ByteDance Doubao)](providers/volcengine-ark.md) | 新账号的免费试用 token 配额（数额未公布） | 列出的模型最高 500 RPM 和 100 万 TPM（不保证） | 📱 手机 | ✅ | — | 3 |
| [Sarvam AI](providers/sarvam-ai.md) | 注册送 100 印度卢比免费积分；期限：一次性；积分不过期（据第三方名单） | 未公布 | 📱 手机 | ✅ | — | 2 |
| [Cerebras](providers/cerebras.md) | 添加已验证的支付方式后获得 5 美元（30 天后过期）；期限：30 天 | 5 RPM，未缓存 30K / 合计 90K TPM，每小时和每天 100 万 token（免费试用） · 每天 100 万 token | 💳 信用卡 | ✅ | — | 2 |
| [Tencent Cloud TokenHub](providers/tencent-cloud-tokenhub.md) | 每个语言模型 100 万免费 token，每个账号每个模型一次；期限：领取后 90 天（国际促销页；文档写 1 年）；活动于… | 未公布 | 💳 信用卡 | ✅ | — | — |

</details>

🆕 **本月新增：** [AnyAPI](providers/anyapi.md) · [NovAI](providers/novai.md) · [Synap](providers/synap.md) · [BlockRun](providers/blockrun.md) · [Merkium](providers/merkium.md) · [Munito AI](providers/munito.md) · [Logfare](providers/logfare.md) · [BeatAPI](providers/beatapi.md) · [KRAFTON Raon](providers/krafton-raon.md) · [Mixedbread](providers/mixedbread.md) · [Wallaby](providers/wallaby.md)

---

## 🤖 在 Claude Code 里使用免费模型

Claude Code 使用 Anthropic Messages API。下面这些免费提供商**原生**提供该接口：设三个变量就能用。

```bash
export ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic"   # 下表中的任意 URL
export ANTHROPIC_AUTH_TOKEN="你的免费密钥"
export ANTHROPIC_MODEL="glm-4.7-flash"
claude
```

| 提供商 | ANTHROPIC_BASE_URL | 免费限额 |
|---|---|---|
| [FreeInference](providers/freeinference.md) | `https://freeinference.org/anthropic` | 没有公布每日上限 |
| [Logfare](providers/logfare.md) 🆕 | `https://logfare.ai` | 合理使用限制（数字未公布） |
| [Z.AI (GLM)](providers/z-ai.md) | `https://api.z.ai/api/anthropic` | 约每秒 1 次请求（Flash 模型） · 约每天 1,000 次请求（Flash 档） |
| [OpenRouter](providers/openrouter.md) | `https://openrouter.ai/api` | 每分钟 20 次请求 · 每天 50 次请求（充值 10 美元后最多 1000 次） |

其余提供商可以通过一个小代理使用，本地模型则可以完全离线：**[完整的 Claude Code 指南 →](guides/claude-code-with-free-models.md)** · [全部 10 家 Anthropic 兼容提供商 →](providers/anthropic-compatible.md)

---

## 🧠 覆盖最广的免费模型

同一个模型在多家主机上 = 免费的**故障转移**。[全部 458 个免费模型 →](models/README.md) · [完整的多提供商表 →](models/multi-provider.md)

| 模型 | 免费提供商数 | 最大上下文 | 视觉 |
|---|---|---|---|
| **Qwen3.8 27B** | 15 | 262K | — |
| **GLM 5.3 Flash** | 15 | 1M | — |
| **GPT OSS 120B** | 14 | 131K | — |
| **DeepSeek V4.1 Flash** | 14 | 1.1M | ✅ |
| **Gemma 4 31B** | 12 | 262K | — |
| **GLM 4.7 Flash** | 9 | 202K | — |
| **Gemma 4 26B** | 8 | 262K | — |
| **GLM 5.3** | 8 | 1M | — |
| **DeepSeek V4 Flash** | 7 | 1M | — |
| **Llama 3.3 70B** | 6 | 131K | — |
| **DeepSeek V4 Flash 0731** | 6 | — | — |
| **DeepSeek V4.1 Flash 1017** | 6 | 1.1M | ✅ |

**按类型：** [👁️ 视觉](models/vision.md) · [🔢 嵌入与重排序](models/embeddings.md) · [🎙️ 语音与音频](models/speech-and-audio.md) · [🎨 图像与视频](models/image-and-video.md)

---

## 💻 不限量且私密：在本地跑

10 个工具会在 `localhost` 上给你一个 OpenAI 兼容服务，没有限额，也不用注册：[Ollama](https://ollama.com/) · [LM Studio](https://lmstudio.ai/) · [llama.cpp](https://github.com/ggml-org/llama.cpp) · [GPT4All](https://gpt4all.io/) · [Jan.ai](https://jan.ai/) · [Off Grid AI Desktop](https://github.com/off-grid-ai/OGAD) · [KoboldCpp](https://github.com/LostRuins/koboldcpp) · [llamafile](https://github.com/mozilla-ai/llamafile) · [Text Generation WebUI](https://github.com/oobabooga/textgen) · [BentoML](https://github.com/bentoml/BentoML)。[本地指南 →](local/README.md)

---

## 📚 指南

| 指南 | 你能得到什么 |
|---|---|
| [🚀 快速开始](guides/quickstart.md) | 2 分钟内发出第一次免费 API 调用（Python、JS、curl） |
| [🧭 如何选择提供商](guides/choosing-a-provider.md) | 一棵决策树：速度、上下文、隐私、地区、信用卡 / 手机 |
| [🤖 用免费模型跑 Claude Code](guides/claude-code-with-free-models.md) | 原生 Anthropic 端点、其余情况用代理、完全离线模式 |
| [🛠️ 编程工具](tools/coding-tools.md) | Cursor、Codex CLI、OpenCode、Claude Code 的具体配置 |
| [🧱 框架](guides/frameworks.md) | LangChain、LlamaIndex、CrewAI、Pydantic AI、Vercel AI SDK、LiteLLM、n8n、Dify…… |
| [🔁 故障转移与速率限制](guides/failover-and-rate-limits.md) | 对付 HTTP 429：轮换、退避，以及一份 LiteLLM 路由配置 |
| [🔒 隐私与商用](guides/privacy-and-commercial-use.md) | 谁会记录你的提示、谁会拿去训练、你能拿去上线什么 |
| [❓ 常见问题](guides/faq.md) | 真的免费吗？密钥为什么突然不能用？以及更多 |
| [🧪 示例](examples/README.md) | 可运行的 Python、Node 和 curl，包括自动故障转移客户端 |

---

## 🪦 坟场

免费额度死得很快。**已经结束了 26 个**，最近的是 **Hetzner Inference API** (2026-12-08), **Arli AI** (2026-11-28), **Inferaft** (2026-11-26), **IteraCompute** (2026-11-25), **Ollama Cloud** (2026-11-21), **Mistral (La Plateforme)** (2026-11-21)。[查看全部 →](changelog/graveyard.md) · [完整变更记录（259 条）→](changelog/free-tier-changes.md)

---

## 🌐 @RitOnchain 的其他项目

| | 是什么 | 值得看的页面 |
|---|---|---|
| **[hft.md](https://hft.md/)** | 用交互式 3D 讲量化金融和 AI 背后的数学：21 课、94 个公式、面试题库 | [课程](https://hft.md/learn/) · [公式](https://hft.md/formulas/) · [题目](https://hft.md/questions/) · [1,569 条 AI 提示](https://hft.md/prompts/) |
| **[quants.md](https://quants.md/)** | Claude Code 组件库：MCP 服务器、技能、智能体、钩子、命令 | [MCP 服务器](https://quants.md/mcps/) · [技能](https://quants.md/skills/) · [智能体](https://quants.md/agents/) · [起步组合](https://quants.md/collections/) |
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | 用 Claude 学量化交易：44 个策略、13 个可运行回测、100 条提示 | [学习地图](https://github.com/RitOnchain/awesome-claude-trading/blob/main/learning-map/README.md) |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | 一个 Claude Code 插件：像 100 名资深工程师组成的团队那样写代码 | [安装](https://github.com/RitOnchain/100x-claude-engineer#install) |

---

## 🙌 参与贡献

发现了新的免费 API、变了的限额或失效的链接？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)，或发一个 PR：改 [`data/providers.json`](data/providers.json) 里的一条，运行 `python scripts/build.py` 即可。规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。在 Claude Code 里，`/add-provider <url>` 会替你做完。事实性更正请提到上游仓库；译文问题可以在本仓库提出。

## ⭐ 支持

如果这对你有帮助，请**给仓库标星**（能帮更多人找到它），并**[在 𝕏 上关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**，几乎每天都有新的免费 AI API、模型和 Claude 技巧。

## ⚖️ 许可与免责声明

代码：MIT。文字内容与数据：CC BY 4.0。可以分享、可以改编，请注明 **@RitOnchain** 并附回链。见 [LICENSE](LICENSE) 和 [DISCLAIMER.md](DISCLAIMER.md)。免费额度可能不作通知就改变；在依赖某一家之前，请始终核对提供商自己的条款。请公平使用免费额度：不要滥用，否则大家都会失去它们。

非官方社区项目。与 Anthropic 或名单中的任何提供商均无关联，也未获其认可。Claude 是 Anthropic, PBC 的商标；其他名称为各自所有者的商标。

本页是上游仓库的非官方简体中文译本，内容已经翻译。原文：Awesome Free AI APIs by @RitOnchain - https://github.com/RitOnchain/awesome-free-ai-apis

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](README.md)** · **[🔑 提供商](providers/README.md)** · **[🧠 模型](models/README.md)** · **[🤖 Claude Code](guides/claude-code-with-free-models.md)** · **[🚀 快速开始](guides/quickstart.md)** · **[💻 本地](local/README.md)** · **[🪦 坟场](changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
