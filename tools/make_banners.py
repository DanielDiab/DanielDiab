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
    """Path in font units using only M/L/Q/C/Z, so two weights of a glyph stay morphable."""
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
               cls=None, delay0=0.0, step=0.0, breathe=None):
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
        anim = ""
        if breathe and not STATIC:
            d2 = glyph_d(inst(wdth, breathe), g)
            same = [c for c in d if c.isalpha()] == [c for c in d2 if c.isalpha()]
            if same:
                anim = (f'<animate attributeName="d" dur="5s" begin="{1.6 + i * 0.18:.2f}s" '
                        f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
                        f'keySplines=".45 0 .55 1;.45 0 .55 1" values="{d};{d2};{d}"/>')
        path = f'<path {tr} d="{d}">{anim}</path>' if anim else f'<path {tr} d="{d}"/>'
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


# ------------------------------------------------------------------------------- header
def header():
    H = 440
    body = [f'<rect width="{W}" height="{H}" fill="{INDIGO}"/>']
    small = dict(size=15, wdth=100, wght=600, track=0.12)
    t, _ = text_paths("DANIELDIAB.GITHUB.IO", 48, 62, fill=WHITE, cls="fade", delay0=0.1, **small)
    body.append(f'<g opacity=".7">{t}</g>')
    t, _ = text_paths("BOGOTÁ, COLOMBIA", W - 48, 62, fill=WHITE, anchor="end", cls="fade", delay0=0.1, **small)
    body.append(f'<g opacity=".7">{t}</g>')

    # The name: fits the width, each letter rises out of a mask, then a slow weight wave.
    _, w1, _ = shape("DANIEL DIAB", 150, 800, 100, -0.01)
    size = (W - 96) / w1 * 100
    base = 255
    name, _ = text_paths("DANIEL DIAB", 48, base, size, WHITE, wdth=150, wght=800, track=-0.01,
                         cls="rise", delay0=0.25, step=0.06, breathe=520)
    body.append(f'<clipPath id="nm"><rect x="0" y="{base - size * 0.82}" width="{W}" height="{size * 0.86}"/></clipPath>'
                f'<g clip-path="url(#nm)">{name}</g>')

    # "AI ENGINEER" and a rotating gold ending, like the portfolio's hero sentence.
    lead_size, lh = 34, 52
    lead, lw = text_paths("AI ENGINEER:", 48, 345, lead_size, WHITE, wdth=125, wght=700, cls="fade", delay0=1.0)
    body.append(lead)
    words = ["AGENTS", "RAG", "EVALUATION", "GUARDRAILS", "MCP SERVERS", "FULL-STACK"]
    if STATIC:
        words = words[:1]
    stack = []
    for k, wd in enumerate(words + words[:1]):
        p, _ = text_paths(wd, 48 + lw + 18, 345 + k * lh, lead_size, GOLD, wdth=125, wght=800)
        stack.append(p)
    body.append(f'<clipPath id="wd"><rect x="{48 + lw + 10}" y="{345 - lead_size - 4}" width="700" height="{lead_size + 14}"/></clipPath>'
                f'<g clip-path="url(#wd)"><g class="roll">{"".join(stack)}</g></g>')

    n, period = len(words), 2.6
    frames = []
    for k in range(n):
        a, b = k / n * 100, (k + 1) / n * 100
        frames.append(f"{a:.2f}%,{b - 100 / n * 0.18:.2f}%{{transform:translateY({-k * lh}px)}}")
    frames.append(f"100%{{transform:translateY({-n * lh}px)}}")
    t, _ = text_paths("BUILDING AGENTS YOU CAN AUDIT", W - 48, 345, 15, WHITE, wdth=100, wght=600,
                      track=0.12, anchor="end", cls="fade", delay0=1.2)
    body.append(f'<g opacity=".7">{t}</g>')

    # Gold progress bar that fills once per word, as the portfolio header does per chapter.
    body.append(f'<rect class="bar" x="0" y="{H - 10}" width="{W}" height="10" fill="{GOLD}"/>')
    css = (
        ".rise{animation:rise .9s cubic-bezier(.2,.7,.1,1) both}"
        f"@keyframes rise{{from{{transform:translateY({size:.0f}px)}}to{{transform:none}}}}"
        ".fade{animation:fade .8s ease both}@keyframes fade{from{opacity:0}to{opacity:1}}"
        f".roll{{animation:roll {n * period}s cubic-bezier(.7,0,.2,1) 1.4s infinite}}"
        f"@keyframes roll{{{''.join(frames)}}}"
        f".bar{{transform-origin:0 0;animation:bar {period}s linear 1.4s infinite}}"
        "@keyframes bar{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    )
    if STATIC:
        body[-1] = f'<rect x="0" y="{H - 10}" width="{W * 0.6}" height="10" fill="{GOLD}"/>'
    return svg(H, "".join(body), css, "Daniel Diab. AI engineer: agents, RAG, evaluation, guardrails, MCP servers, full-stack.")


# ------------------------------------------------------------------------------ marquee
def marquee():
    H = 150
    rows = [
        ("LANGGRAPH · MCP · RAG · EVALS · GUARDRAILS · CLAUDE API · OLLAMA · SWIFT · ", -1, 38),
        ("PYTHON · TYPESCRIPT · NEXT.JS · REACT · OKLCH · TOUCHDESIGNER · PYGAME · AWS · ", 1, 46),
    ]
    body = [f'<rect width="{W}" height="{H}" fill="{GOLD}"/>']
    css = ""
    for r, (txt, direction, dur) in enumerate(rows):
        _, cw, _ = shape(txt, 150, 800, 44)
        reps = int(W // cw) + 2
        base = 62 + r * 62
        copies = "".join(text_paths(txt, i * cw, base, 44, INK, wdth=150, wght=800)[0] for i in range(reps))
        start = 0 if direction < 0 else -cw
        body.append(f'<g class="m{r}" transform="translate({start:.1f} 0)"><g>{copies}</g></g>')
        if direction < 0:
            css += f".m{r}>g{{animation:m{r} {dur}s linear infinite}}@keyframes m{r}{{to{{transform:translateX({-cw:.1f}px)}}}}"
        else:
            css += f".m{r}>g{{animation:m{r} {dur}s linear infinite}}@keyframes m{r}{{to{{transform:translateX({cw:.1f}px)}}}}"
    return svg(H, "".join(body), css, "Skills: LangGraph, MCP, RAG, evals, guardrails, Claude API, Ollama, Swift, Python, TypeScript, Next.js, React, OKLCH, TouchDesigner, pygame, AWS.")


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
    H = 320
    body = [f'<rect width="{W}" height="{H}" fill="{INDIGO}"/>']
    t, _ = text_paths("CONTACT", 48, 54, 15, WHITE, wdth=100, wght=600, track=0.12)
    body.append(f'<g opacity=".7">{t}</g>')
    _, w1, _ = shape("OPEN TO AI/ML AND", 150, 800, 100)
    size = (W - 96) / w1 * 100 * 0.8
    l1, _ = text_paths("OPEN TO AI/ML AND", 48, 84 + size * 0.95, size, WHITE, wdth=150, wght=800, cls="rise", delay0=0.1, step=0.03)
    l2, _ = text_paths("FULL-STACK ROLES", 48, 84 + size * 1.85, size, WHITE, wdth=150, wght=800, cls="rise", delay0=0.3, step=0.03)
    body.append(f'<clipPath id="f1"><rect x="0" y="{84 + size * 0.95 - size * 0.8}" width="{W}" height="{size * 0.84}"/></clipPath>'
                f'<clipPath id="f2"><rect x="0" y="{84 + size * 1.85 - size * 0.8}" width="{W}" height="{size * 0.84}"/></clipPath>'
                f'<g clip-path="url(#f1)">{l1}</g><g clip-path="url(#f2)">{l2}</g>')
    y = H - 44
    body.append(f'<circle class="pulse" cx="58" cy="{y - 8}" r="9" fill="{GOLD}"/>')
    t, _ = text_paths("FROM DECEMBER 2026", 80, y, 22, GOLD, wdth=125, wght=800)
    body.append(t)
    css = (f".rise{{animation:rise .9s cubic-bezier(.2,.7,.1,1) both}}@keyframes rise{{from{{transform:translateY({size:.0f}px)}}to{{transform:none}}}}"
           ".pulse{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-in-out infinite}"
           "@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.6)}}")
    return svg(H, "".join(body), css, "Open to AI/ML and full-stack roles from December 2026.")


for name, fn in [("header", header), ("marquee", marquee), ("proof", proof), ("footer", footer)]:
    data = fn()
    (OUT / f"{name}.svg").write_text(data, encoding="utf-8")
    print(name, len(data) // 1024, "KB")
