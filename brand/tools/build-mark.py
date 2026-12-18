#!/usr/bin/env python3
"""Build the Amarelo Performativo mark from the Space Grotesk variable font."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

OUT = pathlib.Path(__file__).resolve().parent.parent
Y = "#FFD60A"; INK = "#18181B"; PAPER = "#FAFAFA"; PAPER_B = "#D4D4D8"
font = instantiateVariableFont(TTFont(OUT / "fonts" / "space-grotesk.woff2"), {"wght": 700})
GS = font.getGlyphSet(); CMAP = font.getBestCmap(); UPM = font["head"].unitsPerEm


def glyph(ch):
    name = CMAP[ord(ch)]
    sp = SVGPathPen(GS); GS[name].draw(sp)
    bp = BoundsPen(GS); GS[name].draw(bp)
    return sp.getCommands(), bp.bounds, GS[name].width


def placed(ch, x, top, height, fill):
    """One glyph scaled to a height, its box's left at x and its top at top."""
    d, (x0, y0, x1, y1), _ = glyph(ch)
    s = height / (y1 - y0)
    return (f'<path fill="{fill}" transform="translate({x - x0 * s:.2f} {top + y1 * s:.2f}) scale({s:.5f} {-s:.5f})" d="{d}"/>',
            (x1 - x0) * s)


def mark(side, qh, gap, lift, marks, square, quotes, cx=256, cy=256):
    """Quotation marks around a square, centred on (cx, cy). Returns the svg and its width."""
    wl = placed(marks[0], 0, 0, qh, quotes)[1]
    wr = placed(marks[1], 0, 0, qh, quotes)[1]
    w = wl + gap + side + gap + wr
    h = side + lift
    x = cx - w / 2; top = cy - h / 2
    out = placed(marks[0], x, top, qh, quotes)[0]
    out += f'<rect x="{x + wl + gap:.2f}" y="{top + lift:.2f}" width="{side}" height="{side}" rx="{side * 0.1:.1f}" fill="{square}"/>'
    out += placed(marks[1], x + wl + gap + side + gap, top, qh, quotes)[0]
    return out, w, h


def text(s, x, baseline, size, fill, tracking=-0.02):
    k = size / UPM; pen = x; out = ""
    for ch in s:
        d, _, adv = glyph(ch)
        out += f'<path fill="{fill}" transform="translate({pen:.2f} {baseline:.2f}) scale({k:.5f} {-k:.5f})" d="{d}"/>'
        pen += (adv + tracking * UPM) * k
    return out, pen - x


def svg(w, h, body, label="Amarelo Performativo"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-label="{label}">\n  {body}\n</svg>\n')


def tile(bg, body, border=None):
    b = f'<rect x=".5" y=".5" width="511" height="511" rx="96" fill="none" stroke="{border}"/>' if border else ""
    return svg(512, 512, f'<rect width="512" height="512" rx="96" fill="{bg}"/>{body}{b}')


FULL = dict(side=140, qh=104, gap=14, lift=24, marks="“”")
SMALL = dict(side=210, qh=150, gap=18, lift=36, marks="‘’")
(OUT / "mark.svg").write_text(tile(INK, mark(**FULL, square=Y, quotes=Y)[0]))
(OUT / "mark-light.svg").write_text(tile(PAPER, mark(**FULL, square=Y, quotes=INK)[0], PAPER_B))
(OUT / "mark-small.svg").write_text(tile(INK, mark(**SMALL, square=Y, quotes=Y)[0]))
body, w, h = mark(**FULL, square="currentColor", quotes="currentColor", cx=0, cy=0)
(OUT / "mark-mono.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-w / 2:.1f} {-h / 2:.1f} {w:.1f} {h:.1f}" role="img" '
    f'aria-label="Amarelo Performativo">\n  {body}\n</svg>\n')
for name, ink in (("dark", "#F4F4F5"), ("light", INK)):
    m, mw, mh = mark(side=60, qh=45, gap=6, lift=10, marks="“”", square=Y, quotes=ink, cx=0, cy=0)
    t, tw = text("Amarelo Performativo", mw / 2 + 22, mh / 2, 56, ink)
    pad = 8
    (OUT / f"lockup-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-mw / 2 - pad:.1f} {-mh / 2 - pad:.1f} {mw + 22 + tw + 2 * pad:.1f} {mh + 2 * pad:.1f}" '
        f'role="img" aria-label="Amarelo Performativo">\n  {m}{t}\n</svg>\n')
