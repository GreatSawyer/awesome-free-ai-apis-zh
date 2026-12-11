#!/usr/bin/env python3
"""Draw the README banners and the social preview from the live counts in data/.

    pip install cairocffi
    python scripts/banner.py      # writes assets/banner-light.png, banner-dark.png, social-preview.png
"""
import json, math, pathlib
import cairocffi as cairo

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = json.loads((ROOT / "data/providers.json").read_text())
M = json.loads((ROOT / "data/models.json").read_text())
ids = {p["id"] for p in P}
N_PROV = len(P)
N_MOD = sum(m["provider"] in ids for m in M)
N_NOCARD = sum(not p["card"] for p in P)
N_ANTH = sum(p["anthropic"] for p in P)
VERIFIED = max(p["verified"] for p in P)

ORANGE = (0xD9 / 255, 0x77 / 255, 0x57 / 255)
THEMES = {
    "light": dict(bg=(0.961, 0.945, 0.918), ink=(0.122, 0.118, 0.114), sub=(0.38, 0.36, 0.34), card=(1, 1, 1),
                  line=(0.86, 0.83, 0.79), term=(0.122, 0.118, 0.114), termtxt=(0.93, 0.91, 0.88), dot=(0.80, 0.77, 0.72)),
    "dark": dict(bg=(0.106, 0.102, 0.098), ink=(0.96, 0.94, 0.91), sub=(0.70, 0.67, 0.63), card=(0.17, 0.165, 0.16),
                 line=(0.28, 0.27, 0.26), term=(0.06, 0.06, 0.055), termtxt=(0.93, 0.91, 0.88), dot=(0.22, 0.21, 0.20)),
}

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def text(c, s, x, y, size, color, family="Inter", weight=cairo.FONT_WEIGHT_NORMAL):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size); c.set_source_rgb(*color)
    c.move_to(x, y); c.show_text(s)
    return c.text_extents(s)[4]

def draw(path, W, H, t, social=False):
    th = THEMES[t]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*th["bg"]); c.paint()
    # dot grid
    c.set_source_rgb(*th["dot"])
    for gx in range(20, W, 28):
        for gy in range(20, H, 28):
            c.arc(gx, gy, 1.2, 0, 2 * math.pi); c.fill()
    k = H / 560
    L = 80 * k
    # pill
    pill = f"AWESOME LIST  ·  VERIFIED {VERIFIED}"
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(15 * k)
    pw = c.text_extents(pill)[4] + 36 * k
    rrect(c, L, 70 * k, pw, 36 * k, 18 * k); c.set_source_rgba(*ORANGE, 0.14); c.fill()
    text(c, pill, L + 18 * k, 93 * k, 15 * k, ORANGE, weight=cairo.FONT_WEIGHT_BOLD)
    # title
    x = L
    x += text(c, "Awesome ", x, 190 * k, 74 * k, th["ink"], "Inter Display", cairo.FONT_WEIGHT_BOLD)
    text(c, "Free", x, 190 * k, 74 * k, ORANGE, "Inter Display", cairo.FONT_WEIGHT_BOLD)
    text(c, "AI APIs", L, 272 * k, 74 * k, th["ink"], "Inter Display", cairo.FONT_WEIGHT_BOLD)
    text(c, "Every free LLM API key worth having. Verified,", L, 322 * k, 24 * k, th["sub"])
    text(c, "with base URLs, model IDs and Claude Code setups.", L, 354 * k, 24 * k, th["sub"])
    # stat chips
    x = L
    for big, small in [(str(N_PROV), "providers"), (str(N_MOD), "free models"), (str(N_NOCARD), "no card"), (str(N_ANTH), "Claude Code ready")]:
        c.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30 * k)
        bw = c.text_extents(big)[4]
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(15 * k)
        sw = c.text_extents(small)[4]
        w = max(bw, sw) + 36 * k
        rrect(c, x, 392 * k, w, 82 * k, 14 * k); c.set_source_rgb(*th["card"]); c.fill_preserve()
        c.set_source_rgb(*th["line"]); c.set_line_width(1.2); c.stroke()
        text(c, big, x + 18 * k, 432 * k, 30 * k, ORANGE, "Inter Display", cairo.FONT_WEIGHT_BOLD)
        text(c, small, x + 18 * k, 458 * k, 15 * k, th["sub"])
        x += w + 14 * k
    text(c, "github.com/RitOnchain/awesome-free-ai-apis   ·   @RitOnchain", L, 520 * k, 15 * k, th["sub"])

    # right side: stacked key cards + terminal
    R = W - 80 * k
    tw, thh = 560 * k, 300 * k
    tx, ty = R - tw, 150 * k
    for i, (dx, dy, rot, a) in enumerate([(70, -70, -0.10, 0.55), (36, -36, -0.05, 0.8)]):
        c.save(); c.translate(tx + tw / 2 + dx * k, ty + thh / 2 + dy * k); c.rotate(rot)
        rrect(c, -tw / 2, -thh / 2, tw, thh, 18 * k); c.set_source_rgba(*th["card"], 1); c.fill_preserve()
        c.set_source_rgb(*th["line"]); c.set_line_width(1.4); c.stroke()
        text(c, "FREE KEY", -tw / 2 + 26 * k, -thh / 2 + 44 * k, 16 * k, ORANGE, weight=cairo.FONT_WEIGHT_BOLD)
        text(c, "sk-free-•••• •••• ••••", -tw / 2 + 26 * k, -thh / 2 + 76 * k, 20 * k, th["sub"], "DejaVu Sans Mono")
        c.restore()
    rrect(c, tx, ty, tw, thh, 18 * k); c.set_source_rgb(*th["term"]); c.fill()
    for i, col in enumerate([(0.93, 0.42, 0.37), (0.96, 0.75, 0.31), (0.38, 0.78, 0.45)]):
        c.arc(tx + (28 + i * 22) * k, ty + 26 * k, 6.5 * k, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    mono = "DejaVu Sans Mono"; fs = 17 * k; yy = ty + 72 * k; lx = tx + 28 * k
    lines = [
        [("$ ", ORANGE), ("curl $BASE_URL/chat/completions \\", th["termtxt"])],
        [("    -H ", th["termtxt"]), ("\"Authorization: Bearer $FREE_KEY\"", (0.55, 0.80, 0.62))],
        [("    -d ", th["termtxt"]), ("'{\"model\": \"gpt-oss-120b\", ...}'", (0.55, 0.80, 0.62))],
        [("", th["termtxt"])],
        [("✓ ", (0.38, 0.78, 0.45)), ("200 OK", th["termtxt"]), ("   cost: ", (0.6, 0.58, 0.55)), ("$0.00", ORANGE)],
        [("✓ ", (0.38, 0.78, 0.45)), ("429? ", th["termtxt"]), ("→ next free provider", (0.6, 0.58, 0.55))],
    ]
    for ln in lines:
        x = lx
        for seg, col in ln:
            x += text(c, seg, x, yy, fs, col, mono)
        yy += 34 * k
    s.write_to_png(str(path))

if __name__ == "__main__":
    out = ROOT / "assets"; out.mkdir(exist_ok=True)
    draw(out / "banner-light.png", 1600, 560, "light")
    draw(out / "banner-dark.png", 1600, 560, "dark")
    draw(out / "social-preview.png", 1280, 640, "light", social=True)
    print("wrote assets/banner-light.png, banner-dark.png, social-preview.png")
