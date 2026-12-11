---
description: 对照官方页面重新核验一家提供商并更新数据
argument-hint: <提供商 id>
---

重新核验提供商 `$ARGUMENTS`。

1. 阅读它在 `data/providers.json` 里的条目，以及 `data/models.json` 里的模型。
2. 抓取提供商的**官方**定价、限额和模型页面（`website`、`key_url`，以及它们链出的文档）。不要把第三方名单当作证据。
3. 逐项比较：免费优惠、速率限制、配额、信用卡 / 手机、base URL、Anthropic 端点，以及哪些模型仍然免费。
4. 按官方页面的原文更新 JSON，把 `verified` 设为今天，增删 flags，并在 `data/changes.json` 顶部为变化添加一条（`change` 用简体中文：新增免费提供商、新增免费模型、模型不再免费、免费额度结束、恢复免费）。人类可读的说明也用简体中文。如果免费额度没了，移到 `data/ended.json` 并删除它的模型。
5. 运行 `python scripts/validate.py && python scripts/build.py`，然后用简短摘要告诉我改了什么，并附上来源 URL。
