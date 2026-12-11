---
description: 端到端配置一家免费提供商（密钥、.env、第一次调用，以及可选的 Claude Code）
argument-hint: <提供商 id 或名称，例如 groq>
---

帮我配置这家免费提供商：$ARGUMENTS

1. 在 `data/providers.json` 里找到它（按 id 或名称），并阅读 `providers/<id>.md`。
2. 告诉我密钥具体去哪领（`key_url`）、注册需要什么（信用卡 / 手机），以及免费限额。
3. 创建或更新 `.env.example`，使用正确的变量名（`<ID>_API_KEY`），并确认 `.env` 在 `.gitignore` 里。
4. 写一个 `try_<id>.py`，用 OpenAI SDK、它的 `base_url`，以及 `data/models.json` 里的一个免费对话模型 ID 去调用；如果已经有密钥就运行它。
5. 如果该提供商有 Anthropic 端点（`anthropic_url` 或 `anthropic: true`），也给出 Claude Code 的环境变量；否则指向 `guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问`。

用简体中文说明。
