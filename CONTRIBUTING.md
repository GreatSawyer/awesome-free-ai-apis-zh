<!-- nav -->
**[🏠 首页](README.md)** · **[🔑 提供商](providers/README.md)** · **[🧠 模型](models/README.md)** · **[🤖 Claude Code](guides/claude-code-with-free-models.md)** · **[🚀 快速开始](guides/quickstart.md)** · **[💻 本地](local/README.md)** · **[🪦 坟场](changelog/graveyard.md)**
<!-- /nav -->

# 🙌 参与贡献

感谢你帮助这份名单保持诚实。免费额度每周都在变，所以**每一次修正都算数**，哪怕只是一个数字。

本仓库是 [Awesome Free AI APIs](https://github.com/RitOnchain/awesome-free-ai-apis) 的非官方简体中文译本（Awesome Free AI APIs by @RitOnchain - https://github.com/RitOnchain/awesome-free-ai-apis）。事实性更正请提到上游；译文问题可以在本仓库提出。

## 最快的办法

- **发现了变化或死链？** [提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)，附上提供商官方页面的链接。这样就够了。
- **发现了新的免费 API？** 使用「建议一家提供商」issue 模板，或按下面的方式发 PR。
- **在用 Claude Code？** 打开本仓库，运行 `/add-provider <定价页 URL>` 或 `/verify-provider <id>`。Claude 会替你改完并跑检查。

## 仓库如何工作

所有表格和提供商页面都由 [`data/`](data) 里的 JSON **生成**：

| 文件 | 里面是什么 |
|---|---|
| `data/providers.json` | 每家提供商一条：档位、限额、URL、注册门槛、备注 |
| `data/models.json` | 每家提供商的每个免费模型一条 |
| `data/changes.json` | 变更记录（最新在前） |
| `data/ended.json` | 坟场 |
| `data/local-tools.json`、`data/coding-tools.json`、`data/best-picks.json` | 本地运行器、工具配置、按需求挑选 |

要改任何内容：

```bash
# 1. 编辑 data/*.json
python scripts/validate.py     # 2. 检查数据
python scripts/build.py        # 3. 重新生成 README.md、providers/、models/、local/、changelog/
git add -A && git commit       # 4. 把数据和生成文件一起提交
```

不要手改生成文件（README.md、`providers/`、`models/`、`local/`、`changelog/`、`tools/coding-tools.md`）：它们和 `data/` 不一致时 CI 会失败。要改 README 的文字，请编辑 `README.template.md`。

## 什么能收录

一家提供商被收录，需要**同时**满足：

1. ✅ 它提供** API 访问**（不只是一个聊天网站），而且**免费**：永久免费额度、会续期的积分，或一次性试用。
2. ✅ 免费优惠写在提供商**自己的官方页面**上（定价、文档或条款）。第三方名单不能当作证据。
3. ✅ 它提供**自己的模型或开源权重模型**，或者它是模型所有者的官方免费额度（例如 Google AI Studio 里的 Gemini）。
4. ❌ **不要闭源模型的转卖商。** 用共享或逆向密钥发放「免费 GPT / Claude / Grok」的服务会被拒绝，无论多流行。
5. ❌ 不要要求加密货币充值、只在 Discord 发密钥，或靠抓浏览器 cookie 的服务。

## 提供商条目格式

```json
{
  "id": "example-ai",
  "name": "Example AI",
  "tier": "permanent",
  "website": "https://example.ai/pricing",
  "key_url": "https://example.ai/keys",
  "base_url": "https://api.example.ai/v1",
  "native_url": "",
  "anthropic_url": "",
  "anthropic": false,
  "free_offer": "3 个开源模型上的免费额度",
  "rate_limit": "每分钟 20 次请求",
  "quota": "每天 1,000 次请求",
  "signup": "邮箱 / 账号注册（无需信用卡）",
  "card": false,
  "phone": false,
  "openai_compatible": true,
  "extra_setup": "",
  "notes": "一两句简体中文：它是什么、什么免费、有什么限制。",
  "verification": "",
  "verified": "2026-12-10",
  "flags": [],
  "new": true
}
```

`tier` 取值为 `permanent`、`renewable` 或 `trial`（英文枚举，页面会显示中文）。`flags` 可以包括 `limited-time`、`amount-unpublished`、`models-unconfirmed`、`logs-prompts`、`base-url-unconfirmed`、`not-chat`、`terms-unpublished`。

`data/changes.json` 的 `change` 使用中文：`新增免费提供商`、`新增免费模型`、`模型不再免费`、`免费额度结束`、`恢复免费`。

免费额度**结束**时，把提供商从 `providers.json` 移到 `ended.json`，删掉它的模型，并在 `changes.json` 加一行。不会悄悄删除任何东西。

## 文风

使用简体中文、短句，数字与提供商原文一致，`verified` 写今天的日期。不要营销词（「极速」「革命性」）。模型名、提供商名、URL 和 JSON 键保持英文。

<!-- footer -->

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](README.md)** · **[🔑 提供商](providers/README.md)** · **[🧠 模型](models/README.md)** · **[🤖 Claude Code](guides/claude-code-with-free-models.md)** · **[🚀 快速开始](guides/quickstart.md)** · **[💻 本地](local/README.md)** · **[🪦 坟场](changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
