"""Build the GoodBuy logo variants as SVG files, inject them into mockup.html and the app templates.

Text is converted to vector paths from the bundled Manrope font, so the logos look
the same everywhere (favicon, Telegram bot avatar) without the font installed.

Run:  python docs/design/make_logos.py
Needs: pip install fonttools brotli uharfbuzz
"""
import io
import re
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
FONT_FILE = HERE / "fonts" / "Manrope-var.woff2"
MOCKUP = HERE / "mockup.html"

SLOGAN = "FIND IT. LOVE IT. BUY IT."
CHOSEN = 2  # developer chose variant 2 (map pin) on 2026-12-15; logo.svg / icon.svg are copies of it

# Colours: palette B (midnight blue) + gold accent. "light" / "dark" = Telegram theme.
COLORS = {
    "light": {"text": "#0E1A2B", "muted": "#5B6878", "navy1": "#2F5D93", "navy2": "#0B1A30",
              "gold1": "#E2B04E", "gold2": "#A8711A", "on_gold": "#0B1A30"},
    "dark": {"text": "#E7ECF3", "muted": "#93A1B5", "navy1": "#3B6BA5", "navy2": "#14294A",
             "gold1": "#F8D98E", "gold2": "#E0A53E", "on_gold": "#0B1A30"},
}

# ---------------------------------------------------------------- font helpers
_ttf = TTFont(FONT_FILE)
_buf = io.BytesIO()
_ttf.flavor = None
_ttf.save(_buf)
_FONT_BYTES = _buf.getvalue()
_ttf = TTFont(io.BytesIO(_FONT_BYTES))
UPEM = _ttf["head"].unitsPerEm


def _glyphset(wght):
    return _ttf.getGlyphSet(location={"wght": wght})


def shape(text, size, wght=800, tracking=0.0):
    """Return (svg path d, advance width) for text with its baseline at y=0, x starting at 0."""
    face = hb.Face(_FONT_BYTES)
    font = hb.Font(face)
    font.set_variations({"wght": wght})
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    gs = _glyphset(wght)
    order = _ttf.getGlyphOrder()
    scale = size / UPEM
    pen = SVGPathPen(gs)
    x = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + pos.x_offset * scale, -pos.y_offset * scale))
        gs[name].draw(tp)
        x += pos.x_advance * scale + tracking * size
    width = x - tracking * size
    return pen.getCommands(), width


def glyph_centered(char, size, cx, cy, wght=800):
    """Path for one glyph whose ink box is centred on (cx, cy)."""
    gs = _glyphset(wght)
    name = _ttf.getBestCmap()[ord(char)]
    bp = BoundsPen(gs)
    gs[name].draw(bp)
    xmin, ymin, xmax, ymax = bp.bounds
    s = size / UPEM
    dx = cx - (xmin + xmax) / 2 * s
    dy = cy + (ymin + ymax) / 2 * s
    pen = SVGPathPen(gs)
    gs[name].draw(TransformPen(pen, (s, 0, 0, -s, dx, dy)))
    return pen.getCommands()


def f(n):
    return f"{n:.1f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- the pieces
G_V1 = glyph_centered("G", 25, 32, 41)
G_V2 = glyph_centered("G", 19, 32, 26)
G_V3 = glyph_centered("G", 36, 31, 37)


def icon(v, p):
    """64x64 mark. p(name) returns a colour reference; gid is the gradient id prefix."""
    if v == 1:  # shopping bag with a G
        return (f'<rect width="64" height="64" rx="16" fill="url(#{p("gid")}-navy)"/>'
                f'<path d="M24 23v-3.5a8 8 0 0 1 16 0V23" fill="none" stroke="url(#{p("gid")}-gold)" stroke-width="3.6" stroke-linecap="round"/>'
                f'<rect x="14" y="22" width="36" height="34" rx="7" fill="url(#{p("gid")}-gold)"/>'
                f'<path d="{G_V1}" fill="{p("on_gold")}"/>')
    if v == 2:  # map pin with a G
        return (f'<rect width="64" height="64" rx="32" fill="url(#{p("gid")}-navy)"/>'
                f'<path d="M32 8c-10.5 0-18 7.6-18 17.6C14 38 32 56 32 56s18-18 18-30.4C50 15.6 42.5 8 32 8z" fill="url(#{p("gid")}-gold)"/>'
                f'<circle cx="32" cy="26" r="11.5" fill="{p("on_gold")}"/>'
                f'<path d="{G_V2}" fill="url(#{p("gid")}-gold)"/>'
                f'<ellipse cx="32" cy="57.5" rx="7" ry="1.8" fill="{p("on_gold")}" opacity=".35"/>')
    # v == 3: gold tile, big G, a small bag handle
    return (f'<rect width="64" height="64" rx="18" fill="url(#{p("gid")}-gold)"/>'
            f'<path d="M25 15.5v-1a6 6 0 0 1 12 0v1" fill="none" stroke="{p("on_gold")}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="{G_V3}" fill="{p("on_gold")}"/>'
            f'<circle cx="47" cy="47" r="4" fill="{p("on_gold")}"/>')


def defs(p):
    return (f'<defs>'
            f'<linearGradient id="{p("gid")}-gold" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{p("gold1")}"/><stop offset="1" stop-color="{p("gold2")}"/></linearGradient>'
            f'<linearGradient id="{p("gid")}-navy" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{p("navy1")}"/><stop offset="1" stop-color="{p("navy2")}"/></linearGradient>'
            f'<linearGradient id="{p("gid")}-text" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{p("gold1")}"/><stop offset="1" stop-color="{p("gold2")}"/></linearGradient>'
            f'</defs>')


WORD_SIZE = 40
GOOD_D, GOOD_W = shape("Good", WORD_SIZE, 800, -0.02)
BUY_D, BUY_W = shape("Buy", WORD_SIZE, 800, -0.02)


def lockup(v, p):
    """Icon + wordmark + slogan. Returns (inner svg, width, height)."""
    ix, gap = 0, 14
    wx = 64 + gap
    base = 40  # wordmark baseline
    parts = [defs(p), f'<g transform="translate({ix},2)">{icon(v, p)}</g>']
    parts.append(f'<path transform="translate({f(wx)},{base})" d="{GOOD_D}" fill="{p("text")}"/>')
    bx = wx + GOOD_W + 1
    if v == 3:  # "Buy" inside a gold pill
        pad = 8
        parts.append(f'<rect x="{f(bx + 3)}" y="{base - 33}" width="{f(BUY_W + 2 * pad)}" height="42" rx="12" '
                     f'fill="url(#{p("gid")}-gold)"/>')
        parts.append(f'<path transform="translate({f(bx + 3 + pad)},{base})" d="{BUY_D}" fill="{p("on_gold")}"/>')
        word_w = bx + 3 + BUY_W + 2 * pad - wx
    else:  # gold gradient text
        parts.append(f'<path transform="translate({f(bx)},{base})" d="{BUY_D}" fill="url(#{p("gid")}-text)"/>')
        word_w = bx + BUY_W - wx
    # slogan: small caps, wide tracking, stretched to the wordmark width
    s_size = 9.2
    _, raw_w = shape(SLOGAN, s_size, 700, 0)
    tracking = max(0.12, (word_w - raw_w) / (len(SLOGAN) - 1) / s_size)
    s_d, s_w = shape(SLOGAN, s_size, 700, tracking)
    parts.append(f'<path transform="translate({f(wx + 1)},{base + 22})" d="{s_d}" fill="{p("muted")}"/>')
    width = wx + max(word_w, s_w) + 2
    return "".join(parts), width, 68


# ---------------------------------------------------------------- outputs
def palette_file(gid):
    """Colours for a standalone .svg: light values + a <style> that switches to dark."""
    names = {k: f"var(--{k})" for k in COLORS["light"]}
    names["gid"] = gid
    light = ";".join(f"--{k}:{v}" for k, v in COLORS["light"].items())
    dark = ";".join(f"--{k}:{v}" for k, v in COLORS["dark"].items())
    style = f"<style>svg{{{light}}}@media (prefers-color-scheme:dark){{svg{{{dark}}}}}</style>"
    return names.get, style


def palette_inline(gid):
    names = {k: f"var(--logo-{k})" for k in COLORS["light"]}
    names["gid"] = gid
    return names.get


def var_attrs(svg):
    """CSS variables only work in style="", not in presentation attributes like fill="var(--x)"."""
    return re.sub(r'(fill|stroke|stop-color)="(var\(--[\w-]+\))"', r'style="\1:\2"', svg)


def file_svg(inner, w, h, style, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {h}" width="{f(w)}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{style}{var_attrs(inner)}</svg>\n')


def main():
    written = []
    for v in (1, 2, 3):
        p, style = palette_file(f"gb{v}")
        inner, w, h = lockup(v, p)
        (HERE / f"logo-{v}.svg").write_text(file_svg(inner, w, h, style, "GoodBuy — Find It. Love It. Buy It."), encoding="utf-8")
        mark = defs(p) + icon(v, p)
        (HERE / f"icon-{v}.svg").write_text(file_svg(mark, 64, 64, style, "GoodBuy"), encoding="utf-8")
        written += [f"logo-{v}.svg", f"icon-{v}.svg"]
    # logo.svg / icon.svg = the chosen variant (favicon, bot avatar, README)
    for kind in ("logo", "icon"):
        (HERE / f"{kind}.svg").write_text((HERE / f"{kind}-{CHOSEN}.svg").read_text(encoding="utf-8"), encoding="utf-8")
    written.append(f"logo.svg + icon.svg (= variant {CHOSEN})")

    # the app: inline logo partial (colours from CSS variables -> follows the Telegram theme) + favicon
    root = HERE.parent.parent
    inner, w, h = lockup(CHOSEN, palette_inline("gbl"))
    (root / "templates" / "partials" / "logo.html").write_text(
        "{# Generated by docs/design/make_logos.py; do not edit by hand. #}\n"
        f'<svg class="logo" viewBox="0 0 {f(w)} {h}" role="img" aria-label="GoodBuy — Find It. Love It. Buy It.">'
        f"{var_attrs(inner)}</svg>\n", encoding="utf-8")
    (root / "static" / "img" / "icon.svg").write_text((HERE / "icon.svg").read_text(encoding="utf-8"), encoding="utf-8")
    written.append("templates/partials/logo.html, static/img/icon.svg")

    # inline copies for mockup.html: colours come from CSS variables, ids are unique per copy
    html = MOCKUP.read_text(encoding="utf-8")
    counter = iter(range(1000))

    def repl(m):
        kind, v = m.group(1), int(m.group(2))
        p = palette_inline(f"m{v}-{next(counter)}")
        if kind == "logo":
            inner, w, h = lockup(v, p)
            return (f'<svg class="lk" viewBox="0 0 {f(w)} {h}" role="img" aria-label="GoodBuy">'
                    f'{var_attrs(inner)}</svg><!--/logo-->')
        return (f'<svg class="ic" viewBox="0 0 64 64" role="img" aria-label="GoodBuy">'
                f'{var_attrs(defs(p) + icon(v, p))}</svg><!--/logo-->')

    html, n = re.subn(r'<!--(logo|icon):(\d)-->.*?<!--/logo-->', lambda m: f"<!--{m.group(1)}:{m.group(2)}-->" + repl(m),
                      html, flags=re.S)
    MOCKUP.write_text(html, encoding="utf-8")
    print("wrote:", ", ".join(written))
    print("mockup placeholders filled:", n)


if __name__ == "__main__":
    main()
