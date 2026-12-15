"""Generate 3 hero banner variants for the GoodBuy home page.

Run:  python docs/design/make_banners.py
Writes banner-1.svg .. banner-3.svg and banners.html (phone frames, light + dark) next to this file.

Rules the banners follow (same as the logo, see docs/decisions.md):
- No <text>: everything is drawn as shapes, so the art looks the same on every phone.
- The SVG has no background: the .hero gradient (CSS variables) shows through, so light/dark themes keep working.
- Art lives in the top ~2/3; the bottom-left stays calm for the caption ("Bir joyda — hammasi").
- The dark fade behind the caption is CSS (.hero::after), so it spans the full width on wide screens.
- Motion is gentle and switches off with prefers-reduced-motion.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CHOSEN = 1  # developer chose variant 1 (Xarita / floor map) on 2026-12-15
W, H = 360, 190

GOLD, GOLD2, GOLD3 = "#F6D27E", "#E2B04E", "#A8711A"
SKY, NAVY_ON_GOLD = "#8DB3E8", "#0B1A30"

# Logo mark (variant 2): gold map pin with "G", drawn on a 64x64 grid, tip at (32, 56).
PIN = "M32 8c-10.5 0-18 7.6-18 17.6C14 38 32 56 32 56s18-18 18-30.4C50 15.6 42.5 8 32 8z"
G = ("M31.99 33.13Q30.7 33.13 29.53 32.66Q28.36 32.2 27.46 31.3Q26.57 30.4 26.05 29.07Q25.53 27.74 25.53 26"
     "Q25.53 23.73 26.4 22.14Q27.27 20.55 28.74 19.71Q30.2 18.88 31.99 18.88Q34.63 18.88 36.14 20.1Q37.65 21.33 38.17 23.57"
     "L35.52 23.95Q35.15 22.75 34.31 22.03Q33.47 21.32 32.16 21.31Q30.86 21.29 30 21.87Q29.13 22.45 28.7 23.51"
     "Q28.27 24.58 28.27 26Q28.27 27.43 28.7 28.47Q29.13 29.52 30 30.09Q30.86 30.67 32.16 30.69Q33.05 30.71 33.76 30.39"
     "Q34.48 30.07 34.97 29.37Q35.47 28.68 35.68 27.6H33.51V25.6H38.43Q38.45 25.72 38.46 26.04Q38.47 26.35 38.47 26.4"
     "Q38.47 28.37 37.67 29.89Q36.87 31.41 35.42 32.27Q33.97 33.13 31.99 33.13Z")

# Category icons, stroke-only, drawn around (0, 0) in a ~20x20 box.
ICONS = {
    "kiyim": "M-8 -6L-3 -8Q0 -5 3 -8L8 -6L10 -1L6 0V8H-6V0L-10 -1Z",                       # shirt
    "poyabzal": "M-10 5V-3Q-7 -3 -5 0L1 1Q8 2 10 5ZM-10 5H10",                              # sneaker
    "texnika": "M-5 -9H5Q6 -9 6 -8V8Q6 9 5 9H-5Q-6 9 -6 8V-8Q-6 -9 -5 -9ZM-2 6H2",           # phone
    "kafe": "M-7 -4H6L5 6Q0 8 -6 6ZM6 -2Q10 -1 6 3M-3 -10Q-1 -8 -3 -6M1 -10Q3 -8 1 -6",       # cup + steam
    "sovg'a": "M-8 -3H8V8H-8ZM-9 -6H9V-3H-9ZM0 -6V8M0 -6Q-6 -12 -6 -7M0 -6Q6 -12 6 -7",      # gift
    "go'zallik": "M-3 -2H3V9H-3ZM-2 -2V-6H2V-2M-1 -6V-9H1V-6M6 4H10V9H6ZM7 4V1H9V4",           # perfume + lipstick
    "bolalar": "M0 -9Q6 -9 6 -3Q6 2 0 4Q-6 2 -6 -3Q-6 -9 0 -9ZM0 4L-1 6H1ZM0 6Q2 8 0 10",    # balloon
    "sumka": "M-8 -3H8L9 9H-9ZM-4 -3Q-4 -9 0 -9Q4 -9 4 -3",                                  # shopping bag
}


def icon(name, x, y, s=1.0, color="#fff", width=1.6, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<path{c} d="{ICONS[name]}" transform="translate({x:g} {y:g}) scale({s:g})" fill="none" stroke="{color}" '
            f'stroke-width="{width / s:g}" stroke-linecap="round" stroke-linejoin="round"/>')


def pin(cx, tip_y, size, gid, cls=""):
    """Logo pin with its tip at (cx, tip_y); size = height of the 64-grid in px."""
    s = size / 64
    c = f' class="{cls}"' if cls else ""
    return (f'<g{c}><g transform="translate({cx - 32 * s:g} {tip_y - 56 * s:g}) scale({s:g})">'
            f'<path d="{PIN}" fill="url(#{gid}-gold)"/><circle cx="32" cy="26" r="11.5" fill="{NAVY_ON_GOLD}"/>'
            f'<path d="{G}" fill="url(#{gid}-gold)"/></g></g>')


def common_defs(gid):
    return (f'<linearGradient id="{gid}-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GOLD}"/>'
            f'<stop offset="1" stop-color="{GOLD3}"/></linearGradient>'
            f'<radialGradient id="{gid}-glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".55"/>'
            f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>')


def wrap(gid, title, defs, body, css):
    reduced = "@media (prefers-reduced-motion:reduce){." + gid + " *{animation:none!important}}"
    return (f'<svg class="{gid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax meet" '
            f'role="img" aria-label="{title}"><title>{title}</title><style>{css}{reduced}</style>'
            f'<defs>{common_defs(gid)}{defs}</defs>{body}</svg>')


def stars(gid, pts):
    return "".join(f'<circle class="{gid}-tw" style="animation-delay:{i * .7 % 3:.1f}s" cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
                   for i, (x, y, r) in enumerate(pts))


# ---------------------------------------------------------------- 1. Xarita: isometric floor plan, path to the pin
def banner_map():
    gid = "gbb1"
    a, b, tx, ty = 0.74, 0.37, 202, 14

    def P(x, y, h=0.0):
        return (a * x - a * y + tx, b * x + b * y + ty - h)

    def poly(pts, fill, extra=""):
        return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}"{extra}/>'

    out = [poly([P(0, 0), P(200, 0), P(200, 140), P(0, 140)], "rgba(141,179,232,.10)",
                ' stroke="rgba(141,179,232,.35)" stroke-width="1"')]
    stores = [  # x0, y0, x1, y1, height, icon
        (0, 0, 45, 50, 7, "kiyim"), (50, 0, 92, 50, 9, "texnika"), (108, 0, 150, 50, 6, "kafe"), (155, 0, 200, 50, 8, "go'zallik"),
        (0, 90, 45, 140, 6, "bolalar"), (50, 90, 92, 140, 5, "sovg'a"), (108, 90, 150, 140, 7, "sumka"), (155, 90, 200, 140, 13, None),
    ]
    target = stores[-1]
    for x0, y0, x1, y1, h, ic in sorted(stores, key=lambda s: s[0] + s[1]):
        hot = (x0, y0) == target[:2]
        top, side_r, side_l = (("url(#gbb1-gold)", GOLD3, "#C8902E") if hot else
                               ("rgba(141,179,232,.42)", "rgba(20,41,74,.95)", "rgba(36,66,108,.95)"))
        out.append(poly([P(x1, y0), P(x1, y1), P(x1, y1, h), P(x1, y0, h)], side_r))
        out.append(poly([P(x0, y1), P(x1, y1), P(x1, y1, h), P(x0, y1, h)], side_l))
        out.append(poly([P(x0, y0, h), P(x1, y0, h), P(x1, y1, h), P(x0, y1, h)], top,
                        ' stroke="rgba(255,255,255,.25)" stroke-width=".6"'))
        if ic:
            cx, cy = P((x0 + x1) / 2, (y0 + y1) / 2, h)
            out.append(icon(ic, cx, cy, .62, "rgba(255,255,255,.85)", 1.3))
    # atrium + escalator hint
    ax, ay = P(100, 70)
    out.append(f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="13" ry="6.5" fill="none" stroke="rgba(141,179,232,.5)" stroke-dasharray="2 3"/>')
    # route: you-are-here -> corridor -> target door
    route = [P(14, 70), P(178, 70), P(178, 90)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in route)
    out.append(f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round" class="gbb1-route"/>')
    sx, sy = route[0]
    out.append(f'<ellipse class="gbb1-pulse" cx="{sx:.1f}" cy="{sy:.1f}" rx="9" ry="4.5" fill="none" stroke="{SKY}" stroke-width="1.5"/>'
               f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="4" ry="2" fill="{SKY}"/>')
    px, py = P(177.5, 115, 13)
    out.append(f'<ellipse cx="{px:.1f}" cy="{py + 2:.1f}" rx="26" ry="11" fill="url(#gbb1-glow)"/>')
    out.append(pin(px, py - 2, 44, gid, "gbb1-bob"))
    out.append(stars(gid, [(28, 22, 1), (70, 12, .8), (118, 30, 1.1), (46, 60, .7), (300, 14, .9)]))
    css = (".gbb1-route{stroke-dasharray:6 6;animation:gbb1-flow 1.2s linear infinite}"
           "@keyframes gbb1-flow{to{stroke-dashoffset:-12}}"
           ".gbb1-bob{animation:gbb1-bob 2.4s ease-in-out infinite}@keyframes gbb1-bob{50%{transform:translateY(-4px)}}"
           ".gbb1-pulse{transform-box:fill-box;transform-origin:center;animation:gbb1-pulse 2s ease-out infinite}"
           "@keyframes gbb1-pulse{from{transform:scale(.5);opacity:1}to{transform:scale(1.8);opacity:0}}"
           ".gbb1-tw{animation:gbb1-tw 3s ease-in-out infinite}@keyframes gbb1-tw{50%{opacity:.2}}")
    return wrap(gid, "Qavat xaritasi: yo'l oltin belgigacha", "", "".join(out), css)


# ---------------------------------------------------------------- 2. Vitrina: 2-floor mall facade at night
def banner_facade():
    gid = "gbb2"
    defs = (f'<linearGradient id="gbb2-win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".95"/>'
            f'<stop offset="1" stop-color="{GOLD2}" stop-opacity=".55"/></linearGradient>'
            f'<linearGradient id="gbb2-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F3D66"/>'
            f'<stop offset="1" stop-color="#10213A"/></linearGradient>'
            f'<linearGradient id="gbb2-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>')
    x0, x1 = 92, 352
    o = [stars(gid, [(16, 16, 1), (64, 40, .8), (20, 70, .7), (78, 12, 1.1), (346, 8, .8)])]
    # moon
    o.append(f'<path d="M44 10a13 13 0 1 0 12 18a10 10 0 1 1 -12 -18z" fill="{GOLD}" opacity=".9"/>')
    # building
    o.append(f'<rect x="{x0}" y="24" width="{x1 - x0}" height="98" rx="4" fill="url(#gbb2-wall)" stroke="rgba(141,179,232,.35)"/>')
    o.append(f'<rect x="{x0 - 6}" y="20" width="{x1 - x0 + 12}" height="7" rx="3" fill="#2F5D93"/>')
    o.append(f'<rect x="{x0}" y="60" width="{x1 - x0}" height="3" fill="rgba(141,179,232,.45)"/>')  # floor divider
    # roof sign with the pin
    cx = (x0 + x1) / 2
    o.append(f'<rect x="{cx - 24}" y="2" width="48" height="20" rx="10" fill="{NAVY_ON_GOLD}" stroke="{GOLD2}"/>')
    o.append(pin(cx, 20, 20, gid))
    # floor 2: 5 windows
    names2 = ["kiyim", "go'zallik", "kafe", "bolalar", "sovg'a"]
    ww, gap = 44, (x1 - x0 - 5 * 44) / 6
    for i, ic in enumerate(names2):
        wx = x0 + gap + i * (ww + gap)
        o.append(f'<rect class="gbb2-win" style="animation-delay:{i * .9:.1f}s" x="{wx:.1f}" y="31" width="{ww}" height="24" rx="3" fill="url(#gbb2-win)"/>')
        o.append(icon(ic, wx + ww / 2, 43, .72, NAVY_ON_GOLD, 1.6))
    # floor 1: 4 shops with awnings
    names1 = ["texnika", "poyabzal", "sumka", "kiyim"]
    sw, gap = 56, (x1 - x0 - 4 * 56) / 5
    for i, ic in enumerate(names1):
        sx = x0 + gap + i * (sw + gap)
        o.append(f'<rect x="{sx:.1f}" y="76" width="{sw}" height="46" fill="url(#gbb2-win)" opacity=".9"/>')
        stripes = "".join(f'<rect x="{sx + k * 8:.1f}" y="66" width="8" height="10" fill="{GOLD2 if k % 2 else "#2F5D93"}"/>'
                          for k in range(7))
        scallops = "".join(f'<circle cx="{sx + 4 + k * 8:.1f}" cy="76" r="4" fill="{GOLD2 if k % 2 else "#2F5D93"}"/>'
                           for k in range(7))
        o.append(stripes + scallops)
        o.append(icon(ic, sx + sw / 2, 99, 1.0, NAVY_ON_GOLD, 1.8))
    o.append(f'<rect x="{x0 - 20}" y="122" width="{x1 - x0 + 40}" height="26" fill="url(#gbb2-floor)"/>')
    # floating bags
    o.append(f'<g class="gbb2-bob"><path d="M18 92H42L45 124H15Z" fill="url(#gbb2-gold)"/>'
             f'<path d="M24 92Q24 82 30 82Q36 82 36 92" fill="none" stroke="{GOLD}" stroke-width="2.2"/>'
             f'{pin(30, 116, 22, gid)}</g>')
    o.append(f'<g class="gbb2-bob" style="animation-delay:.8s"><path d="M54 104H72L74 128H52Z" fill="{SKY}"/>'
             f'<path d="M58 104Q58 97 63 97Q68 97 68 104" fill="none" stroke="{SKY}" stroke-width="2"/></g>')
    css = (".gbb2-win{animation:gbb2-win 4.5s ease-in-out infinite}@keyframes gbb2-win{50%{opacity:.7}}"
           ".gbb2-bob{animation:gbb2-bob 3s ease-in-out infinite}@keyframes gbb2-bob{50%{transform:translateY(-5px)}}"
           ".gbb2-tw{animation:gbb2-tw 3s ease-in-out infinite}@keyframes gbb2-tw{50%{opacity:.2}}")
    return wrap(gid, "Kechki savdo markazi: 2 qavat, yoritilgan do'konlar", defs, "".join(o), css)


# ---------------------------------------------------------------- 3. Orbita: every category comes to one pin
def banner_orbit():
    gid = "gbb3"
    import math
    cx, cy, rx, ry = 238, 64, 112, 46
    names = ["kiyim", "texnika", "kafe", "poyabzal", "go'zallik", "sovg'a", "bolalar", "sumka"]
    o = [stars(gid, [(20, 18, 1), (60, 46, .8), (110, 14, 1.1), (150, 70, .7), (30, 84, .8), (96, 92, .6)])]
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + 18}" ry="{ry + 10}" fill="none" stroke="rgba(141,179,232,.18)"/>')
    o.append(f'<ellipse class="gbb3-ring" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="rgba(141,179,232,.55)" stroke-dasharray="3 6"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy + 22}" rx="52" ry="22" fill="url(#gbb3-glow)"/>')
    nodes = []
    for i, name in enumerate(names):
        t = -math.pi / 2 + i * 2 * math.pi / len(names) + .2
        x, y = cx + rx * math.cos(t), cy + ry * math.sin(t)
        o.append(f'<path class="gbb3-beam" style="animation-delay:{i * .25:.2f}s" d="M{x:.1f} {y:.1f}L{cx} {cy + 6}" '
                 f'stroke="{GOLD}" stroke-width="1" stroke-dasharray="2 5" opacity=".7"/>')
        nodes.append((y, x, name, i))
    for y, x, name, i in sorted(nodes):  # back to front: lower on screen = closer = bigger
        k = .8 + .3 * (y - (cy - ry)) / (2 * ry)
        o.append(f'<g class="gbb3-bob" style="animation-delay:{i * .35:.2f}s">'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{15 * k:.1f}" fill="#14294A" stroke="rgba(141,179,232,.7)" stroke-width="1.2"/>'
                 f'{icon(name, x, y, .82 * k, "#fff", 1.5)}</g>')
    o.append(pin(cx, cy + 30, 76, gid, "gbb3-pin"))
    css = (".gbb3-ring{animation:gbb3-ring 6s linear infinite}@keyframes gbb3-ring{to{stroke-dashoffset:-90}}"
           ".gbb3-beam{animation:gbb3-beam 1.6s linear infinite}@keyframes gbb3-beam{to{stroke-dashoffset:-14}}"
           ".gbb3-bob{animation:gbb3-bob 3.2s ease-in-out infinite}@keyframes gbb3-bob{50%{transform:translateY(-3px)}}"
           ".gbb3-pin{animation:gbb3-pin 2.8s ease-in-out infinite}@keyframes gbb3-pin{50%{transform:translateY(-3px)}}"
           ".gbb3-tw{animation:gbb3-tw 3s ease-in-out infinite}@keyframes gbb3-tw{50%{opacity:.2}}")
    return wrap(gid, "Hamma bo'limlar bitta oltin belgi atrofida", "", "".join(o), css)


VARIANTS = [
    ("Xarita", "Find It", "Qavat xaritasi 3D ko'rinishda: «siz shu yerdasiz» nuqtasidan oltin yo'l kerakli do'konga, "
     "ustida logodagi belgi. Ilovaning asosiy vazifasini — topishni — birinchi sahifadayoq ko'rsatadi.", banner_map),
    ("Vitrina", "Love It · Buy It", "Kechki savdo markazi: 2 qavat, yoritilgan vitrinalar (kiyim, texnika, kafe...), "
     "tomida GoodBuy belgisi, oldida xarid sumkalari. Eng «iliq» va tanish obraz.", banner_facade),
    ("Orbita", "Hammasi bir joyda", "Barcha bo'limlar (kiyim, texnika, kafe, poyabzal...) oltin belgi atrofida aylanadi "
     "va unga nur bilan ulanadi — «hammasi bir joyda» shiorining o'zi. Eng brendli, minimal.", banner_orbit),
]

PAGE_CSS = """
@font-face{font-family:Manrope;src:url(fonts/Manrope-var.woff2) format("woff2");font-weight:200 800}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Manrope,system-ui,sans-serif;background:#E9EDF3;color:#0E1A2B;padding:24px}
h1{font-size:22px;margin-bottom:4px}.lead{color:#5B6878;margin-bottom:24px;max-width:900px}
.v{margin-bottom:36px}.v h2{font-size:18px}.v h2 small{color:#A8711A;font-weight:700;margin-left:8px}
.v p{color:#5B6878;max-width:760px;margin:4px 0 14px;font-size:14px}
.row{display:flex;gap:20px;flex-wrap:wrap;align-items:flex-start}
.phone{width:360px;border-radius:22px;overflow:hidden;box-shadow:0 10px 30px rgba(11,26,48,.18)}
.phone.wide{width:540px}
.lab{font-size:12px;color:#5B6878;margin:0 0 6px 4px}
.light{--bg:#F4F6F9;--text:#0E1A2B;--soft:#E1E9F4;--acc:#1D3B63;--hero-a:#0B1A30;--hero-b:#2F5D93}
.dark{--bg:#0B1220;--text:#E7ECF3;--soft:#1A2A44;--acc:#8DB3E8;--hero-a:#060B14;--hero-b:#1D3B63}
.screen{background:var(--bg);color:var(--text);padding-bottom:16px}
.hero{position:relative;overflow:hidden;color:#fff;aspect-ratio:36/19;max-height:240px;width:100%;
  background:linear-gradient(160deg,var(--hero-a),var(--hero-b))}
.hero svg{position:absolute;inset:0;width:100%;height:100%}.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 45%,rgba(5,10,20,.7))}
.cap{position:absolute;z-index:1;left:16px;right:16px;bottom:14px;text-shadow:0 1px 8px rgba(0,0,0,.45)}
.cap b{display:block;font-size:21px;font-weight:800;letter-spacing:-.02em;line-height:1.2}.cap span{font-size:13px;opacity:.9}
.pad{padding:14px 16px 0}.pad .logo{width:230px;display:block}
.soon{margin-top:12px;padding:12px 14px;border-radius:16px;background:var(--soft);font-size:13px}.soon b{color:var(--acc)}
"""


def phone(svg, theme, logo, wide=False):
    return (f'<div><div class="lab">{"Keng ekran (540px)" if wide else ("Yorug' rejim" if theme == "light" else "Qorong'i rejim")}</div>'
            f'<div class="phone{" wide" if wide else ""} {theme}"><div class="screen"><section class="hero">{svg}'
            f'<div class="cap"><b>Bir joyda — hammasi</b><span>2 qavat · 14 do\'kon · har kuni 10:00–22:00</span></div></section>'
            f'<div class="pad">{logo}<p class="soon"><b>Tez kunda:</b> do\'konni nomi yoki "nima sotadi" bo\'yicha qidirish '
            f'va qavat xaritasida ko\'rish.</p></div></div></div></div>')


def main():
    import re
    src = (HERE / "logo.svg").read_text(encoding="utf-8")
    dark_block = re.search(r"@media \(prefers-color-scheme:dark\)\{svg\{(.*?)\}\}", src)
    # light copy: no media query (stays light even if this PC is dark); dark copy: forced dark, own gradient ids
    logo_l = src.replace(dark_block.group(0), "").replace("<svg ", '<svg class="logo" ', 1)
    logo_d = (src.replace(dark_block.group(0), "svg.forcedark{" + dark_block.group(1) + "}")
              .replace("gb2-", "gb2d-").replace("<svg ", '<svg class="logo forcedark" ', 1))
    blocks = []
    for n, (name, tag, desc, fn) in enumerate(VARIANTS, 1):
        svg = fn()
        (HERE / f"banner-{n}.svg").write_text(svg, encoding="utf-8")
        blocks.append(f'<section class="v"><h2>{n}. {name}<small>{tag}</small></h2><p>{desc}</p><div class="row">'
                      f'{phone(svg, "light", logo_l)}{phone(svg, "dark", logo_d)}{phone(svg, "dark", logo_d, True)}</div></section>')
    html = (f'<!doctype html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>GoodBuy — banner variantlari</title><style>{PAGE_CSS}</style></head><body>'
            f'<h1>Bosh sahifa banneri: 3 variant</h1><p class="lead">Matn va logo o\'zgarmaydi, faqat tepadagi rasm. '
            f'Hammasi shakl (path) bilan chizilgan, matnsiz; harakat yumshoq va telefonda «harakatni kamaytirish» yoqilsa to\'xtaydi. '
            f'Generator: <code>docs/design/make_banners.py</code>.</p>{"".join(blocks)}</body></html>')
    (HERE / "banners.html").write_text(html, encoding="utf-8")
    partial = ROOT / "templates" / "partials" / "hero_banner.html"
    partial.write_text("{# generated by docs/design/make_banners.py (variant %d) - do not edit by hand #}\n%s\n"
                       % (CHOSEN, (HERE / f"banner-{CHOSEN}.svg").read_text(encoding="utf-8")), encoding="utf-8")
    print(f"templates/partials/hero_banner.html = variant {CHOSEN}")
    for n in range(1, 4):
        print(f"banner-{n}.svg  {len((HERE / f'banner-{n}.svg').read_bytes()) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
