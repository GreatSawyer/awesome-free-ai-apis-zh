**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

# 💻 本地与自托管：不限量，且数据不出本机（10 个工具）

没有速率限制，不用注册，数据也不会离开你的电脑。唯一的上限是你的硬件。下面每个工具都在 `localhost` 上提供
**OpenAI 兼容**服务，所以本仓库里的代码只要改 base URL 就能用。

| 工具 | 类型 | 特点 | 本地 base URL | OpenAI API | 需要 |
|---|---|---|---|---|---|
| [Ollama](https://ollama.com/) | 命令行 + API | 100 多个模型、GPU 加速、OpenAI 兼容端点 | `http://localhost:11434（/v1 为 OpenAI 兼容）` | 是 | 无需账号 / 无需信用卡 |
| [LM Studio](https://lmstudio.ai/) | 桌面图形界面 | 任意 GGUF 模型、内置模型浏览器、可离线 | `http://localhost:1234` | 是 | 无需账号 / 无需信用卡 |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | C/C++ 引擎 | 可运行任意 GGUF，依赖极少 | `http://localhost:8080/v1` | 是 | 无需账号 / 无需信用卡 |
| [GPT4All](https://gpt4all.io/) | 桌面应用 | 仅 CPU、不需要 GPU、开源（2025 年 2 月后没有新版本） | `http://localhost:4891/v1` | 是 | 无需账号 / 无需信用卡 |
| [Jan.ai](https://jan.ai/) | 桌面应用 | 注重隐私、可完全离线的 ChatGPT 替代品 | `http://localhost:1337/v1` | 是 | 无需账号 / 无需信用卡 |
| [Off Grid AI Desktop](https://github.com/off-grid-ai/OGAD) | 桌面应用 | 在本地 GGUF 模型上聊天、生成图像和搜索文件，本地 API 兼容 OpenAI，核心为 AGPL-3.0 | `http://localhost（见应用设置）` | 是 | 无需账号 / 无需信用卡 |
| [KoboldCpp](https://github.com/LostRuins/koboldcpp) | 单个可执行文件 | 针对创意写作优化，使用 GGUF | `http://localhost:5001/api/v1` | 是 | 无需账号 / 无需信用卡 |
| [llamafile](https://github.com/mozilla-ai/llamafile) | 单个可执行文件 | 跨平台，结合 llama.cpp 与 Cosmopolitan Libc | `http://localhost:8080/v1` | 是 | 无需账号 / 无需信用卡 |
| [Text Generation WebUI](https://github.com/oobabooga/textgen) | Gradio 界面 | 高度可定制，适合进阶的本地实验 | `http://localhost:5000/v1` | 是 | 无需账号 / 无需信用卡 |
| [BentoML](https://github.com/bentoml/BentoML) | 推理平台 | 把任意 AI/ML 模型部署到任何地方，面向生产 | `http://localhost:3000` | 否（自定义服务 API） | 无需账号 / 无需信用卡 |

## 建议先拉取的模型

| 工具 | 列出的模型 |
|---|---|
| GPT4All | `GPT4All-13B-Snoozy.ggmlv3.q4_0`, `Meta-Llama-3-8B-Instruct.Q4_0.gguf`, `nomic-embed-text-v1.5.f16.gguf` |
| Jan.ai | `gpt-oss-20b`, `lfm3-1.7b`, `flint-40b`, `prism-ml/Ternary-Bonsai-2-27B-gguf`, `gemma-4-12b-it`, `unsloth/Qwen3.8-27B-GGUF`, `llama3-8b-instruct`, `mistral-7b-instruct`, `gemma-2-9b-it` |
| KoboldCpp | `koboldcpp/gguf` |
| llama.cpp | `gguf-model` |
| llamafile | `llava-1.5-7b-q4`, `mistral-7b-instruct-v0.2.Q4_K_M`, `tinyllama-1.1b-chat-v1.0.Q8_0` |
| LM Studio | `gpt-oss-20b`, `lfm3-1.7b`, `flint-40b`, `prism-ml/Ternary-Bonsai-2-27B-gguf`, `gemma-4-12b-it`, `unsloth/Qwen3.8-27B-GGUF`, `llama-3.1-8b-instruct`, `gemma-2-9b-it`, `mistral-nemo-instruct`, `Phi-3-mini-4k-instruct` |
| Ollama | `gemma4`, `gpt-oss:20b`, `gpt-oss:120b`, `nemotron-3.5-super:120b`, `flint:40b`, `nemotron-3.5-bolt:e4b`, `lfm3:1.7b`, `mimo-v2.6:9b`, `ministral-3:8b`, `bonsai-2:9b`, `qwen3.6:35b`, `qwen3.8:27b`, `gemma4:12b`, `llama3.2:3b`, `gemma2:9b`, `mistral-nemo:12b`, `phi3.5:mini`, `deepseek-coder-v2` |
| Text Generation WebUI | `local-model` |

## 用 Ollama 60 秒跑起来

```bash
# macOS / Linux / Windows：https://ollama.com/download
ollama pull gpt-oss:20b
curl http://localhost:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss:20b", "messages": [{"role": "user", "content": "你好"}]}'
```

**Claude Code，完全离线：** Ollama 和 LM Studio 都提供 Anthropic 兼容端点，因此
`ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_MODEL=gpt-oss:20b claude` 可以直接用。细节见
[用免费模型跑 Claude Code](../guides/claude-code-with-free-models.md#方案-c完全本地可离线)。

**需要多少硬件？** 粗略估算：4-bit 模型大约每 10 亿参数需要 **0.6 GB（显）存**。8B ≈ 5 GB，20B ≈ 12–14 GB，70B ≈ 40 GB 以上。


---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
