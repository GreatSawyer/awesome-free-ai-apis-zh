#!/usr/bin/env python3
"""校验 data/*.json。每次提交前运行（CI 也会跑）。

    python scripts/validate.py
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
errors = []

def err(msg):
    errors.append(msg)

providers = json.loads((DATA / "providers.json").read_text())
models = json.loads((DATA / "models.json").read_text())
local = json.loads((DATA / "local-tools.json").read_text())

REQUIRED = ["id", "name", "tier", "website", "free_offer", "rate_limit", "quota", "signup", "card", "phone",
            "openai_compatible", "anthropic", "verified", "flags"]
TIERS = {"permanent", "renewable", "trial"}
URL = re.compile(r"^https?://[^\s]+$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Closed models must only appear on their owner's own platform (e.g. Gemini on Google).
CLOSED = re.compile(r"(?i)\b(claude|gpt-[4-9](?!-?oss)|gpt-4o|grok|o[134]-)")
OWNER_OK = {"google-ai-studio", "google-vertex-ai-express-mode", "vercel-ai-gateway"}

ids = set()
for p in providers:
    pid = p.get("id", "?")
    for k in REQUIRED:
        if k not in p:
            err(f"{pid}：缺少字段 '{k}'")
    if pid in ids:
        err(f"{pid}：id 重复")
    ids.add(pid)
    if not re.fullmatch(r"[a-z0-9-]+", pid):
        err(f"{pid}：id 必须是小写 kebab-case")
    if p.get("tier") not in TIERS:
        err(f"{pid}：tier 必须是 {sorted(TIERS)} 之一")
    for k in ["website", "key_url", "base_url", "native_url", "anthropic_url"]:
        v = p.get(k)
        if v and not URL.match(v):
            err(f"{pid}：{k} 不是 URL：{v!r}")
    if not p.get("website"):
        err(f"{pid}：必须填写 website")
    if not DATE.match(p.get("verified", "")):
        err(f"{pid}：verified 必须是 YYYY-MM-DD")
    if not (p.get("free_offer") or p.get("quota")):
        err(f"{pid}：要写明免费内容（free_offer 或 quota）")
    if p.get("openai_compatible") and not (p.get("base_url") or p.get("flags") and "limited-time" in p["flags"]):
        err(f"{pid}：OpenAI 兼容的提供商需要 base_url")

local_ids = {t["id"] for t in local}
for m in models:
    if m["provider"] not in ids and m["provider"] not in local_ids:
        err(f"模型 {m.get('name')}：未知提供商 '{m['provider']}'")
    if not m.get("name"):
        err(f"id 为 {m.get('id')} 的模型：缺少 name")
    if m["provider"] in ids and m["provider"] not in OWNER_OK and CLOSED.search(f"{m.get('name')} {m.get('id')}"):
        err(f"模型 {m['name']}（提供商 {m['provider']}）：不允许把别人的闭源模型转卖成免费（见 CONTRIBUTING.md）")

if errors:
    print(f"data/ 里有 {len(errors)} 个问题：")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)
print(f"通过：{len(providers)} 家提供商，{len(models)} 个模型，{len(local)} 个本地工具")
