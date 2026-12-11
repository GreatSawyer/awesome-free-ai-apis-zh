#!/usr/bin/env python3
"""从 data/*.json 生成仓库里的每一页。

    python scripts/build.py           # 写入全部生成文件
    python scripts/build.py --check   # 若有生成文件过期则退出码 1（CI 使用）

生成：README.md（来自 README.template.md）、providers/、models/、local/、
changelog/、tools/coding-tools.md。手写页面在 guides/、examples/ 和仓库根目录，
本脚本不改写它们的正文，只刷新 <!-- nav --> 与 <!-- footer -->。
"""
import collections, json, pathlib, re, sys, unicodedata, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPO = "RitOnchain/awesome-free-ai-apis"
GH = f"https://github.com/{REPO}"
ORANGE = "D97757"

def load(name):
    return json.loads((DATA / f"{name}.json").read_text())

PROVIDERS = load("providers")
MODELS = load("models")
CHANGES = load("changes")
ENDED = load("ended")
LOCAL = load("local-tools")
CODING = load("coding-tools")
PICKS = load("best-picks")
NOTES = load("usage-notes")
BYID = {p["id"]: p for p in PROVIDERS}
LOCALID = {t["id"]: t for t in LOCAL}
API_MODELS = [m for m in MODELS if m["provider"] in BYID]
LOCAL_MODELS = [m for m in MODELS if m["provider"] in LOCALID]
VERIFIED = max(p["verified"] for p in PROVIDERS)

TIER_ORDER = ["permanent", "renewable", "trial"]
TIER_LABEL = {"permanent": "🟢 永久免费额度", "renewable": "🔁 可续期积分", "trial": "🎁 一次性试用"}
TIER_SHORT = {"permanent": "🟢 免费额度", "renewable": "🔁 会续期", "trial": "🎁 试用"}
TIER_PAGE = {"permanent": "permanent-free.md", "renewable": "renewable-credits.md", "trial": "trial-credits.md"}
FLAG_TEXT = {
    "models-unconfirmed": "上次核验时，部分列出的模型 ID 不在该提供商的公开模型列表中。请用你的密钥调用 `GET /models`，查看当前实际上线的模型。",
    "amount-unpublished": "该提供商没有公布免费积分的具体数额。注册后请到控制台查看。",
    "terms-unpublished": "免费试用条款未公布。请把它视为未经确认。",
    "limited-time": "提供商称此免费优惠为限时活动，可能不作通知即结束。",
    "logs-prompts": "每次请求都会被记录，并可能用于研究或评估。切勿发送私人数据。",
    "base-url-unconfirmed": "此 base URL 来自提供商的集成文档。如果调用失败，请到控制台核对。",
    "not-chat": "这不是对话 LLM API，只提供嵌入、重排序或检索。",
}
TYPE_ZH = {
    "chat": "对话",
    "embedding": "嵌入",
    "rerank": "重排序",
    "transcription": "转写",
    "speech": "语音",
    "audio": "音频",
    "image": "图像",
    "video": "视频",
    "ocr": "文字识别",
    "moderation": "内容审核",
}
CHANGE_ZH = {
    "New free provider": "新增免费提供商",
    "Free models added": "新增免费模型",
    "Models no longer free": "模型不再免费",
    "Free tier ended": "免费额度结束",
    "Free again": "恢复免费",
}
CHANGE_ICON = {
    "新增免费提供商": "🆕", "新增免费模型": "➕", "模型不再免费": "➖",
    "免费额度结束": "🪦", "恢复免费": "♻️",
    "New free provider": "🆕", "Free models added": "➕", "Models no longer free": "➖",
    "Free tier ended": "🪦", "Free again": "♻️",
}

def gh_anchor(text):
    """与 GitHub 标题锚点一致：小写，去掉标点和 emoji，空白变成连字符。"""
    out = []
    for ch in text.lower():
        cat = unicodedata.category(ch)
        if ch.isspace() or ch == "-" or cat[0] in "LMN" or cat == "Pc":
            out.append(ch)
    return re.sub(r"\s", "-", "".join(out))

def type_zh(t):
    return TYPE_ZH.get(t, t)

def change_label(change):
    return CHANGE_ZH.get(change, change)

def change_icon(change):
    label = change_label(change)
    return CHANGE_ICON.get(change, CHANGE_ICON.get(label, "•"))

# --------------------------------------------------------------------------- helpers

def cell(v):
    v = "" if v is None else str(v)
    return v.replace("|", "\\|").replace("\n", " ").strip() or "—"

def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    out += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

def short(s, n=110):
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"

def yn(b):
    return "✅" if b else "—"

def rel(from_dir, path):
    """Relative link from a page in from_dir ('' = root) to a repo path."""
    depth = 0 if not from_dir else from_dir.count("/") + 1
    return "../" * depth + path

def plink(p, from_dir=""):
    star = " 🆕" if p.get("new") else ""
    return f"[{p['name']}]({rel(from_dir, 'providers/' + p['id'] + '.md')}){star}"

def ask_claude(prompt, label="问_Claude"):
    q = urllib.parse.quote(prompt, safe="")
    lab = urllib.parse.quote(label, safe="-_")
    return f"[![问 Claude](https://img.shields.io/badge/{lab}-→-{ORANGE}?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q={q})"

def model_count(pid):
    return sum(1 for m in API_MODELS if m["provider"] == pid)

def sort_key(p):
    # friction first (no card, no phone), then more models
    return (TIER_ORDER.index(p["tier"]), p["card"], p["phone"], -model_count(p["id"]), p["name"].lower())

def ctx(n):
    if not n:
        return "—"
    if n >= 1_000_000:
        return f"{round(n/1_000_000, 1):g}M"
    return f"{round(n/1000):g}K"

def friction(p):
    if p["card"]:
        return "💳 信用卡"
    if p["phone"]:
        return "📱 手机"
    s = p.get("signup") or ""
    if s.lower().startswith("none") or s.startswith("无需注册") or "无账号" in s:
        return "🔓 无需账号"
    return "✉️ 邮箱"

def is_china(p):
    hay = " ".join([p["website"], p["base_url"] or "", p["notes"] or ""]).lower()
    # 与上游相同：手机验证，或网址/备注里出现 .cn、china、mainland。
    # 不把译注里的「中文」「香港」算进去，避免把上游未列入本页的提供商加进来。
    return p["phone"] or ".cn" in hay or "china" in hay or "mainland" in hay

def counts():
    fams = {m["family"] or m["name"] for m in API_MODELS}
    return {
        "providers": len(PROVIDERS),
        "permanent": sum(p["tier"] == "permanent" for p in PROVIDERS),
        "renewable": sum(p["tier"] == "renewable" for p in PROVIDERS),
        "trial": sum(p["tier"] == "trial" for p in PROVIDERS),
        "models": len(API_MODELS),
        "families": len(fams),
        "nocard": sum(not p["card"] for p in PROVIDERS),
        "anthropic": sum(p["anthropic"] for p in PROVIDERS),
        "local": len(LOCAL),
        "ended": len(ENDED),
        "changes": len(CHANGES),
        "new": sum(bool(p.get("new")) for p in PROVIDERS),
    }

C = counts()

NAV = ("**[🏠 首页]({r}README.md)** · **[🔑 提供商]({r}providers/README.md)** · **[🧠 模型]({r}models/README.md)** · "
       "**[🤖 Claude Code]({r}guides/claude-code-with-free-models.md)** · **[🚀 快速开始]({r}guides/quickstart.md)** · "
       "**[💻 本地]({r}local/README.md)** · **[🪦 坟场]({r}changelog/graveyard.md)**")

FOLLOW = ("[![关注 @RitOnchain](https://img.shields.io/badge/" + urllib.parse.quote("关注", safe="") + "-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)"
          " [![标星](https://img.shields.io/github/stars/" + REPO + "?style=for-the-badge&logo=github&label=" + urllib.parse.quote("标星") + "&color=" + ORANGE + ")](" + GH + ")")

def header(from_dir):
    r = rel(from_dir, "")
    return NAV.format(r=r) + "\n\n"

def footer(from_dir):
    r = rel(from_dir, "")
    return f"""

---

> [!TIP]
> **免费限额每周都在变。** 我几乎每天都会在 𝕏 上发布新的免费 AI API、模型和 Claude 技巧：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 用交互式 3D 学习 AI 与量化背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

{NAV.format(r=r)}

{FOLLOW}

<sub>由 [@RitOnchain](https://x.com/RitOnchain) 制作 · [hft.md](https://hft.md) · [quants.md](https://quants.md) · 最近核验 {VERIFIED} · 发现变化？[提交 issue]({GH}/issues/new/choose)</sub>
"""

def write(path, text, out):
    out[path] = text.rstrip() + "\n"

# --------------------------------------------------------------------------- provider tables

VAGUE = re.compile(
    r"(?i)^(not published|unspecified|see provider|none specified|credit-based|token-based|"
    r"未公布|未说明|见提供商|未指定|按积分|按 token|-|—)?\.?$"
)

def informative(x):
    t = ("" if x is None else str(x)).strip()
    if not t or VAGUE.match(t):
        return False
    low = t.lower()
    if low.startswith("not published") or t.startswith("未公布"):
        return False
    return True

def whats_free(p):
    if informative(p["free_offer"]):
        return p["free_offer"]
    n = model_count(p["id"])
    if n:
        return f"{n} 个免费模型" + ("，无需信用卡" if not p["card"] else "")
    return p["quota"] if informative(p["quota"]) else "免费额度（限额未公布）"

def limits_of(p, wf):
    parts = [x for x in [p["rate_limit"], p["quota"]] if informative(x) and x != wf]
    return " · ".join(parts) or "未公布"

def provider_rows(ps, from_dir, compact=False):
    rows = []
    for p in ps:
        wf = whats_free(p); limits = limits_of(p, wf)
        if compact:
            rows.append([plink(p, from_dir), short(wf, 70), short(limits, 80), friction(p),
                         yn(p["openai_compatible"]), yn(p["anthropic"]), model_count(p["id"]) or "—"])
        else:
            rows.append([plink(p, from_dir), TIER_SHORT[p["tier"]], short(wf, 90), short(limits, 110),
                         friction(p), yn(p["openai_compatible"]), yn(p["anthropic"]), model_count(p["id"]) or "—",
                         f"[获取密钥]({p['key_url'] or p['website']})"])
    return rows

H_COMPACT = ["提供商", "免费内容", "限额", "注册", "OpenAI API", "Anthropic API", "免费模型"]
H_FULL = ["提供商", "类型", "免费内容", "限额", "注册", "OpenAI API", "Anthropic API", "免费模型", "密钥"]

def legend():
    return ("<sub>**注册：** 🔓 无需账号 · ✉️ 仅邮箱或 OAuth · 📱 手机验证 · 💳 需绑定信用卡（通常不会扣款）。"
            "**Anthropic API** = 可直接用于 Claude Code。🆕 = 本月新增。</sub>")

# --------------------------------------------------------------------------- provider pages

def snippet(p):
    chat = [m for m in API_MODELS if m["provider"] == p["id"] and m["type"] == "chat"]
    pref = ["gpt-oss-120b", "glm-4.7-flash", "deepseek-v4.1-flash", "qwen3.8-27b", "gemma-4-31b", "gemini-3.8-flash"]
    chat.sort(key=lambda m: next((i for i, k in enumerate(pref) if k in (m["id"] or "").lower()), len(pref)))
    mid = chat[0]["id"] if chat else "MODEL_ID"
    base = p["base_url"] or p["native_url"]
    env = re.sub(r"[^A-Z0-9]+", "_", p["id"].upper()) + "_API_KEY"
    parts = []
    if base and p["openai_compatible"]:
        parts.append(f"""### curl

```bash
export {env}="你的密钥"
curl {base.rstrip('/')}/chat/completions \\
  -H "Authorization: Bearer ${env}" \\
  -H "Content-Type: application/json" \\
  -d '{{"model": "{mid}", "messages": [{{"role": "user", "content": "用五个词打个招呼"}}]}}'
```

### Python（OpenAI SDK）

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="{base}", api_key=os.environ["{env}"])
reply = client.chat.completions.create(
    model="{mid}",
    messages=[{{"role": "user", "content": "用五个词打个招呼"}}],
)
print(reply.choices[0].message.content)
```""")
    elif base:
        parts.append(f"该提供商使用自己的（非 OpenAI）API，地址为 `{base}`。请求格式见[官方文档]({p['website']})，也可以在前面加一层 [LiteLLM](https://docs.litellm.ai)，得到 OpenAI 兼容端点。")
    else:
        parts.append(f"注册后，base URL 会显示在提供商控制台里：[{p['key_url'] or p['website']}]({p['key_url'] or p['website']})。")
    if p["anthropic_url"]:
        parts.append(f"""### Claude Code（原生 Anthropic 端点）

```bash
export ANTHROPIC_BASE_URL="{p['anthropic_url']}"
export ANTHROPIC_AUTH_TOKEN="${env}"
export ANTHROPIC_MODEL="{mid}"
export ANTHROPIC_SMALL_FAST_MODEL="{mid}"
claude
```""")
    elif p["anthropic"]:
        parts.append("### Claude Code\n\n该提供商也记录了一个 Anthropic 兼容端点（`/v1/messages`）：把它文档里的 URL 填进 `ANTHROPIC_BASE_URL`。完整步骤见[用免费模型跑 Claude Code](../guides/claude-code-with-free-models.md)。")
    else:
        parts.append("### Claude Code\n\n没有原生 Anthropic 端点。请在上面的 OpenAI 端点前加一个转换代理，见[用免费模型跑 Claude Code → 方案 B](../guides/claude-code-with-free-models.md#方案-b任意-openai-兼容提供商经代理访问)。")
    return "\n\n".join(parts)

def norm(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)", "", s.lower()))

def provider_changes(p):
    key = norm(p["name"])[:8]
    return [c for c in CHANGES if norm(c["provider"])[:8] == key]

def provider_page(p, out):
    d = "providers"
    ms = [m for m in API_MODELS if m["provider"] == p["id"]]
    facts = [
        ["类型", TIER_LABEL[p["tier"]]],
        ["免费内容", p["free_offer"] or "免费额度，限额见下"],
        ["速率限制", p["rate_limit"]],
        ["每日 / 每月限额", p["quota"]],
        ["注册", p["signup"]],
        ["信用卡", "需要（通常不会扣款）" if p["card"] else "不需要"],
        ["手机验证", "需要" if p["phone"] else "不需要"],
        ["OpenAI 兼容 base URL", f"`{p['base_url']}`" if p["base_url"] else "—"],
        ["原生 base URL", f"`{p['native_url']}`" if p["native_url"] and p["native_url"] != p["base_url"] else "同上" if p["native_url"] else "—"],
        ["Anthropic 兼容 URL", f"`{p['anthropic_url']}`" if p["anthropic_url"] else ("支持（见提供商文档）" if p["anthropic"] else "—")],
        ["额外设置", p["extra_setup"] or "无"],
        ["网站", f"[{p['website']}]({p['website']})"],
        ["获取 API 密钥", f"[{p['key_url'] or p['website']}]({p['key_url'] or p['website']})"],
        ["最近核验", p["verified"]],
    ]
    s = [header(d), f"# {p['name']}{' 🆕' if p.get('new') else ''}\n"]
    s.append(f"![{TIER_LABEL[p['tier']]}](https://img.shields.io/badge/{urllib.parse.quote(TIER_LABEL[p['tier']][2:])}-{ORANGE}?style=flat-square) "
             f"![signup](https://img.shields.io/badge/sign--up-{urllib.parse.quote(friction(p)[2:].strip())}-1F1E1D?style=flat-square) "
             f"![models](https://img.shields.io/badge/free_models-{len(ms)}-{ORANGE}?style=flat-square)\n")
    s.append(f"> {p['free_offer'] or p['quota'] or '有限额的免费访问。'}\n")
    if p["notes"]:
        s.append(p["notes"] + "\n")
    if p["flags"]:
        s.append("> [!WARNING]\n" + "\n".join(f"> - {FLAG_TEXT.get(f, f)}" for f in p["flags"]) + "\n")
    s.append("## 一览\n\n" + table(["", ""], facts) + "\n")
    if ms:
        s.append(f"## 免费模型（{len(ms)}）\n\n" + table(["模型", "模型 ID（请求时填写）", "类型", "上下文", "视觉"],
                 [[m["name"], f"`{m['id']}`" if m["id"] else "—", type_zh(m["type"]), ctx(m["context"]), yn(m["vision"])] for m in ms]) + "\n")
    s.append("## 快速开始\n\n" + snippet(p) + "\n")
    ch = provider_changes(p)
    if ch:
        s.append("## 近期变更\n\n" + table(["日期", "变更", "详情"], [[c["date"], f"{change_icon(c['change'])} {change_label(c['change'])}", short(c["details"], 160)] for c in ch[:8]]) + "\n")
    if p.get("verification"):
        s.append(f"## 核验说明\n\n{p['verification']}\n")
    s.append(ask_claude(f"我想使用 {p['name']}（{p['website']}）的免费额度。Base URL：{p['base_url'] or '见文档'}。"
                        f"请带我完成获取密钥、用 Python 发出第一次调用，并待在免费限额内"
                        f"（{p['rate_limit']}；{p['quota']}）。再从 https://github.com/{REPO} 推荐 2 个备用提供商。",
                        "让_Claude_帮我配置"))
    write(f"providers/{p['id']}.md", "\n".join(s) + footer(d), out)

# --------------------------------------------------------------------------- index pages

def providers_index(out):
    d = "providers"
    s = [header(d), f"# 🔑 全部 {C['providers']} 个免费 AI API 提供商\n",
         f"这份名单里的每一家，今天都提供**免费 API**：永久免费额度、会续期的积分，或一次性试用。"
         f"其中 {C['nocard']} 家**不需要信用卡**。最近核验 **{VERIFIED}**。\n",
         "**跳转到：** " + " · ".join(f"[{TIER_LABEL[t]}](#{gh_anchor(TIER_LABEL[t])})" for t in TIER_ORDER)
         + " · [按类别](#按类别)\n", legend() + "\n"]
    for t in TIER_ORDER:
        ps = sorted([p for p in PROVIDERS if p["tier"] == t], key=sort_key)
        s.append(f"## {TIER_LABEL[t]}\n\n" + table(H_FULL, provider_rows(ps, d)) + "\n")
    s.append("""## 按类别

- [🟢 永久免费额度](permanent-free.md) · [🔁 可续期积分](renewable-credits.md) · [🎁 一次性试用](trial-credits.md)
- [🤖 Anthropic 兼容（可直接用于 Claude Code）](anthropic-compatible.md)
- [🔓 无需注册 / 完全不用信用卡](no-card.md)
- [🇨🇳 中国平台与需手机验证](china-and-phone-verified.md)
- [🪦 免费额度已经结束的提供商](../changelog/graveyard.md)
""")
    write("providers/README.md", "\n".join(s) + footer(d), out)

    for t in TIER_ORDER:
        ps = sorted([p for p in PROVIDERS if p["tier"] == t], key=sort_key)
        intro = {
            "permanent": "持续可用的免费访问，带有速率限制。配额按分钟、天或月重置，**不会彻底用完**。从这里开始。",
            "renewable": "一笔免费的积分或 token 额度，每天、每周或每月**重新加满**。",
            "trial": "新账号的**一次性**积分或 token 赠送。适合试一个大模型，不适合生产环境。",
        }[t]
        body = [header(d), f"# {TIER_LABEL[t]}（{len(ps)}）\n", intro + "\n", legend() + "\n", table(H_FULL, provider_rows(ps, d)), ""]
        for p in ps:
            body.append(f"### {plink(p, d)}\n\n{short(p['notes'] or p['free_offer'], 400)}\n\n"
                        f"`{p['base_url'] or p['native_url'] or 'base URL 在控制台中'}` · {friction(p)} · [获取密钥]({p['key_url'] or p['website']})\n")
        write(f"providers/{TIER_PAGE[t]}", "\n".join(body) + footer(d), out)

    ps = sorted([p for p in PROVIDERS if p["anthropic"]], key=sort_key)
    rows = [[plink(p, d), f"`{p['anthropic_url']}`" if p["anthropic_url"] else "见提供商文档", TIER_SHORT[p["tier"]], friction(p), short(whats_free(p), 80)] for p in ps]
    write("providers/anthropic-compatible.md", header(d) + f"# 🤖 Anthropic 兼容的免费提供商（{len(ps)}）\n\n"
          "这些提供商使用 **Anthropic Messages API**（`/v1/messages`），因此 **Claude Code** 和 Anthropic SDK 可以直接调用。"
          "把 `ANTHROPIC_BASE_URL` 设成下面的 URL。完整配置见[用免费模型跑 Claude Code](../guides/claude-code-with-free-models.md)。\n\n"
          + table(["提供商", "Anthropic base URL", "类型", "注册", "免费额度"], rows)
          + "\n\n> [!NOTE]\n> 本地运行器在没有网络时也能用：**Ollama** 和 **LM Studio** 都提供 Anthropic 兼容端点。见[本地与自托管](../local/README.md)。\n"
          + footer(d), out)

    ps = sorted([p for p in PROVIDERS if not p["card"] and not p["phone"]], key=sort_key)
    write("providers/no-card.md", header(d) + f"# 🔓 不用信用卡、不用手机的免费 AI API（{len(ps)}）\n\n"
          "有邮箱（或 Google / GitHub 登录）就够了。标着 🔓 的提供商**完全不需要账号**。\n\n" + legend() + "\n\n"
          + table(H_FULL, provider_rows(ps, d)) + footer(d), out)

    ps = sorted([p for p in PROVIDERS if is_china(p)], key=sort_key)
    write("providers/china-and-phone-verified.md", header(d) + f"# 🇨🇳 中国平台与需手机验证的提供商（{len(ps)}）\n\n"
          "这些提供商需要**手机验证**（常常是中国大陆号码），或者运行在中国区域的平台上。其中不少额度很大，"
          "但从中国境外注册可能很困难。ModelScope、SiliconFlow（.cn）、智谱 BigModel 和火山引擎通常需要实名认证。\n\n"
          + legend() + "\n\n" + table(H_FULL, provider_rows(ps, d)) + footer(d), out)

    for p in PROVIDERS:
        provider_page(p, out)

# --------------------------------------------------------------------------- models

def families():
    fam = collections.defaultdict(lambda: {"names": set(), "providers": set(), "ctx": 0, "vision": False, "type": "chat"})
    for m in API_MODELS:
        f = fam[m["family"] or m["name"].lower()]
        f["names"].add(m["name"]); f["providers"].add(m["provider"]); f["ctx"] = max(f["ctx"], m["context"] or 0)
        f["vision"] |= m["vision"]; f["type"] = m["type"]
    return fam

def pretty_family(key, f):
    names = sorted(f["names"], key=lambda n: (len(n), n))
    return re.sub(r"\s*\((free|uncensored|gguf)\)\s*", " ", names[0], flags=re.I).strip()

def models_pages(out):
    d = "models"
    fam = families()
    multi = sorted([(k, f) for k, f in fam.items() if len(f["providers"]) >= 2], key=lambda kv: (-len(kv[1]["providers"]), kv[0]))
    rows = []
    for k, f in multi:
        provs = sorted(f["providers"], key=lambda i: BYID[i]["name"].lower())
        rows.append([f"**{pretty_family(k, f)}**", type_zh(f["type"]), len(provs), ", ".join(plink(BYID[i], d) for i in provs), ctx(f["ctx"]), yn(f["vision"])])
    write("models/multi-provider.md", header(d) + f"# 🔁 可以在多家提供商免费使用的模型（{len(multi)}）\n\n"
          "同一个开源模型常常在好几家主机上免费。用这一页来做**故障转移**：一家把你限速时，"
          "把同一条提示发给下一家。见[故障转移与速率限制](../guides/failover-and-rate-limits.md)。\n\n"
          + table(["模型", "类型", "免费主机数", "免费提供方", "最大上下文", "视觉"], rows) + footer(d), out)

    chat_h = "💬 对话与推理"
    s = [header(d), f"# 🧠 全部免费模型（{C['models']}）\n",
         f"共 {C['models']} 条免费模型路线，分布在 {C['providers']} 家提供商（{C['families']} 个不同模型）。按有多少家免费提供来排序。\n",
         f"**按类型浏览：** [💬 对话与推理](#{gh_anchor(chat_h)}) · [👁️ 视觉](vision.md) · [🔢 嵌入与重排序](embeddings.md) · "
         "[🎙️ 语音与音频](speech-and-audio.md) · [🎨 图像与视频](image-and-video.md) · [🔁 多家都有](multi-provider.md)\n"]
    by_fam = sorted(fam.items(), key=lambda kv: (-len(kv[1]["providers"]), pretty_family(*kv).lower()))
    rows = []
    for k, f in by_fam:
        if f["type"] != "chat":
            continue
        ids = sorted({m["id"] for m in API_MODELS if (m["family"] or m["name"].lower()) == k and m["id"]}, key=lambda i: (len(i), i))
        provs = sorted(f["providers"], key=lambda i: BYID[i]["name"].lower())
        rows.append([f"**{pretty_family(k, f)}**", f"`{ids[0]}`" if ids else "—", ctx(f["ctx"]), yn(f["vision"]), ", ".join(plink(BYID[i], d) for i in provs)])
    s.append(f"## {chat_h}\n\n<sub>这里的模型 ID 只是一个例子；每家提供商的 ID 可能略有不同。精确 ID 请打开提供商页面。</sub>\n\n"
             + table(["模型", "示例 ID", "上下文", "视觉", "免费提供方"], rows))
    write("models/README.md", "\n".join(s) + footer(d), out)

    def typed(fname, title, intro, pred):
        ms = sorted([m for m in API_MODELS if pred(m)], key=lambda m: (m["name"].lower(), BYID[m["provider"]]["name"]))
        rows = [[m["name"], f"`{m['id']}`" if m["id"] else "—", type_zh(m["type"]), ctx(m["context"]), plink(BYID[m["provider"]], d)] for m in ms]
        write(f"models/{fname}", header(d) + f"# {title}（{len(ms)}）\n\n{intro}\n\n" + table(["模型", "模型 ID", "类型", "上下文", "提供商"], rows) + footer(d), out)

    typed("vision.md", "👁️ 免费视觉模型", "可以接受**图像**输入的对话模型。", lambda m: m["vision"])
    typed("embeddings.md", "🔢 免费嵌入与重排序模型", "用于 RAG、搜索和聚类。另见 [Voyage AI](../providers/voyage-ai.md)、[Jina AI](../providers/jina-ai.md) 和 [Mixedbread](../providers/mixedbread.md)。", lambda m: m["type"] in ("embedding", "rerank"))
    typed("speech-and-audio.md", "🎙️ 免费语音与音频模型", "转写（语音转文字）、文字转语音，以及其他音频模型。", lambda m: m["type"] in ("transcription", "speech", "audio"))
    typed("image-and-video.md", "🎨 免费图像与视频模型", "图像生成、视频生成和文字识别。", lambda m: m["type"] in ("image", "video", "ocr", "moderation"))

# --------------------------------------------------------------------------- local, tools, changelog

def local_page(out):
    d = "local"
    rows = [[f"[{t['name']}]({t['website']})", t["type"], short(t["highlights"], 90), f"`{t['local_url']}`" if t["local_url"] else "—", t["openai_compatible"], short(t["requirements"], 70)] for t in LOCAL]
    lm = collections.defaultdict(list)
    for m in LOCAL_MODELS:
        lm[m["provider"]].append(m)
    mrows = [[LOCALID[k]["name"], ", ".join(f"`{m['id']}`" for m in v)] for k, v in lm.items()]
    write("local/README.md", header(d) + f"""# 💻 本地与自托管：不限量，且数据不出本机（{len(LOCAL)} 个工具）

没有速率限制，不用注册，数据也不会离开你的电脑。唯一的上限是你的硬件。下面每个工具都在 `localhost` 上提供
**OpenAI 兼容**服务，所以本仓库里的代码只要改 base URL 就能用。

{table(["工具", "类型", "特点", "本地 base URL", "OpenAI API", "需要"], rows)}

## 建议先拉取的模型

{table(["工具", "列出的模型"], mrows)}

## 用 Ollama 60 秒跑起来

```bash
# macOS / Linux / Windows：https://ollama.com/download
ollama pull gpt-oss:20b
curl http://localhost:11434/v1/chat/completions \\
  -H "Content-Type: application/json" \\
  -d '{{"model": "gpt-oss:20b", "messages": [{{"role": "user", "content": "你好"}}]}}'
```

**Claude Code，完全离线：** Ollama 和 LM Studio 都提供 Anthropic 兼容端点，因此
`ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_MODEL=gpt-oss:20b claude` 可以直接用。细节见
[用免费模型跑 Claude Code](../guides/claude-code-with-free-models.md#方案-c完全本地可离线)。

**需要多少硬件？** 粗略估算：4-bit 模型大约每 10 亿参数需要 **0.6 GB（显）存**。8B ≈ 5 GB，20B ≈ 12–14 GB，70B ≈ 40 GB 以上。
""" + footer(d), out)

def tools_page(out):
    d = "tools"
    groups = collections.defaultdict(list)
    for t in CODING:
        groups[t["category"]].append(t)
    parts = [header(d), f"# 🛠️ 在你的工具里使用免费模型（{len(CODING)}）\n",
             "几乎每个工具都只需要同样三样东西：**base URL**、**API 密钥**、**模型 ID**。这三项都写在每个[提供商页面](../providers/README.md)上。\n"]
    for g, ts in groups.items():
        parts.append(f"## {g}\n")
        for t in ts:
            parts.append(f"### [{t['name']}]({t['website']}) · {t['kind']}\n\n{t['how']}\n\n```text\n{t['config']}\n```\n")
    write("tools/coding-tools.md", "\n".join(parts) + footer(d), out)

def changelog_pages(out):
    d = "changelog"
    rows = [[c["date"], f"{change_icon(c['change'])} {change_label(c['change'])}", c["provider"], short(c["models"], 120), short(c["details"], 200)] for c in CHANGES]
    write("changelog/free-tier-changes.md", header(d) + f"# 📜 免费额度变更（{len(CHANGES)}）\n\n每一个被新增、移除或改动的免费模型或提供商，最新的在最前。\n\n"
          "<sub>🆕 新增免费提供商 · ➕ 新增免费模型 · ➖ 模型不再免费 · 🪦 免费额度结束 · ♻️ 恢复免费</sub>\n\n"
          + table(["日期", "变更", "提供商", "模型", "详情"], rows) + footer(d), out)
    rows = [[f"**{e['name']}**", e["ended"], short(e["details"], 220), f"[网站]({e['website']})" if e["website"] else "—"] for e in ENDED]
    write("changelog/graveyard.md", header(d) + f"# 🪦 免费额度坟场（{len(ENDED)}）\n\n"
          "这些免费额度**已经没了**。留在这里，是为了让你别再从旧博客里把它们翻出来，也让你看见「免费」变得有多快。"
          "如果哪一家恢复了，它会回到[提供商名单](../providers/README.md)。\n\n"
          + table(["提供商", "结束时间", "发生了什么", "链接"], rows) + footer(d), out)

# --------------------------------------------------------------------------- README

def readme(out):
    tpl = (ROOT / "README.template.md").read_text()
    perm = sorted([p for p in PROVIDERS if p["tier"] == "permanent"], key=sort_key)
    ren = sorted([p for p in PROVIDERS if p["tier"] == "renewable"], key=sort_key)
    tri = sorted([p for p in PROVIDERS if p["tier"] == "trial"], key=sort_key)
    name_to = {norm(p["name"])[:8]: p for p in PROVIDERS}
    pick_rows = []
    for pk in PICKS:
        p = name_to.get(norm(pk["provider"])[:8])
        who = plink(p) if p else (f"[{pk['provider']}](local/README.md)")
        pick_rows.append([f"**{pk['need']}**", who, pk["signup"], short(pk["models"], 70)])
    fam = families()
    top = sorted(fam.items(), key=lambda kv: -len(kv[1]["providers"]))[:12]
    top_rows = [[f"**{pretty_family(k, f)}**", len(f["providers"]), ctx(f["ctx"]), yn(f["vision"])] for k, f in top]
    anth = sorted([p for p in PROVIDERS if p["anthropic_url"]], key=sort_key)
    anth_rows = [[plink(p), f"`{p['anthropic_url']}`", short(limits_of(p, ""), 70)] for p in anth]
    new = [p for p in PROVIDERS if p.get("new")]
    grave = ", ".join(f"**{e['name']}** ({e['ended'][:10]})" for e in ENDED[:6])
    local = " · ".join(f"[{t['name']}]({t['website']})" for t in LOCAL)
    repl = {
        "{{COUNT_PROVIDERS}}": C["providers"], "{{COUNT_MODELS}}": C["models"], "{{COUNT_FAMILIES}}": C["families"],
        "{{COUNT_PERMANENT}}": C["permanent"], "{{COUNT_RENEWABLE}}": C["renewable"], "{{COUNT_TRIAL}}": C["trial"],
        "{{COUNT_NOCARD}}": C["nocard"], "{{COUNT_ANTHROPIC}}": C["anthropic"], "{{COUNT_LOCAL}}": C["local"],
        "{{COUNT_ENDED}}": C["ended"], "{{COUNT_CHANGES}}": C["changes"], "{{COUNT_NEW}}": C["new"], "{{VERIFIED}}": VERIFIED, "{{VERIFIED_BADGE}}": VERIFIED.replace("-", "--"),
        "{{TABLE_PICKS}}": table(["如果你想要…", "用", "注册", "免费模型"], pick_rows),
        "{{TABLE_PERMANENT}}": table(H_COMPACT, provider_rows(perm, "", True)),
        "{{TABLE_RENEWABLE}}": table(H_COMPACT, provider_rows(ren, "", True)),
        "{{TABLE_TRIAL}}": table(H_COMPACT, provider_rows(tri, "", True)),
        "{{TABLE_TOP_MODELS}}": table(["模型", "免费提供商数", "最大上下文", "视觉"], top_rows),
        "{{TABLE_ANTHROPIC}}": table(["提供商", "ANTHROPIC_BASE_URL", "免费限额"], anth_rows),
        "{{LIST_NEW}}": " · ".join(f"[{p['name']}](providers/{p['id']}.md)" for p in new),
        "{{MAX_HOSTS}}": max(len(f["providers"]) for f in fam.values()),
        "{{ASK_CLAUDE_README}}": ask_claude(
            f"我刚看到 https://github.com/{REPO} ，一份已核验的名单，收录了 {C['providers']} 家免费 AI API 提供商。"
            "请一次只问我 3 个简短问题（我在做什么、我所在的国家或地区、能否绑定信用卡或验证手机）。"
            "然后从这份名单里按故障转移顺序选出最适合我的 3 家免费提供商，告诉我每把密钥具体去哪领，"
            "并给我一个 Python 文件：遇到 HTTP 429 时自动切换到下一家。", "问_Claude：_搭建我的免费_AI_栈"),
        "{{LIST_GRAVE}}": grave, "{{LIST_LOCAL}}": local, "{{LEGEND}}": legend(), "{{FOOTER}}": footer("").strip(),
    }
    for k, v in repl.items():
        tpl = tpl.replace(k, str(v))
    left = re.findall(r"\{\{[A-Z_]+\}\}", tpl)
    if left:
        sys.exit(f"README.template.md 里还有未替换的占位符：{left}")
    write("README.md", tpl, out)

# --------------------------------------------------------------------------- hand-written pages

HAND = ["guides/*.md", "examples/README.md", "CONTRIBUTING.md"]

def hand_pages(out):
    """Refresh the shared nav + footer blocks inside hand-written pages, leave the rest untouched."""
    for pattern in HAND:
        for f in sorted(ROOT.glob(pattern)):
            rp = str(f.relative_to(ROOT)); d = str(f.parent.relative_to(ROOT)).replace(".", "")
            t = f.read_text()
            t = re.sub(r"<!-- nav -->.*?<!-- /nav -->", lambda m: "<!-- nav -->\n" + header(d).strip() + "\n<!-- /nav -->", t, flags=re.S)
            t = re.sub(r"<!-- footer -->.*?<!-- /footer -->", lambda m: "<!-- footer -->" + footer(d).rstrip() + "\n<!-- /footer -->", t, flags=re.S)
            write(rp, t, out)

# --------------------------------------------------------------------------- main

def main():
    out = {}
    providers_index(out); models_pages(out); local_page(out); tools_page(out); changelog_pages(out); readme(out); hand_pages(out)
    if "--check" in sys.argv:
        stale = [p for p, t in out.items() if not (ROOT / p).exists() or (ROOT / p).read_text() != t]
        gen_dirs = ["providers", "models", "local", "changelog"]
        orphans = [str(f.relative_to(ROOT)) for d in gen_dirs for f in (ROOT / d).glob("*.md") if str(f.relative_to(ROOT)) not in out]
        if stale or orphans:
            print("已过期（请运行 python scripts/build.py）：", *stale, *orphans, sep="\n  ")
            sys.exit(1)
        print(f"通过：{len(out)} 个生成文件已是最新")
        return
    for d in ["providers", "models", "local", "changelog"]:
        for f in (ROOT / d).glob("*.md"):
            if str(f.relative_to(ROOT)) not in out:
                f.unlink()
    for p, t in out.items():
        f = ROOT / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(t)
    print(f"已生成 {len(out)} 个文件：{C['providers']} 家提供商，{C['models']} 个免费模型，{C['families']} 个模型系列")

if __name__ == "__main__":
    main()
