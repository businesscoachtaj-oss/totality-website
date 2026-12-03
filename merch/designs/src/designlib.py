# merch/designs/src/designlib.py: Totality
# ADDED (3 Dec 2026): helpers for Totality's own tee artwork. Every design is plain SVG drawn in
# code (no stock art), with lettering turned into outlines from open licence fonts (SIL OFL /
# Apache, fine for printed products), so the files print the same anywhere.
# Canvas: 1200 x 1600 units (3:4). Print files are rendered at 3600 x 4800 px, transparent.
import math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_DIR = os.path.expanduser('~/.fonts')
_fonts = {}

def font(name):
    if name not in _fonts:
        f = TTFont(os.path.join(FONT_DIR, f'{name}.ttf'))
        _fonts[name] = (f, f.getGlyphSet(), f['cmap'].getBestCmap(), f['head'].unitsPerEm, f['hmtx'])
    return _fonts[name]

def _glyph(fname, ch):
    f, gs, cmap, upm, hmtx = font(fname)
    g = cmap.get(ord(ch)) or cmap.get(ord(ch.upper())) or '.notdef'
    return g, hmtx[g][0], gs, upm

def text_width(fname, s, size, tracking=0):
    w = 0
    for ch in s:
        g, adv, gs, upm = _glyph(fname, ch)
        w += adv * size / upm + tracking
    return w - (tracking if s else 0)

def glyph_d(fname, ch, size, x, y, rot=0, sx=1.0):
    """Path for one glyph with its baseline left at (x, y), rotated by rot degrees about that point."""
    g, adv, gs, upm = _glyph(fname, ch)
    k = size / upm
    a = math.radians(rot)
    c, s = math.cos(a), math.sin(a)
    # glyph space (y up) -> scale -> flip y -> rotate -> translate
    t = (k * sx * c, k * sx * s, k * s, -k * c, x, y)
    pen = SVGPathPen(gs)
    gs[g].draw(TransformPen(pen, t))
    return pen.getCommands()

def text_d(fname, s, size, x, y, anchor='middle', tracking=0, sx=1.0):
    w = text_width(fname, s, size, tracking) * sx
    cx = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    out = []
    for ch in s:
        g, adv, gs, upm = _glyph(fname, ch)
        out.append(glyph_d(fname, ch, size, cx, y, 0, sx))
        cx += (adv * size / upm + tracking) * sx
    return ' '.join(out)

def arc_text_d(fname, s, size, cx, cy, r, centre=-90, tracking=0, bottom=False):
    """Text along a circle. Top arc reads left to right clockwise; bottom arc reads left to right
    counter-clockwise with letters upright."""
    w = text_width(fname, s, size, tracking)
    span = w / r  # radians
    out = []
    if not bottom:
        a = math.radians(centre) - span / 2
        for ch in s:
            g, adv, gs, upm = _glyph(fname, ch)
            cw = adv * size / upm
            mid = a + (cw / 2) / r
            px, py = cx + r * math.cos(mid), cy + r * math.sin(mid)
            rot = math.degrees(mid) + 90
            # move from glyph centre back to its left baseline point
            bx = px - (cw / 2) * math.cos(math.radians(rot))
            by = py - (cw / 2) * math.sin(math.radians(rot))
            out.append(glyph_d(fname, ch, size, bx, by, rot))
            a += (cw + tracking) / r
    else:
        a = math.radians(centre) + span / 2
        for ch in s:
            g, adv, gs, upm = _glyph(fname, ch)
            cw = adv * size / upm
            mid = a - (cw / 2) / r
            px, py = cx + r * math.cos(mid), cy + r * math.sin(mid)
            rot = math.degrees(mid) - 90
            bx = px - (cw / 2) * math.cos(math.radians(rot))
            by = py - (cw / 2) * math.sin(math.radians(rot))
            out.append(glyph_d(fname, ch, size, bx, by, rot))
            a -= (cw + tracking) / r
    return ' '.join(out)

def lettering(d, fill, outline=None, ow=0, shadow=None, sdx=0, sdy=0, extra=''):
    """Filled lettering with an optional outline and a hard offset shadow (screen print look)."""
    parts = []
    if shadow:
        parts.append(f'<path d="{d}" transform="translate({sdx},{sdy})" fill="{shadow}"' + (f' stroke="{shadow}" stroke-width="{ow}" stroke-linejoin="round"' if ow else '') + '/>')
    if outline:
        parts.append(f'<path d="{d}" fill="{outline}" stroke="{outline}" stroke-width="{ow}" stroke-linejoin="round"/>')
    parts.append(f'<path d="{d}" fill="{fill}" {extra}/>')
    return '\n'.join(parts)

def halftone(id_, colour, spacing=14, r=3.2, angle=45):
    return (f'<pattern id="{id_}" width="{spacing}" height="{spacing}" patternUnits="userSpaceOnUse" patternTransform="rotate({angle})">'
            f'<circle cx="{spacing/2}" cy="{spacing/2}" r="{r}" fill="{colour}"/></pattern>')

def star(cx, cy, r, points=5, inner=0.45, rot=-90):
    pts = []
    for i in range(points * 2):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / points)
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return 'M' + ' L'.join(pts) + ' Z'

def svg(body, defs='', w=1200, h=1600):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs>{defs}</defs>{body}</svg>')
