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
[![提供商](https://img.shields.io/badge/%E5%85%8D%E8%B4%B9%E6%8F%90%E4%BE%9B%E5%95%86-{{COUNT_PROVIDERS}}-D97757?style=flat-square)](providers/README.md)
[![模型](https://img.shields.io/badge/%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B-{{COUNT_MODELS}}-D97757?style=flat-square)](models/README.md)
[![无需信用卡](https://img.shields.io/badge/%E6%97%A0%E9%9C%80%E4%BF%A1%E7%94%A8%E5%8D%A1-{{COUNT_NOCARD}}-D97757?style=flat-square)](providers/no-card.md)
[![最近核验](https://img.shields.io/badge/%E6%9C%80%E8%BF%91%E6%A0%B8%E9%AA%8C-{{VERIFIED_BADGE}}-1f7a5a?style=flat-square)](changelog/free-tier-changes.md)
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

- 🔑 **{{COUNT_PROVIDERS}} 家提供商**：{{COUNT_PERMANENT}} 家永久免费额度，{{COUNT_RENEWABLE}} 家积分会续期，{{COUNT_TRIAL}} 家一次性试用。**{{COUNT_NOCARD}} 家不需要信用卡。**
- 🧠 **{{COUNT_MODELS}} 条免费模型路线**（{{COUNT_FAMILIES}} 个不同模型）：对话、推理、编程、视觉、嵌入、语音、图像和视频
- 🤖 **{{COUNT_ANTHROPIC}} 家提供商使用 Anthropic API**，可以直接接进 **Claude Code**
- 📄 **每家提供商一页**：什么免费、限额、注册门槛、base URL、每一个模型 ID，以及 curl、Python 和 Claude Code 片段
- 🔁 **方便做故障转移**：同一个模型最多在 {{MAX_HOSTS}} 家主机上免费，另有一个可运行的路由器，遇到 429 就轮换
- 🪦 **对变化诚实**：记录了 {{COUNT_CHANGES}} 次变更，坟场里有 {{COUNT_ENDED}} 个已经结束的免费额度
- 🚫 **没有闭源模型的转卖商。** 这里不会出现用偷来或共享的密钥发放的「免费 GPT / Claude」。

> [!TIP]
> **最快的路径：** 从 [Google AI Studio](providers/google-ai-studio.md)、[Groq](providers/groq.md) 或 [OpenRouter](providers/openrouter.md) 领一把免费密钥（不用信用卡，大约 2 分钟），然后运行 [`examples/python/basic.py`](examples/python/basic.py)。想完全不注册？[BlockRun](providers/blockrun.md) 和 [Kilo AI Gateway](providers/kilo-ai-gateway.md) **连账号都不需要**。

{{ASK_CLAUDE_README}}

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

{{TABLE_PICKS}}

---

## 🟢 永久免费额度（{{COUNT_PERMANENT}}）

持续可用的免费访问，速率限制会**重置**。适合在上面做东西。

{{LEGEND}}

{{TABLE_PERMANENT}}

<sub>每个提供商名称都链到它自己的页面，上面有 base URL、全部模型 ID 和可复制的代码。完整名单：[全部提供商](providers/README.md)。</sub>

## 🔁 可续期积分（{{COUNT_RENEWABLE}}）

一笔免费额度，每天、每周或每月**重新加满**。

{{TABLE_RENEWABLE}}

<details>
<summary><b>🎁 一次性试用积分（{{COUNT_TRIAL}}）</b>：点击展开</summary>

<br/>

新账号的一次性积分或 token 赠送。适合试大模型，不适合生产环境。

{{TABLE_TRIAL}}

</details>

🆕 **本月新增：** {{LIST_NEW}}

---

## 🤖 在 Claude Code 里使用免费模型

Claude Code 使用 Anthropic Messages API。下面这些免费提供商**原生**提供该接口：设三个变量就能用。

```bash
export ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic"   # 下表中的任意 URL
export ANTHROPIC_AUTH_TOKEN="你的免费密钥"
export ANTHROPIC_MODEL="glm-4.7-flash"
claude
```

{{TABLE_ANTHROPIC}}

其余提供商可以通过一个小代理使用，本地模型则可以完全离线：**[完整的 Claude Code 指南 →](guides/claude-code-with-free-models.md)** · [全部 {{COUNT_ANTHROPIC}} 家 Anthropic 兼容提供商 →](providers/anthropic-compatible.md)

---

## 🧠 覆盖最广的免费模型

同一个模型在多家主机上 = 免费的**故障转移**。[全部 {{COUNT_MODELS}} 个免费模型 →](models/README.md) · [完整的多提供商表 →](models/multi-provider.md)

{{TABLE_TOP_MODELS}}

**按类型：** [👁️ 视觉](models/vision.md) · [🔢 嵌入与重排序](models/embeddings.md) · [🎙️ 语音与音频](models/speech-and-audio.md) · [🎨 图像与视频](models/image-and-video.md)

---

## 💻 不限量且私密：在本地跑

{{COUNT_LOCAL}} 个工具会在 `localhost` 上给你一个 OpenAI 兼容服务，没有限额，也不用注册：{{LIST_LOCAL}}。[本地指南 →](local/README.md)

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

免费额度死得很快。**已经结束了 {{COUNT_ENDED}} 个**，最近的是 {{LIST_GRAVE}}。[查看全部 →](changelog/graveyard.md) · [完整变更记录（{{COUNT_CHANGES}} 条）→](changelog/free-tier-changes.md)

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

{{FOOTER}}
