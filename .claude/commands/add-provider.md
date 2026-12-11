---
description: 根据官方定价页添加一家新的免费提供商
argument-hint: <官方定价或文档 URL>
---

根据这个页面添加一家新的免费提供商：$ARGUMENTS

1. 抓取该页面和提供商的文档。在**提供商自己的页面**上确认免费优惠。
2. 核对 `CONTRIBUTING.md` 里的「什么能收录」。如果它转卖自己并不拥有的闭源模型，或免费优惠无法确认，就停下来并说明原因。
3. 确认它还不在 `data/providers.json` 或 `data/ended.json` 里。
4. 按 `CONTRIBUTING.md` 的格式添加提供商条目（`"new": true`，`verified` 写今天），并把免费模型写进 `data/models.json`，模型 ID、上下文和是否支持视觉要准确。备注用简体中文。
5. 在 `data/changes.json` 顶部加一条「新增免费提供商」。
6. 运行 `python scripts/validate.py && python scripts/build.py`，并把新的 `providers/<id>.md` 给我看。
