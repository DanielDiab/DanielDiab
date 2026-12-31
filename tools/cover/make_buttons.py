"""Draws the profile's link buttons as SVG, with the letters as outlines so they need no font.
Needs: pip install fonttools brotli, and TikTok Sans (OFL) as font.woff2 next to this file:
https://cdn.jsdelivr.net/npm/@fontsource-variable/tiktok-sans@5.3.0/files/tiktok-sans-latin-standard-normal.woff2"""
import pathlib
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = pathlib.Path(__file__).parent
GOLD, CREAM, NAVY, INK = "#cda247", "#f1e7d6", "#2d4351", "#1b1b1b"

def load(wght, wdth):
    f = TTFont(HERE / "font.woff2")
    axes = {a.axisTag: a.defaultValue for a in f["fvar"].axes}
    axes.update(wght=wght, wdth=wdth)
    return instantiateVariableFont(f, axes)

def text(font, s, size, x, y):
    glyphs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    d = ""
    for c in s:
        g = glyphs[cmap[ord(c)]]
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d += pen.getCommands()
        x += g.width * k
    return d, x

wide, = [load(800, 135)]

def big(name, label, bg, fg, pad):
    """One of four tiles in a row; the gap between tiles is inside the drawing, so nothing else has to line up."""
    size = 44
    _, end = text(wide, label, size, 0, 0)
    left, right = pad
    d, _ = text(wide, label, size, left + 24, 108)
    ax = 320 - right - 24
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 146" role="img" aria-label="{label}">'
           f'<rect x="{left}" y="10" width="{320 - left - right}" height="126" fill="{bg}"/><path fill="{fg}" d="{d}"/>'
           f'<path d="M{ax - 24} 58 L{ax} 34 M{ax - 20} 34 H{ax} V54" fill="none" stroke="{fg}" stroke-width="6"/></svg>')
    assert left + 24 + end < 320 - right - 10, (label, end)
    (HERE.parent.parent / "assets" / f"btn-{name}.svg").write_text(svg)

def small(name, label, bg, fg):
    d, end = text(wide, label, 25, 20, 41)
    w = round(end + 20)
    (HERE.parent.parent / "assets" / f"btn-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 64" width="{w * 5 // 8}" height="40" role="img" aria-label="{label}">'
        f'<rect width="{w}" height="64" fill="{bg}"/><path fill="{fg}" d="{d}"/></svg>')

big("portfolio", "Portfolio", GOLD, INK, (0, 9))
big("resume", "Résumé", CREAM, INK, (3, 6))
big("linkedin", "LinkedIn", NAVY, CREAM, (6, 3))
big("contact", "Contact", NAVY, CREAM, (9, 0))
small("case", "Case study", GOLD, INK)
small("code", "Code", NAVY, CREAM)
small("live", "Live", NAVY, CREAM)
