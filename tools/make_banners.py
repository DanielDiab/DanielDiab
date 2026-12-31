"""Animated SVG banners for the GitHub profile README, in the portfolio's palette and type.

Text is converted to outlines from TikTok Sans (OFL), so it renders the same everywhere.
usage: python tools/make_banners.py <font.woff2> assets [--static]

Needs fonttools and brotli. The font is the variable TikTok Sans with wdth and wght axes,
e.g. node_modules/@fontsource-variable/tiktok-sans/files/tiktok-sans-latin-wdth-normal.woff2
from the portfolio repo. --static writes a frozen version for previews.
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment, decomposeSuperBezierSegment

FONT, OUT = sys.argv[1], Path(sys.argv[2])
STATIC = "--static" in sys.argv
OUT.mkdir(parents=True, exist_ok=True)

INDIGO, INK, GOLD, WHITE, BONE = "#2d4351", "#1b1b1b", "#cda247", "#f6f3ec", "#e1d8c9"
W = 1200

_cache = {}


def inst(wdth, wght):
    key = (wdth, wght)
    if key not in _cache:
        _cache[key] = instancer.instantiateVariableFont(TTFont(FONT), {"wdth": wdth, "wght": wght})
    return _cache[key]


def glyph_d(font, gname):
    """Path in font units using only M/L/Q/C/Z."""
    gs = font.getGlyphSet()
    rec = DecomposingRecordingPen(gs)
    gs[gname].draw(rec)
    out = []
    f = lambda p: f"{round(p[0])} {round(p[1])}"
    for op, args in rec.value:
        if op == "moveTo":
            out.append("M" + f(args[0]))
        elif op == "lineTo":
            out.append("L" + f(args[0]))
        elif op == "qCurveTo":
            for c, p in decomposeQuadraticSegment(args) if args[-1] is not None else []:
                out.append("Q" + f(c) + " " + f(p))
        elif op == "curveTo":
            for a, b, c in decomposeSuperBezierSegment(args):
                out.append("C" + f(a) + " " + f(b) + " " + f(c))
        elif op in ("closePath", "endPath"):
            out.append("Z")
    return "".join(out)


def shape(text, wdth, wght, size, track=0.0):
    """[(gname, x)] in px plus total width. No kerning: fine for these lines."""
    font = inst(wdth, wght)
    upm = font["head"].unitsPerEm
    s = size / upm
    cmap, hmtx = font.getBestCmap(), font["hmtx"]
    x, out = 0.0, []
    for ch in text:
        g = cmap[ord(ch)]
        out.append((g, x))
        x += hmtx[g][0] * s + track * size
    return out, x - track * size, s


def text_paths(text, x0, base, size, fill, wdth=100, wght=500, track=0.0, anchor="start",
               cls=None, delay0=0.0, step=0.0):
    glyphs, width, s = shape(text, wdth, wght, size, track)
    if anchor == "middle":
        x0 -= width / 2
    elif anchor == "end":
        x0 -= width
    font = inst(wdth, wght)
    parts = []
    i = 0
    for g, x in glyphs:
        d = glyph_d(font, g)
        if not d:
            continue
        tr = f'transform="translate({x0 + x:.1f} {base}) scale({s:.5f} {-s:.5f})"'
        path = f'<path {tr} d="{d}"/>'
        if cls:
            path = f'<g class="{cls}" style="animation-delay:{delay0 + i * step:.2f}s">{path}</g>'
        parts.append(path)
        i += 1
    return f'<g fill="{fill}">' + "".join(parts) + "</g>", width


def svg(h, body, css, label):
    if STATIC:
        css = ""
    reduced = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'role="img" aria-label="{label}"><title>{label}</title>'
            f"<style>{css}{reduced}</style>{body}</svg>")


# ---------------------------------------------------------------------------- proof band
def proof():
    H = 230
    items = [
        ("1ST", "In Colombia at", "IEEEXtreme 19.0"),
        ("6", "MCP servers behind", "one runtime in Charter"),
        ("\u221225%", "LLM operating cost", "for a freelance client"),
        ("70+", "Members in the IEEE", "chapter I lead"),
    ]
    col = (W - 96) / 4
    widest = max(shape(b, 150, 800, 100)[1] for b, _, _ in items)
    big_size = min(84, (col - 36) / widest * 100)
    body = [f'<rect width="{W}" height="{H}" fill="{INK}"/>']
    for i, (big, l1, l2) in enumerate(items):
        x = 48 + i * col
        b, _ = text_paths(big, x, 112, big_size, GOLD, wdth=150, wght=800)
        a, _ = text_paths(l1, x, 156, 19, WHITE, wdth=100, wght=500)
        c, _ = text_paths(l2, x, 182, 19, WHITE, wdth=100, wght=500)
        body.append(f'<g class="up" style="animation-delay:{0.15 + i * 0.12:.2f}s">{b}<g opacity=".8">{a}{c}</g></g>')
    css = (".up{animation:up .9s cubic-bezier(.2,.7,.1,1) both}"
           "@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}")
    return svg(H, "".join(body), css, "1st in Colombia at IEEEXtreme 19.0. 6 MCP servers behind one runtime in Charter. 25% lower LLM operating cost for a freelance client. 70+ members in the IEEE chapter I lead.")


# -------------------------------------------------------------------------------- footer
def footer():
    H = 270
    body = [f'<rect width="{W}" height="{H}" fill="{INDIGO}"/>']
    t, _ = text_paths("AI ENGINEER", 48, 54, 15, WHITE, wdth=100, wght=600, track=0.12)
    body.append(f'<g opacity=".7">{t}</g>')
    _, w1, _ = shape("UNIANDES IN JANUARY 2027", 150, 800, 100)
    size = (W - 96) / w1 * 100
    l1, _ = text_paths("STARTING A MASTER’S AT", 48, 84 + size * 0.95, size, WHITE, wdth=150, wght=800, cls="rise", delay0=0.1, step=0.03)
    l2, _ = text_paths("UNIANDES IN JANUARY 2027", 48, 84 + size * 1.85, size, WHITE, wdth=150, wght=800, cls="rise", delay0=0.3, step=0.03)
    body.append(f'<clipPath id="f1"><rect x="0" y="{84 + size * 0.95 - size * 0.8}" width="{W}" height="{size * 0.84}"/></clipPath>'
                f'<clipPath id="f2"><rect x="0" y="{84 + size * 1.85 - size * 0.8}" width="{W}" height="{size * 0.84}"/></clipPath>'
                f'<g clip-path="url(#f1)">{l1}</g><g clip-path="url(#f2)">{l2}</g>')
    css = (f".rise{{animation:rise .9s cubic-bezier(.2,.7,.1,1) both}}@keyframes rise{{from{{transform:translateY({size:.0f}px)}}to{{transform:none}}}}")
    return svg(H, "".join(body), css, "AI Engineer. Starting a master’s at Uniandes in January 2027.")


for name, fn in [("proof", proof), ("footer", footer)]:
    data = fn()
    (OUT / f"{name}.svg").write_text(data, encoding="utf-8")
    print(name, len(data) // 1024, "KB")
