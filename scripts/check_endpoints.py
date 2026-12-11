#!/usr/bin/env python3
"""Check which free models are live, using your own API keys.

For every provider whose key is in your environment, calls GET {base_url}/models
and reports listed free models that the provider no longer returns.

    export GROQ_API_KEY=... OPENROUTER_API_KEY=...
    python scripts/check_endpoints.py            # all providers you have keys for
    python scripts/check_endpoints.py groq       # one provider

Key variable name = provider id in UPPER_SNAKE_CASE + _API_KEY (e.g. GOOGLE_AI_STUDIO_API_KEY).
Standard library only.
"""
import json, os, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
providers = json.loads((ROOT / "data/providers.json").read_text())
models = json.loads((ROOT / "data/models.json").read_text())
only = set(sys.argv[1:])

def env_name(pid):
    return re.sub(r"[^A-Z0-9]+", "_", pid.upper()) + "_API_KEY"

checked = 0
for p in providers:
    if only and p["id"] not in only:
        continue
    key = os.environ.get(env_name(p["id"]))
    base = p.get("base_url")
    if not key or not base or "{" in base:
        continue
    checked += 1
    req = urllib.request.Request(base.rstrip("/") + "/models", headers={"Authorization": f"Bearer {key}", "User-Agent": "awesome-free-ai-apis"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            live = {m.get("id") for m in json.load(r).get("data", [])}
    except Exception as e:
        print(f"✗ {p['name']}: {e}")
        continue
    listed = [m["id"] for m in models if m["provider"] == p["id"] and m.get("id")]
    missing = [m for m in listed if m not in live]
    status = "✓" if not missing else "⚠"
    print(f"{status} {p['name']}: {len(listed) - len(missing)}/{len(listed)} listed models live" + (f"; missing: {', '.join(missing)}" if missing else ""))

if not checked:
    print("No provider keys found. Set e.g. GROQ_API_KEY (provider id in UPPER_SNAKE_CASE + _API_KEY).")
