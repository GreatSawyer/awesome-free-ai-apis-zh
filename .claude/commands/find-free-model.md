---
description: 为一项任务找出最合适的免费模型和提供商
argument-hint: <你想做什么，例如「长上下文编程智能体，不要信用卡」>
---

为这个需求找出最合适的免费 AI 模型：$ARGUMENTS

1. 阅读 `data/providers.json` 和 `data/models.json`（背景可看 `guides/choosing-a-provider.md`）。
2. 筛出符合要求的提供商和模型：模型类型、上下文长度、视觉、速度、地区，以及用户能否绑定信用卡或验证手机（如果不清楚而且会影响选择，就问一个简短问题）。
3. **按故障转移顺序推荐 3 个选项**。每个都给出：提供商、精确模型 ID、base URL、免费限额、注册门槛，以及 `providers/<id>.md` 的链接。
4. 最后给第一选项一段可直接运行的 Python 片段（OpenAI SDK），从环境变量读取密钥。

只用 `data/` 里的内容。如果数据用 flag 标了某项（limited-time、models-unconfirmed、logs-prompts），要说出来。用简体中文回答。
