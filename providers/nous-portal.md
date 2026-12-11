**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**


# Nous Portal

![🟢 永久免费额度](https://img.shields.io/badge/%E6%B0%B8%E4%B9%85%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-%E4%BF%A1%E7%94%A8%E5%8D%A1-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-4-D97757?style=flat-square)

> 0 美元方案，但注册时需要绑定支付方式（Stripe 的 0 美元结账）

Nous Research 为其开源权重 Hermes 模型家族提供的官方 API 门户。长期有每月 0 美元的免费档；注册时需要绑定支付方式（一笔不会扣款的 0 美元 Stripe 结账），即可使用一份会轮换的免费模型目录。确切速率限制没有完全公布——大规模使用前请到 portal.nousresearch.com 核对当前数字。

> [!WARNING]
> - 上次核验时，部分列出的模型 ID 不在该提供商的公开模型列表中。请用你的密钥调用 `GET /models`，查看当前实际上线的模型。

## 一览

|  |  |
|---|---|
| 类型 | 🟢 永久免费额度 |
| 免费内容 | 0 美元方案，但注册时需要绑定支付方式（Stripe 的 0 美元结账） |
| 速率限制 | 标准速率限制（数字未公布） |
| 每日 / 每月限额 | 仅免费模型（没有每月积分） |
| 注册 | 需要信用卡（通常不会扣款） |
| 信用卡 | 需要（通常不会扣款） |
| 手机验证 | 不需要 |
| OpenAI 兼容 base URL | `https://inference-api.nousresearch.com/v1` |
| 原生 base URL | 同上 |
| Anthropic 兼容 URL | — |
| 额外设置 | 无 |
| 网站 | [https://portal.nousresearch.com](https://portal.nousresearch.com) |
| 获取 API 密钥 | [https://portal.nousresearch.com](https://portal.nousresearch.com) |
| 最近核验 | 2026-12-10 |

## 免费模型（4）

| 模型 | 模型 ID（请求时填写） | 类型 | 上下文 | 视觉 |
|---|---|---|---|---|
| StepFun Step 3.7 Flash | `stepfun/step-3.7-flash:free` | 对话 | 262K | — |
| Upstage Solar Mini 4 | `upstage/solar-mini4:free` | 对话 | 524K | — |
| Qwen4 Max | `qwen/qwen4-max:free` | 对话 | 1M | — |
| Hunyuan Hy4 Flash | `tencent/hy4-flash:free` | 对话 | 1.1M | — |

## 快速开始

### curl

```bash
export NOUS_PORTAL_API_KEY="你的密钥"
curl https://inference-api.nousresearch.com/v1/chat/completions \
  -H "Authorization: Bearer $NOUS_PORTAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "stepfun/step-3.7-flash:free", "messages": [{"role": "user", "content": "用五个词打个招呼"}]}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://inference-api.nousresearch.com/v1", api_key=os.environ["NOUS_PORTAL_API_KEY"])
reply = client.chat.completions.create(
    model="stepfun/step-3.7-flash:free",
    messages=[{"role": "user", "content": "用五个词打个招呼"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。

## 近期变更

| 日期 | 变更 | 详情 |
|---|---|---|
| 2026-12-06 | ➖ 模型不再免费 | — |
| 2026-11-18 | ➖ 模型不再免费 | 已不在免费目录中（已对照 Nous Portal 自己的模型目录核验）。 |
| 2026-11-18 | ➕ 新增免费模型 | — |
| 2026-11-04 | ➖ 模型不再免费 | 已不在 inference-api.nousresearch.com/v1/models 的免费列表中（Nov 4, 2026）。 |
| 2026-11-04 | ➕ 新增免费模型 | — |
| 2026-10-21 | ➖ 模型不再免费 | Step 5 Preview 在 Nous Portal 上已改为付费（实时目录，Oct 21 2026）。 |
| 2026-10-21 | ➕ 新增免费模型 | — |
| 2026-10-13 | ➖ 模型不再免费 | 已不在 Nous Portal 的模型目录中（实时 /v1/models，Oct 2026）。 |

## 核验说明

模型列表核验：公开模型列表中，列出的 4 个模型有 4 个未找到（upstage/solar-mini4:free、stepfun/step-3.7-flash:free、qwen/qwen4-max:free）。

[![问 Claude](https://img.shields.io/badge/%E8%AE%A9_Claude_%E5%B8%AE%E6%88%91%E9%85%8D%E7%BD%AE-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=%E6%88%91%E6%83%B3%E4%BD%BF%E7%94%A8%20Nous%20Portal%EF%BC%88https%3A%2F%2Fportal.nousresearch.com%EF%BC%89%E7%9A%84%E5%85%8D%E8%B4%B9%E9%A2%9D%E5%BA%A6%E3%80%82Base%20URL%EF%BC%9Ahttps%3A%2F%2Finference-api.nousresearch.com%2Fv1%E3%80%82%E8%AF%B7%E5%B8%A6%E6%88%91%E5%AE%8C%E6%88%90%E8%8E%B7%E5%8F%96%E5%AF%86%E9%92%A5%E3%80%81%E7%94%A8%20Python%20%E5%8F%91%E5%87%BA%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%B0%83%E7%94%A8%EF%BC%8C%E5%B9%B6%E5%BE%85%E5%9C%A8%E5%85%8D%E8%B4%B9%E9%99%90%E9%A2%9D%E5%86%85%EF%BC%88%E6%A0%87%E5%87%86%E9%80%9F%E7%8E%87%E9%99%90%E5%88%B6%EF%BC%88%E6%95%B0%E5%AD%97%E6%9C%AA%E5%85%AC%E5%B8%83%EF%BC%89%EF%BC%9B%E4%BB%85%E5%85%8D%E8%B4%B9%E6%A8%A1%E5%9E%8B%EF%BC%88%E6%B2%A1%E6%9C%89%E6%AF%8F%E6%9C%88%E7%A7%AF%E5%88%86%EF%BC%89%EF%BC%89%E3%80%82%E5%86%8D%E4%BB%8E%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis%20%E6%8E%A8%E8%8D%90%202%20%E4%B8%AA%E5%A4%87%E7%94%A8%E6%8F%90%E4%BE%9B%E5%95%86%E3%80%82)

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 首页](../README.md)** · **[🔑 提供商](../providers/README.md)** · **[🧠 模型](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 快速开始](../guides/quickstart.md)** · **[💻 本地](../local/README.md)** · **[🪦 坟场](../changelog/graveyard.md)**

[![关注 @RitOnchain](https://img.shields.io/badge/%E5%85%B3%E6%B3%A8-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![标星](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=%E6%A0%87%E6%98%9F&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 2026-12-10 · 发现变化？[提交 issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
