# CLAUDE.md

本仓库是 **Awesome Free AI APIs** 的非官方简体中文译本：一份由 @RitOnchain 核验过的免费 AI API 提供商与模型名单。原文：Awesome Free AI APIs by @RitOnchain - https://github.com/RitOnchain/awesome-free-ai-apis

## 如何构建

- `data/*.json` 是事实来源。`scripts/build.py` 会生成 `README.md`（来自 `README.template.md`）、`providers/`、`models/`、`local/`、`changelog/` 和 `tools/coding-tools.md`。
- 不要手改生成文件。改 `data/` 或 `README.template.md`，然后运行：
  ```bash
  python scripts/validate.py && python scripts/build.py && python scripts/build.py --check
  ```
- 手写页面：`guides/`、`examples/`、`CONTRIBUTING.md` 和根目录文件。它们的 `<!-- nav -->` 和 `<!-- footer -->` 由 `build.py` 刷新；不要改这两个块里面的内容。
- `scripts/xlsx_to_json.py` 用于从维护者的主表格批量导入。上游表格是英文的。

## 数据规则

- 只收录提供商**自己的官方页面**写明的免费优惠。数字按原文引用；`verified` 设为今天的日期。
- **绝不收录闭源模型的转卖商**（并非模型所有者提供的免费 GPT / Claude / Grok / Gemini）。`scripts/validate.py` 会检查这一点。
- 免费额度结束时，把提供商移到 `data/ended.json`，删掉它的模型，并在 `data/changes.json` 顶部加一条。
- 本译本使用简体中文、短句，不要营销腔。JSON 的键、`tier`、`type`、`flags` 仍用英文枚举，页面会显示中文。

## 斜杠命令

`.claude/commands/` 里有 `/find-free-model`、`/setup-provider`、`/compare`、`/verify-provider`、`/add-provider`。
