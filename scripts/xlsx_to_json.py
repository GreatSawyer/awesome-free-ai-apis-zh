#!/usr/bin/env python3
"""Import the master spreadsheet into data/*.json.

Usage: python scripts/xlsx_to_json.py path/to/Free_LLM_Resources.xlsx

The JSON files in data/ are the source of truth for the repo. Run this only
for a bulk refresh from the spreadsheet, then re-run scripts/build.py.
"""
import json, re, sys, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

TIER = {
    "Permanent free tier": "permanent",
    "Renewable credits (reset daily/monthly)": "renewable",
    "One-time trial credits": "trial",
    "Trial credits (not categorised)": "trial",
}

def slug(s):
    s = re.sub(r"\(.*?\)", "", s).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def clean(v):
    if v is None:
        return ""
    v = str(v).strip()
    return "" if v in ("None", "-", "See provider") else v

def rows(ws):
    hdr = [c.value for c in ws[1]]
    for r in ws.iter_rows(min_row=2, values_only=True):
        if any(c is not None for c in r):
            yield dict(zip(hdr, r))

def main(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    providers, models = [], []
    for r in rows(wb["API Keys & Providers"]):
        if not r.get("Provider"):
            continue
        name = r["Provider"].strip()
        p = {
            "id": slug(name),
            "name": name,
            "tier": TIER.get(r["Access Type"], "trial"),
            "website": clean(r["Website"]),
            "key_url": clean(r["Get API Key / Sign-up Link"]),
            "base_url": clean(r["API Base URL (OpenAI-compatible)"]),
            "native_url": clean(r["Native API Base URL"]),
            "anthropic_url": clean(r["Anthropic-compatible URL (Claude Code)"]),
            "free_offer": clean(r["What Is Free (credits / allowance)"]),
            "rate_limit": clean(r["Rate Limit"]),
            "quota": clean(r["Daily / Monthly Limit"]),
            "signup": clean(r["Sign-up Requirement"]),
            "card": clean(r["Card Required"]) == "Yes",
            "phone": clean(r["Phone Required"]) == "Yes",
            "openai_compatible": clean(r["OpenAI-Compatible"]).startswith("Yes"),
            "extra_setup": clean(r["Extra Setup Needed"]),
            "notes": clean(r["Notes"]),
            "verification": clean(r["Verified Notes"]),
            "verified": "2026-12-10",
            "flags": [],
        }
        providers.append(p)
    ids = {p["name"]: p["id"] for p in providers}
    local_names = [clean(r["Tool"]) for r in rows(wb["Local & Self-Hosted Tools"])]
    ids.update({n: "local-" + slug(n) for n in local_names})
    for r in rows(wb["Free Models"]):
        if not r.get("Provider") or r["Provider"] not in ids:
            continue
        models.append({
            "provider": ids[r["Provider"]],
            "name": clean(r["Model Name"]),
            "id": clean(r["Model ID (send this in API)"]),
            "family": clean(r["Model Family Key"]),
            "type": clean(r["Model Type"]) or "chat",
            "context": int(r["Context (tokens)"]) if isinstance(r["Context (tokens)"], (int, float)) else None,
            "vision": clean(r["Vision"]) == "Yes",
        })
    changes = [{
        "date": str(r["Date"])[:10], "change": clean(r["Change"]), "provider": clean(r["Provider"]),
        "models": clean(r["Models Affected"]), "details": clean(r["Details"]), "website": clean(r["Provider Website"]),
    } for r in rows(wb["Free Tier Changes"])]
    ended = [{
        "name": clean(r["Provider"]), "ended": clean(r["Free Tier Ended"]), "details": clean(r["Details"]),
        "description": clean(r["Description"]), "website": clean(r["Website"]),
    } for r in rows(wb["Ended Free Tiers"])]
    local = [{
        "id": "local-" + slug(clean(r["Tool"])), "name": clean(r["Tool"]), "type": clean(r["Type"]), "highlights": clean(r["Highlights"]),
        "website": clean(r["Website / Download"]), "local_url": clean(r["Local API Base URL"]),
        "openai_compatible": clean(r["OpenAI-Compatible"]), "cost": clean(r["Cost / Limits"]),
        "requirements": clean(r["Requirements"]), "models": clean(r["Models Listed"]), "notes": clean(r["Notes"]),
    } for r in rows(wb["Local & Self-Hosted Tools"])]
    coding = [{
        "name": clean(r["Tool"]), "category": clean(r["Category"]), "kind": clean(r["Language / Type"]),
        "website": clean(r["Website"]), "how": clean(r["How To Use Free Models"]), "config": clean(r["Install / Config"]),
    } for r in rows(wb["Coding Tools & Frameworks"])]
    picks = [{
        "need": clean(r["If You Want"]), "provider": clean(r["Use This Provider"]), "signup": clean(r["Sign-up"]),
        "limits": clean(r["Free Limits"]), "models": clean(r["Free Models"]),
    } for r in rows(wb["Best Picks By Need"])]
    notes = [{"topic": clean(r["Topic"]), "note": clean(r["Note"])} for r in rows(wb["Usage Notes"])]
    for name, obj in [("providers", providers), ("models", models), ("changes", changes), ("ended", ended),
                      ("local-tools", local), ("coding-tools", coding), ("best-picks", picks), ("usage-notes", notes)]:
        (DATA / f"{name}.json").write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
        print(f"{name}: {len(obj)}")

if __name__ == "__main__":
    main(sys.argv[1])
