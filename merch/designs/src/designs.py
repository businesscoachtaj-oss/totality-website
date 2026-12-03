# merch/designs/src/designs.py: Totality
# ADDED (3 Dec 2026, Taj: "make me heaps of designs ... cool and wacky ... Totality related"):
# Totality's own tee artwork, drawn in code. Run render.py to make the print files and previews.
# Each design returns (svg, tee) where tee is the tee colour it is drawn for.
import math, random
from designlib import arc_text_d, halftone, lettering, star, svg, text_d, text_width

OR = '#ED8008'; CREAM = '#F6E7C8'; INK = '#141014'; PINK = '#F27BA8'; MINT = '#6FE3C1'
LAV = '#B79CF2'; YEL = '#FFC93C'; TEAL = '#2A9D8F'; RED = '#E5484D'; SKY = '#5BC0EB'; GOLD = '#E9B949'

def ring(cx, cy, r, w, colour):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{colour}" stroke-width="{w}"/>'

# ── 1. Rest Day Club ─────────────────────────────────────────────────────────
def rest_day_club():
    cx, cy, r = 600, 930, 400
    stripes = [(YEL, 0), ('#FFA62B', 0), (OR, 0), (PINK, 0), ('#B83B5E', 0)]
    band, body = 70, []
    defs = f'<clipPath id="sun"><path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy} Z"/></clipPath>'
    y = cy - r
    gaps = [0, 10, 16, 22, 28]
    for i, (c, _) in enumerate(stripes):
        h = band if i < 4 else cy - y
        body.append(f'<rect x="{cx-r}" y="{y}" width="{2*r}" height="{h}" fill="{c}" clip-path="url(#sun)"/>')
        y += h + gaps[min(i + 1, 4)]
    # The foam roller, asleep
    rx0, ry0, rw, rh = 300, 860, 600, 150
    body.append(f'<rect x="{rx0}" y="{ry0}" width="{rw}" height="{rh}" rx="75" fill="{TEAL}" stroke="{INK}" stroke-width="12"/>')
    for i in range(1, 8):
        x = rx0 + i * rw / 8
        body.append(f'<rect x="{x-9}" y="{ry0+18}" width="18" height="{rh-36}" rx="9" fill="#1F7A70"/>')
    body.append(f'<ellipse cx="{rx0+rw-75}" cy="{ry0+rh/2}" rx="38" ry="62" fill="#5CC3B6" stroke="{INK}" stroke-width="10"/>')
    for ex in (520, 660):
        body.append(f'<path d="M{ex-34},{ry0+70} Q{ex},{ry0+100} {ex+34},{ry0+70}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
    body.append(f'<ellipse cx="470" cy="{ry0+110}" rx="24" ry="13" fill="{PINK}"/><ellipse cx="710" cy="{ry0+110}" rx="24" ry="13" fill="{PINK}"/>')
    body.append(f'<path d="M570,{ry0+118} Q590,{ry0+132} 610,{ry0+118}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    for i, (zx, zy, zs) in enumerate([(905, 840, 80), (975, 760, 105), (1060, 660, 135)]):
        body.append(f'<path d="{text_d("TitanOne-Regular", "Z", zs, zx, zy)}" fill="{CREAM}" transform="rotate(-12 {zx} {zy})"/>')
    body.append(lettering(text_d('Shrikhand-Regular', 'Rest Day', 220, 600, 470), CREAM, INK, 18, OR, 10, 12))
    body.append(lettering(text_d('Shrikhand-Regular', 'Club', 250, 600, 1250), CREAM, INK, 18, OR, 10, 12))
    body.append(f'<path d="{star(330, 1350, 22)}" fill="{OR}"/><path d="{star(870, 1350, 22)}" fill="{OR}"/>')
    body.append(f'<path d="{text_d("Righteous-Regular", "MEMBERS ONLY", 58, 600, 1371, tracking=8)}" fill="{CREAM}"/>')
    return svg('\n'.join(body), defs), 'black'

# ── 2. Swing Gang ────────────────────────────────────────────────────────────
def kettlebell(cx, cy, s, colour, dark, face, tilt=0):
    o = []
    o.append(f'<g transform="rotate({tilt} {cx} {cy})">')
    o.append(f'<path d="M{cx-58*s},{cy-60*s} C{cx-70*s},{cy-205*s} {cx+70*s},{cy-205*s} {cx+58*s},{cy-60*s}" fill="none" stroke="{INK}" stroke-width="{48*s}" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx-58*s},{cy-60*s} C{cx-70*s},{cy-205*s} {cx+70*s},{cy-205*s} {cx+58*s},{cy-60*s}" fill="none" stroke="{dark}" stroke-width="{30*s}" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx-95*s},{cy+70*s} A{110*s},{110*s} 0 1 1 {cx+95*s},{cy+70*s} L{cx+70*s},{cy+100*s} L{cx-70*s},{cy+100*s} Z" fill="{colour}" stroke="{INK}" stroke-width="{12*s}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{cx-60*s},{cy-50*s} Q{cx-80*s},{cy} {cx-62*s},{cy+40*s}" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="{12*s}" stroke-linecap="round"/>')
    ey = cy + 5 * s
    for ex in (cx - 38 * s, cx + 38 * s):
        if face == 'wink' and ex > cx:
            o.append(f'<path d="M{ex-16*s},{ey} Q{ex},{ey-14*s} {ex+16*s},{ey}" fill="none" stroke="{INK}" stroke-width="{8*s}" stroke-linecap="round"/>')
        elif face == 'sleepy':
            o.append(f'<path d="M{ex-16*s},{ey-4*s} Q{ex},{ey+10*s} {ex+16*s},{ey-4*s}" fill="none" stroke="{INK}" stroke-width="{8*s}" stroke-linecap="round"/>')
        else:
            o.append(f'<ellipse cx="{ex}" cy="{ey}" rx="{15*s}" ry="{19*s}" fill="{INK}"/><circle cx="{ex+5*s}" cy="{ey-7*s}" r="{6*s}" fill="#FFFFFF"/>')
    if face == 'determined':
        o.append(f'<path d="M{cx-60*s},{ey-32*s} L{cx-20*s},{ey-20*s} M{cx+60*s},{ey-32*s} L{cx+20*s},{ey-20*s}" stroke="{INK}" stroke-width="{9*s}" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{cx-66*s}" cy="{ey+28*s}" rx="{16*s}" ry="{9*s}" fill="{PINK}" opacity="0.9"/><ellipse cx="{cx+66*s}" cy="{ey+28*s}" rx="{16*s}" ry="{9*s}" fill="{PINK}" opacity="0.9"/>')
    if face == 'shout':
        o.append(f'<ellipse cx="{cx}" cy="{ey+38*s}" rx="{14*s}" ry="{18*s}" fill="{INK}"/>')
    else:
        o.append(f'<path d="M{cx-14*s},{ey+30*s} Q{cx},{ey+44*s} {cx+14*s},{ey+30*s}" fill="none" stroke="{INK}" stroke-width="{8*s}" stroke-linecap="round"/>')
    if face == 'sweat':
        o.append(f'<path d="M{cx+92*s},{cy-40*s} q{14*s},{24*s} 0,{34*s} q{-14*s},{-10*s} 0,{-34*s} Z" fill="{SKY}" stroke="{INK}" stroke-width="{5*s}"/>')
    o.append('</g>')
    return '\n'.join(o)

def sparkle(cx, cy, r, colour):
    return f'<path d="M{cx},{cy-r} Q{cx+r*0.18},{cy-r*0.18} {cx+r},{cy} Q{cx+r*0.18},{cy+r*0.18} {cx},{cy+r} Q{cx-r*0.18},{cy+r*0.18} {cx-r},{cy} Q{cx-r*0.18},{cy-r*0.18} {cx},{cy-r} Z" fill="{colour}"/>'

def swing_gang():
    b = []
    b.append(lettering(text_d('TitanOne-Regular', 'SWING', 200, 600, 330), CREAM, INK, 22, PINK, 10, 12))
    b.append(lettering(text_d('TitanOne-Regular', 'GANG', 230, 600, 560), CREAM, INK, 22, PINK, 10, 12))
    b.append(kettlebell(340, 860, 1.05, PINK, '#C85A86', 'happy', -10))
    b.append(kettlebell(600, 820, 1.2, OR, '#B85F00', 'determined', 0))
    b.append(kettlebell(860, 860, 1.05, MINT, '#3BAE8C', 'wink', 10))
    b.append(kettlebell(460, 1180, 1.0, LAV, '#8A6CCB', 'sweat', -6))
    b.append(kettlebell(740, 1180, 1.0, YEL, '#D19A12', 'shout', 6))
    for x, y, r, c in [(170, 640, 34, YEL), (1040, 660, 28, PINK), (150, 1150, 26, MINT), (1060, 1120, 36, LAV), (600, 1420, 30, OR), (300, 1430, 18, CREAM), (900, 1440, 20, CREAM)]:
        b.append(sparkle(x, y, r, c))
    b.append(f'<path d="{text_d("Righteous-Regular", "TOTALITY", 46, 600, 1500, tracking=14)}" fill="{CREAM}"/>')
    return svg('\n'.join(b)), 'black'

# ── 3. Player 1 has entered the gym (pixel art) ──────────────────────────────
LIFTER = [
    "PP..............PP",
    "PPBBBBBBBBBBBBBBPP",
    "PP..S........S..PP",
    "....S........S....",
    "....S..HHHH..S....",
    "....S.HHHHHH.S....",
    "....S.SSSSSS.S....",
    "....S.SESSES.S....",
    "....S.SSSSSS.S....",
    "....S..SMMS..S....",
    "....SSTTTTTTSS....",
    ".....STTTTTTS.....",
    "......TTTTTT......",
    "......TTTTTT......",
    "......LLLLLL......",
    "......LL..LL......",
    "......SS..SS......",
    "......SS..SS......",
    ".....KKK..KKK.....",
]
PIX = {'P': OR, 'B': '#C9CED6', 'S': '#F2C29B', 'H': '#3B2A20', 'E': INK, 'M': '#B5483A', 'T': SKY, 'L': '#2B3A67', 'K': '#FFFFFF'}

def pixels(grid, x0, y0, px, pal):
    out = []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch in pal:
                out.append(f'<rect x="{x0+c*px}" y="{y0+r*px}" width="{px+0.5}" height="{px+0.5}" fill="{pal[ch]}"/>')
    return '\n'.join(out)

def donut_grid(n=18):
    g = []
    rnd = random.Random(7)
    for y in range(n):
        row = ''
        for x in range(n):
            dx, dy = x - (n - 1) / 2, y - (n - 1) / 2
            d = math.hypot(dx, dy)
            if d > n / 2 - 0.3 or d < 2.6: row += '.'
            elif dy < 2.2 and d > 3.4 and d < n / 2 - 1.2: row += ('s' if rnd.random() < 0.12 else 'i')
            else: row += 'd'
        g.append(row)
    # angry eyes and brows on the icing
    g = [list(r) for r in g]
    for ex in (4, 13):
        g[6][ex] = 'e'; g[6][ex + (1 if ex < 9 else -1)] = 'e'; g[7][ex] = 'e'
        g[4][ex - (1 if ex < 9 else -1)] = 'e'; g[5][ex] = 'e'
    for x in range(7, 11): g[12][x] = 'e'
    return [''.join(r) for r in g]

def player_one():
    b = []
    px = 10
    # HUD
    b.append(f'<path d="{text_d("PressStart2P-Regular", "P1", 34, 150, 250, anchor="start")}" fill="{CREAM}"/>')
    b.append(f'<rect x="230" y="215" width="300" height="38" fill="none" stroke="{CREAM}" stroke-width="6"/><rect x="238" y="223" width="284" height="22" fill="{MINT}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "BOSS", 34, 600, 250, anchor="start")}" fill="{CREAM}"/>')
    b.append(f'<rect x="750" y="215" width="300" height="38" fill="none" stroke="{CREAM}" stroke-width="6"/><rect x="758" y="223" width="90" height="22" fill="{RED}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "PR 180KG", 30, 150, 330, anchor="start")}" fill="{YEL}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "STAGE: LEG DAY", 30, 1050, 330, anchor="end")}" fill="{YEL}"/>')
    # Arena floor
    for i in range(0, 10):
        b.append(f'<rect x="{150+i*92}" y="910" width="80" height="14" fill="{LAV}"/>')
    b.append(pixels(LIFTER, 210, 910 - len(LIFTER) * 26, 26, PIX))
    dg = donut_grid()
    b.append(pixels(dg, 720, 910 - len(dg) * 22, 22, {'d': '#D8A05A', 'i': PINK, 's': YEL, 'e': INK}))
    b.append(f'<path d="{text_d("PressStart2P-Regular", "VS", 50, 632, 720)}" fill="{OR}"/>')
    # Title
    b.append(lettering(text_d('PressStart2P-Regular', 'PLAYER 1', 112, 600, 1120), OR, None, 0, '#7A2E00', 10, 10))
    b.append(f'<path d="{text_d("PressStart2P-Regular", "HAS ENTERED", 62, 600, 1240)}" fill="{CREAM}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "THE GYM", 62, 600, 1330)}" fill="{CREAM}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "PRESS START", 34, 600, 1450)}" fill="{MINT}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "TOTALITY ARCADE", 22, 600, 1510)}" fill="{LAV}"/>')
    return svg('\n'.join(b)), 'black'

# ── 4. Totality Athletic Dept (varsity) ──────────────────────────────────────
def dumbbell(cx, cy, w, h, colour, outline, plates=3):
    o = []
    bar_h = h * 0.18
    o.append(f'<rect x="{cx-w/2}" y="{cy-bar_h/2}" width="{w}" height="{bar_h}" rx="{bar_h/2}" fill="{colour}" stroke="{outline}" stroke-width="8"/>')
    for side in (-1, 1):
        for i in range(plates):
            pw = h * 0.16
            ph = h * (1 - i * 0.16)
            x = cx + side * (w * 0.32 + i * (pw + 6)) - (pw if side < 0 else 0) * 0 - pw / 2
            o.append(f'<rect x="{x}" y="{cy-ph/2}" width="{pw}" height="{ph}" rx="{pw*0.35}" fill="{colour}" stroke="{outline}" stroke-width="8"/>')
    return '\n'.join(o)

def athletic_dept():
    b = []
    cx, cy = 600, 860
    d = arc_text_d('AlfaSlabOne-Regular', 'TOTALITY', 190, cx, cy, 400, tracking=10)
    b.append(lettering(d, CREAM, OR, 26, INK, 0, 0))
    # Kettlebell emblem
    s = 1.9
    b.append(f'<path d="M{cx-58*s},{cy-40*s} C{cx-70*s},{cy-185*s} {cx+70*s},{cy-185*s} {cx+58*s},{cy-40*s}" fill="none" stroke="{OR}" stroke-width="{30*s}" stroke-linecap="round"/>')
    b.append(f'<path d="M{cx-95*s},{cy+90*s} A{110*s},{110*s} 0 1 1 {cx+95*s},{cy+90*s} L{cx+70*s},{cy+120*s} L{cx-70*s},{cy+120*s} Z" fill="{OR}"/>')
    b.append(f'<path d="{text_d("AlfaSlabOne-Regular", "T", 210, cx, cy+105)}" fill="{INK}"/>')
    b.append(f'<path d="{text_d("AlfaSlabOne-Regular", "EST.", 64, cx-300, cy+60)}" fill="{CREAM}"/>')
    b.append(f'<path d="{text_d("AlfaSlabOne-Regular", "2026", 64, cx+300, cy+60)}" fill="{CREAM}"/>')
    b.append(lettering(text_d('AlfaSlabOne-Regular', 'ATHLETIC DEPT.', 112, 600, 1270, tracking=4), CREAM, OR, 18, INK, 0, 0))
    b.append(f'<rect x="250" y="1320" width="700" height="10" fill="{OR}"/>')
    b.append(f'<path d="{text_d("AlfaSlabOne-Regular", "STRENGTH AND CONDITIONING", 44, 600, 1395, tracking=6)}" fill="{CREAM}"/>')
    return svg('\n'.join(b)), 'black'

# ── 5. Tarot: The Kettlebell ─────────────────────────────────────────────────
def tarot():
    b = []
    x0, y0, w, h = 210, 130, 780, 1340
    cx = x0 + w / 2
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="34" fill="#13232F" stroke="{GOLD}" stroke-width="14"/>')
    b.append(f'<rect x="{x0+28}" y="{y0+28}" width="{w-56}" height="{h-56}" rx="22" fill="none" stroke="{GOLD}" stroke-width="5"/>')
    b.append(f'<path d="{text_d("CinzelDecorative-Bold", "XVI", 86, cx, y0+140)}" fill="{GOLD}"/>')
    # Rays
    acx, acy = cx, 760
    for i in range(24):
        a = math.radians(i * 15)
        a2 = math.radians(i * 15 + 6)
        r1, r2 = 150, 330 if i % 2 == 0 else 260
        b.append(f'<path d="M{acx+r1*math.cos(a):.1f},{acy+r1*math.sin(a):.1f} L{acx+r2*math.cos((a+a2)/2):.1f},{acy+r2*math.sin((a+a2)/2):.1f} L{acx+r1*math.cos(a2):.1f},{acy+r1*math.sin(a2):.1f} Z" fill="{OR if i%2==0 else GOLD}"/>')
    b.append(ring(acx, acy, 360, 4, GOLD))
    # Kettlebell with an eye
    s = 1.45
    b.append(f'<path d="M{acx-58*s},{acy-50*s} C{acx-70*s},{acy-200*s} {acx+70*s},{acy-200*s} {acx+58*s},{acy-50*s}" fill="none" stroke="{INK}" stroke-width="{46*s}" stroke-linecap="round"/>')
    b.append(f'<path d="M{acx-58*s},{acy-50*s} C{acx-70*s},{acy-200*s} {acx+70*s},{acy-200*s} {acx+58*s},{acy-50*s}" fill="none" stroke="{TEAL}" stroke-width="{30*s}" stroke-linecap="round"/>')
    b.append(f'<path d="M{acx-95*s},{acy+80*s} A{110*s},{110*s} 0 1 1 {acx+95*s},{acy+80*s} L{acx+70*s},{acy+110*s} L{acx-70*s},{acy+110*s} Z" fill="{TEAL}" stroke="{INK}" stroke-width="12"/>')
    ey = acy + 25
    b.append(f'<path d="M{acx-95},{ey} Q{acx},{ey-80} {acx+95},{ey} Q{acx},{ey+80} {acx-95},{ey} Z" fill="{CREAM}" stroke="{INK}" stroke-width="10"/>')
    b.append(f'<circle cx="{acx}" cy="{ey}" r="34" fill="{OR}" stroke="{INK}" stroke-width="8"/><circle cx="{acx}" cy="{ey}" r="14" fill="{INK}"/><circle cx="{acx+10}" cy="{ey-12}" r="7" fill="#FFFFFF"/>')
    for i in range(-3, 4):
        b.append(f'<path d="M{acx+i*28},{ey-62+abs(i)*7} L{acx+i*34},{ey-88+abs(i)*9}" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>')
    # Moon and stars
    b.append(f'<path d="M{x0+150},{y0+230} a70,70 0 1 0 60,110 a55,55 0 1 1 -60,-110 Z" fill="{CREAM}"/>')
    for (sx, sy, sr) in [(x0+620, y0+240, 26), (x0+560, y0+330, 14), (x0+130, y0+520, 16), (x0+660, y0+560, 18), (x0+110, y0+880, 20), (x0+680, y0+930, 24)]:
        b.append(f'<path d="{star(sx, sy, sr)}" fill="{GOLD}"/>')
    # Altar with two dumbbells
    b.append(f'<rect x="{x0+90}" y="{y0+1010}" width="{w-180}" height="16" fill="{GOLD}"/>')
    b.append(dumbbell(x0 + 230, y0 + 975, 190, 80, CREAM, INK, 2))
    b.append(dumbbell(x0 + w - 230, y0 + 975, 190, 80, CREAM, INK, 2))
    b.append(f'<rect x="{x0+70}" y="{y0+h-190}" width="{w-140}" height="110" rx="12" fill="{GOLD}"/>')
    b.append(f'<path d="{text_d("CinzelDecorative-Bold", "THE KETTLEBELL", 62, cx, y0+h-115)}" fill="#13232F"/>')
    return svg('\n'.join(b)), 'black'

# ── 6. Lift heavy, be nice ───────────────────────────────────────────────────
def daisy(cx, cy, r, petals=10, centre=YEL):
    o = []
    for i in range(petals):
        a = i * 360 / petals
        o.append(f'<ellipse cx="{cx}" cy="{cy-r*0.62}" rx="{r*0.22}" ry="{r*0.45}" fill="#FFFFFF" stroke="{INK}" stroke-width="{max(3,r*0.06)}" transform="rotate({a} {cx} {cy})"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.3}" fill="{centre}" stroke="{INK}" stroke-width="{max(3,r*0.06)}"/>')
    return '\n'.join(o)

def leaf(cx, cy, l, rot, colour='#5DBB63'):
    return f'<path d="M{cx},{cy} Q{cx+l*0.5},{cy-l*0.35} {cx+l},{cy} Q{cx+l*0.5},{cy+l*0.35} {cx},{cy} Z" fill="{colour}" stroke="{INK}" stroke-width="6" transform="rotate({rot} {cx} {cy})"/>'

def heart(cx, cy, s, colour):
    return f'<path d="M{cx},{cy+s*0.9} C{cx-s*1.3},{cy} {cx-s*0.7},{cy-s} {cx},{cy-s*0.35} C{cx+s*0.7},{cy-s} {cx+s*1.3},{cy} {cx},{cy+s*0.9} Z" fill="{colour}" stroke="{INK}" stroke-width="6"/>'

def be_nice():
    b = []
    cy = 720
    for (x, y, l, r) in [(330, 600, 120, -150), (870, 600, 120, -30), (300, 850, 110, 160), (900, 840, 110, 20), (560, 560, 100, -110), (640, 900, 100, 70), (450, 900, 90, 120), (760, 560, 95, -70)]:
        b.append(leaf(x, y, l, r))
    b.append(dumbbell(600, cy, 720, 300, '#A9B2C3', INK, 3))
    b.append(f'<rect x="420" y="{cy-16}" width="360" height="10" rx="5" fill="#FFFFFF" opacity="0.6"/>')
    for (x, y, r) in [(250, 560, 80), (950, 560, 80), (220, 880, 70), (980, 880, 70), (600, 520, 66), (600, 930, 60), (400, 520, 48), (800, 520, 48)]:
        b.append(daisy(x, y, r))
    for (x, y, s) in [(140, 700, 26), (1060, 700, 26), (480, 1000, 18), (720, 1000, 18)]:
        b.append(heart(x, y, s, PINK))
    # Ribbon banner
    by = 1150
    b.append(f'<path d="M120,{by+20} L220,{by-10} L200,{by+70} L230,{by+140} L120,{by+130} Z" fill="#B23A48" stroke="{INK}" stroke-width="8"/>')
    b.append(f'<path d="M1080,{by+20} L980,{by-10} L1000,{by+70} L970,{by+140} L1080,{by+130} Z" fill="#B23A48" stroke="{INK}" stroke-width="8"/>')
    b.append(f'<path d="M200,{by-20} Q600,{by-110} 1000,{by-20} L1000,{by+110} Q600,{by+20} 200,{by+110} Z" fill="{RED}" stroke="{INK}" stroke-width="10"/>')
    d = arc_text_d('AlfaSlabOne-Regular', 'LIFT HEAVY, BE NICE', 66, 600, by + 1385, 1340, tracking=2)
    b.append(f'<path d="{d}" fill="{CREAM}"/>')
    b.append(f'<path d="{text_d("Righteous-Regular", "TOTALITY", 44, 600, 1400, tracking=14)}" fill="{CREAM}"/>')
    return svg('\n'.join(b)), 'black'

# ── 7. Coffee then squats ────────────────────────────────────────────────────
def coffee_then_squats():
    b = []
    # Cup character lifting a barbell of coffee beans
    cx, top = 600, 330
    b.append(f'<path d="M{cx-150},{top+60} L{cx+150},{top+60} L{cx+120},{top+440} Q{cx},{top+470} {cx-120},{top+440} Z" fill="{CREAM}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>')
    b.append(f'<path d="M{cx-139},{top+190} L{cx+139},{top+190} L{cx+128},{top+330} L{cx-128},{top+330} Z" fill="{OR}" stroke="{INK}" stroke-width="10"/>')
    b.append(f'<path d="{star(cx, top+260, 40)}" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<rect x="{cx-175}" y="{top+20}" width="350" height="56" rx="20" fill="#5B3A29" stroke="{INK}" stroke-width="12"/>')
    b.append(f'<rect x="{cx-120}" y="{top-14}" width="240" height="44" rx="16" fill="#5B3A29" stroke="{INK}" stroke-width="12"/>')
    for ex in (cx - 50, cx + 50):
        b.append(f'<ellipse cx="{ex}" cy="{top+130}" rx="15" ry="20" fill="{INK}"/><circle cx="{ex+5}" cy="{top+122}" r="6" fill="#FFFFFF"/>')
    b.append(f'<path d="M{cx-28},{top+160} Q{cx},{top+190} {cx+28},{top+160}" fill="{INK}"/>')
    b.append(f'<ellipse cx="{cx-95}" cy="{top+165}" rx="18" ry="10" fill="{PINK}"/><ellipse cx="{cx+95}" cy="{top+165}" rx="18" ry="10" fill="{PINK}"/>')
    # Arms up to the bar
    by = top - 90
    for sx in (-1, 1):
        b.append(f'<path d="M{cx+sx*140},{top+150} Q{cx+sx*250},{top+60} {cx+sx*215},{by+6}" fill="none" stroke="{CREAM}" stroke-width="20" stroke-linecap="round"/>')
        b.append(f'<circle cx="{cx+sx*215}" cy="{by+2}" r="22" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<rect x="{cx-330}" y="{by-8}" width="660" height="18" rx="9" fill="#C9CED6" stroke="{INK}" stroke-width="7"/>')
    for sx in (-1, 1):
        bx = cx + sx * 300
        b.append(f'<ellipse cx="{bx}" cy="{by}" rx="62" ry="92" fill="#6B4226" stroke="{INK}" stroke-width="10" transform="rotate({sx*8} {bx} {by})"/>')
        b.append(f'<path d="M{bx},{by-70} Q{bx-26*sx},{by} {bx},{by+70}" fill="none" stroke="#3E2416" stroke-width="10" stroke-linecap="round"/>')
    for i, sx in enumerate((-50, 0, 50)):
        b.append(f'<path d="M{cx+sx},{top-30} q-18,-28 0,-56 q18,-28 0,-56" fill="none" stroke="{CREAM}" stroke-width="9" stroke-linecap="round" opacity="0.75"/>')
    # Diner sign
    sy = 870
    b.append(f'<rect x="150" y="{sy}" width="900" height="560" rx="60" fill="{TEAL}" stroke="{CREAM}" stroke-width="16"/>')
    for i in range(14):
        b.append(f'<circle cx="{205+i*60}" cy="{sy+38}" r="11" fill="{YEL}"/><circle cx="{205+i*60}" cy="{sy+522}" r="11" fill="{YEL}"/>')
    b.append(lettering(text_d('Righteous-Regular', 'COFFEE', 170, 600, sy + 220, tracking=4), CREAM, INK, 14, None))
    b.append(f'<rect x="490" y="{sy+250}" width="220" height="80" rx="40" fill="{OR}" stroke="{INK}" stroke-width="8"/>')
    b.append(f'<path d="{text_d("Shrikhand-Regular", "then", 64, 600, sy+311)}" fill="{CREAM}"/>')
    b.append(lettering(text_d('Shrikhand-Regular', 'squats', 175, 600, sy + 475), CREAM, INK, 16, OR, 8, 10))
    return svg('\n'.join(b)), 'black'

# ── 8. Run! It's cardio! ─────────────────────────────────────────────────────
def cardio():
    b = []
    b.append(lettering(text_d('Creepster-Regular', 'RUN!', 330, 600, 420), OR, INK, 16, '#7A2E00', 10, 12))
    b.append(lettering(text_d('Creepster-Regular', "IT'S CARDIO!", 140, 600, 1420), MINT, INK, 12, '#1F6B54', 8, 10))
    # Treadmill monster
    tx, ty = 720, 600
    b.append(f'<path d="M{tx-40},{ty+580} L{tx+330},{ty+500} L{tx+350},{ty+560} L{tx-20},{ty+650} Z" fill="#4B2A6B" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>')
    for i in range(6):
        x = tx + i * 60
        b.append(f'<path d="M{x},{ty+575-i*14} l12,44" stroke="#2B1840" stroke-width="10"/>')
    for off in (0, 70):
        b.append(f'<path d="M{tx+300-off},{ty+530+off*0.2} L{tx+250-off},{ty+150}" stroke="#6B3E96" stroke-width="34" stroke-linecap="round"/>')
    b.append(f'<path d="M{tx+150},{ty+260} Q{tx+40},{ty+300} {tx+10},{ty+380} M{tx+330},{ty+250} Q{tx+420},{ty+320} {tx+430},{ty+420}" fill="none" stroke="#6B3E96" stroke-width="30" stroke-linecap="round"/>')
    b.append(f'<path d="M{tx-10},{ty+370} l-40,30 M{tx+10},{ty+380} l-20,46 M{tx+430},{ty+410} l40,26 M{tx+425},{ty+420} l14,46" stroke="{MINT}" stroke-width="14" stroke-linecap="round"/>')
    b.append(f'<rect x="{tx+90}" y="{ty}" width="300" height="190" rx="40" fill="#6B3E96" stroke="{INK}" stroke-width="12" transform="rotate(-8 {tx+240} {ty+95})"/>')
    for ex in (tx + 170, tx + 300):
        b.append(f'<ellipse cx="{ex}" cy="{ty+70}" rx="34" ry="24" fill="{RED}" stroke="{INK}" stroke-width="8"/><ellipse cx="{ex}" cy="{ty+70}" rx="10" ry="18" fill="{YEL}"/>')
    b.append(f'<path d="M{tx+140},{ty+130} L{tx+340},{ty+118} L{tx+330},{ty+160} L{tx+150},{ty+170} Z" fill="{INK}"/>')
    for i in range(6):
        x = tx + 155 + i * 32
        b.append(f'<path d="M{x},{ty+131-i*0.7} l14,24 l14,-26 Z" fill="{CREAM}"/>')
    # Scared dumbbell running
    dx, dy = 360, 800
    b.append(dumbbell(dx, dy, 420, 230, '#A9B2C3', INK, 2))
    for ex in (dx - 40, dx + 40):
        b.append(f'<circle cx="{ex}" cy="{dy-6}" r="30" fill="#FFFFFF" stroke="{INK}" stroke-width="7"/><circle cx="{ex+12}" cy="{dy-2}" r="9" fill="{INK}"/>')
    b.append(f'<ellipse cx="{dx}" cy="{dy+56}" rx="24" ry="30" fill="{RED}" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<path d="M{dx-30},{dy+30} C{dx-80},{dy+140} {dx-160},{dy+150} {dx-210},{dy+250} M{dx+30},{dy+30} C{dx+60},{dy+130} {dx+130},{dy+160} {dx+90},{dy+270}" fill="none" stroke="{CREAM}" stroke-width="18" stroke-linecap="round"/>')
    b.append(f'<path d="M{dx-245},{dy+245} l70,8 M{dx+60},{dy+272} l70,-4" stroke="{OR}" stroke-width="26" stroke-linecap="round"/>')
    for (x, y) in [(dx - 170, dy - 140), (dx + 150, dy - 150), (dx + 200, dy - 60)]:
        b.append(f'<path d="M{x},{y} q18,30 0,44 q-18,-14 0,-44 Z" fill="{SKY}" stroke="{INK}" stroke-width="5"/>')
    for i in range(4):
        b.append(f'<path d="M{dx-330},{dy-40+i*40} l-90,0" stroke="{CREAM}" stroke-width="10" stroke-linecap="round" opacity="{0.9-i*0.18}"/>')
    return svg('\n'.join(b)), 'black'

# ── 9. One small rep ─────────────────────────────────────────────────────────
def one_small_rep():
    b = []
    rnd = random.Random(3)
    for i in range(70):
        x, y, r = rnd.uniform(140, 1060), rnd.uniform(380, 1180), rnd.uniform(2, 6)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{CREAM}" opacity="{rnd.uniform(0.5,1):.2f}"/>')
    for (x, y, r) in [(210, 470, 22), (1000, 520, 18), (880, 1120, 26), (260, 1080, 16)]:
        b.append(sparkle(x, y, r, YEL))
    cy = 780
    b.append(f'<rect x="200" y="{cy-14}" width="800" height="28" rx="14" fill="#C9CED6" stroke="{INK}" stroke-width="8"/>')
    # Ringed planet (left)
    px = 270
    b.append(f'<ellipse cx="{px}" cy="{cy}" rx="190" ry="54" fill="none" stroke="{CREAM}" stroke-width="22" transform="rotate(-18 {px} {cy})"/>')
    b.append(f'<circle cx="{px}" cy="{cy}" r="120" fill="{OR}" stroke="{INK}" stroke-width="10"/>')
    for (yy, ww) in [(-60, 170), (-10, 230), (40, 200)]:
        b.append(f'<rect x="{px-ww/2}" y="{cy+yy}" width="{ww}" height="18" rx="9" fill="#C75F00" opacity="0.8"/>')
    b.append(f'<path d="M{px-190*math.cos(math.radians(18))},{cy+190*math.sin(math.radians(18))} A190,54 -18 0 0 {px+190*math.cos(math.radians(18))},{cy-190*math.sin(math.radians(18))}" fill="none" stroke="{CREAM}" stroke-width="22"/>')
    # Moon (right)
    mx = 930
    b.append(f'<circle cx="{mx}" cy="{cy}" r="120" fill="#C9CED6" stroke="{INK}" stroke-width="10"/>')
    for (dx, dy, r) in [(-40, -40, 26), (30, 20, 34), (-30, 60, 16), (50, -60, 14)]:
        b.append(f'<circle cx="{mx+dx}" cy="{cy+dy}" r="{r}" fill="#9AA1AD" stroke="{INK}" stroke-width="5"/>')
    # Rocket
    rx, ry = 600, 1020
    b.append(f'<g transform="rotate(-30 {rx} {ry})"><path d="M{rx},{ry-90} C{rx+40},{ry-40} {rx+40},{ry+40} {rx+30},{ry+60} L{rx-30},{ry+60} C{rx-40},{ry+40} {rx-40},{ry-40} {rx},{ry-90} Z" fill="{CREAM}" stroke="{INK}" stroke-width="8"/><circle cx="{rx}" cy="{ry-15}" r="16" fill="{SKY}" stroke="{INK}" stroke-width="6"/><path d="M{rx-30},{ry+30} l-28,40 l30,-6 Z M{rx+30},{ry+30} l28,40 l-30,-6 Z" fill="{RED}" stroke="{INK}" stroke-width="6"/><path d="M{rx-18},{ry+62} Q{rx},{ry+140} {rx+18},{ry+62} Z" fill="{OR}"/></g>')
    d = arc_text_d('BungeeShade-Regular', 'ONE SMALL REP', 120, 600, 1060, 760, tracking=2)
    b.append(f'<path d="{d}" fill="{CREAM}"/>')
    b.append(f'<rect x="250" y="1258" width="700" height="84" rx="42" fill="none" stroke="{OR}" stroke-width="8"/>')
    b.append(f'<path d="{text_d("Bungee-Regular", "TOTALITY SPACE PROGRAM", 40, 600, 1314)}" fill="{OR}"/>')
    return svg('\n'.join(b)), 'black'

# ── 10. Gains loading ────────────────────────────────────────────────────────
DB_PIX = [
    "PP..........PP",
    "PPP........PPP",
    "PPPBBBBBBBBPPP",
    "PPPBBBBBBBBPPP",
    "PPP........PPP",
    "PP..........PP",
]

def gains_loading():
    b = []
    x0, y0, w, h = 140, 420, 920, 760
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#1E2033" stroke="{CREAM}" stroke-width="12"/>')
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="80" fill="{CREAM}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "GAINS.EXE", 32, x0+30, y0+56, anchor="start")}" fill="#1E2033"/>')
    for i, c in enumerate((RED, YEL, MINT)):
        b.append(f'<rect x="{x0+w-60-i*52}" y="{y0+22}" width="36" height="36" fill="{c}" stroke="#1E2033" stroke-width="5"/>')
    b.append(pixels(DB_PIX, 600 - 7 * 26, y0 + 150, 26, {'P': OR, 'B': '#C9CED6'}))
    b.append(f'<path d="{text_d("PressStart2P-Regular", "GAINS LOADING...", 50, 600, y0+400)}" fill="{CREAM}"/>')
    bx, byy, bw, bh = x0 + 70, y0 + 470, w - 140, 90
    b.append(f'<rect x="{bx}" y="{byy}" width="{bw}" height="{bh}" fill="none" stroke="{CREAM}" stroke-width="8"/>')
    n = 20
    for i in range(int(n * 0.87)):
        b.append(f'<rect x="{bx+14+i*(bw-28)/n}" y="{byy+14}" width="{(bw-28)/n-8}" height="{bh-28}" fill="{OR}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "87%", 44, 600, y0+650)}" fill="{MINT}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "DO NOT SKIP LEG DAY", 34, 600, 1290)}" fill="{YEL}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "OR THE UPDATE FAILS", 34, 600, 1350)}" fill="{YEL}"/>')
    b.append(f'<path d="{text_d("PressStart2P-Regular", "TOTALITY", 26, 600, 1440)}" fill="{LAV}"/>')
    return svg('\n'.join(b)), 'black'

# ── 11. My coach texts me at 5am ─────────────────────────────────────────────
def coach_texts():
    b = []
    b.append(lettering(text_d('ArchivoBlack-Regular', 'MY COACH', 150, 600, 400), CREAM, None, 0, OR, 8, 8))
    b.append(lettering(text_d('ArchivoBlack-Regular', 'TEXTS ME', 150, 600, 560), CREAM, None, 0, OR, 8, 8))
    b.append(lettering(text_d('ArchivoBlack-Regular', 'AT 5AM', 150, 600, 720), CREAM, None, 0, OR, 8, 8))
    cx0, cy0, w, h = 170, 820, 860, 330
    b.append(f'<rect x="{cx0+10}" y="{cy0+14}" width="{w}" height="{h}" rx="46" fill="#000000" opacity="0.35"/>')
    b.append(f'<rect x="{cx0}" y="{cy0}" width="{w}" height="{h}" rx="46" fill="#F5F2EE"/>')
    b.append(f'<rect x="{cx0+40}" y="{cy0+40}" width="96" height="96" rx="24" fill="{OR}"/>')
    b.append(dumbbell(cx0 + 88, cy0 + 88, 66, 46, '#FFFFFF', '#FFFFFF', 1))
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "TALI", 44, cx0+165, cy0+82, anchor="start", tracking=2)}" fill="#1E1726"/>')
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "now", 34, cx0+w-44, cy0+82, anchor="end")}" fill="#8A8195"/>')
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "Morning! Squats at 6.", 46, cx0+165, cy0+160, anchor="start")}" fill="#1E1726"/>')
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "Your shoes are by the door.", 38, cx0+165, cy0+225, anchor="start")}" fill="#3A3346"/>')
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "Reply", 34, cx0+165, cy0+290, anchor="start")}" fill="{OR}"/>')
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "AND HONESTLY,", 66, 600, 1300)}" fill="{CREAM}"/>')
    b.append(f'<path d="{text_d("ArchivoBlack-Regular", "FAIR ENOUGH", 66, 600, 1390)}" fill="{OR}"/>')
    return svg('\n'.join(b)), 'black'

# ── 12. Heavy as. ────────────────────────────────────────────────────────────
def heavy_as():
    b = []
    b.append(lettering(text_d('ArchivoBlack-Regular', 'HEAVY', 300, 600, 640, tracking=-6), CREAM, None, 0, OR, 14, 14))
    b.append(lettering(text_d('ArchivoBlack-Regular', 'AS.', 300, 600, 920, tracking=-6), CREAM, None, 0, OR, 14, 14))
    # A bar bending under the load
    y = 1100
    b.append(f'<path d="M140,{y+60} Q600,{y-40} 1060,{y+60}" fill="none" stroke="#C9CED6" stroke-width="30" stroke-linecap="round"/>')
    for sx in (-1, 1):
        base = 600 + sx * 380
        for i, hh in enumerate((260, 230, 200)):
            x = base + sx * i * 44
            yy = y + 60 - 26 + (i * 6)
            b.append(f'<rect x="{x-20}" y="{yy-hh/2}" width="40" height="{hh}" rx="10" fill="{OR if i==0 else CREAM}" stroke="{INK}" stroke-width="8" transform="rotate({sx*12} {x} {yy})"/>')
    b.append(f'<path d="{text_d("Righteous-Regular", "TOTALITY STRENGTH CO.", 46, 600, 1340, tracking=10)}" fill="{CREAM}"/>')
    return svg('\n'.join(b)), 'black'

# ── 13. No worries, just reps (koala) ────────────────────────────────────────
def no_worries():
    b = []
    cx, cy = 600, 760
    for (x, y, l, r) in [(250, 520, 150, -140), (950, 520, 150, -40), (220, 760, 130, 170), (980, 760, 130, 10), (330, 980, 120, 150), (870, 980, 120, 30)]:
        b.append(leaf(x, y, l, r, '#7FB685'))
    # Body
    b.append(f'<ellipse cx="{cx}" cy="{cy+180}" rx="230" ry="190" fill="#8E98A4" stroke="{INK}" stroke-width="12"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy+200}" rx="140" ry="120" fill="#C9D0D8"/>')
    # Kettlebell hugged
    s = 1.0
    kx, ky = cx, cy + 230
    b.append(f'<path d="M{kx-58*s},{ky-60*s} C{kx-70*s},{ky-205*s} {kx+70*s},{ky-205*s} {kx+58*s},{ky-60*s}" fill="none" stroke="{INK}" stroke-width="{46*s}" stroke-linecap="round"/>')
    b.append(f'<path d="M{kx-58*s},{ky-60*s} C{kx-70*s},{ky-205*s} {kx+70*s},{ky-205*s} {kx+58*s},{ky-60*s}" fill="none" stroke="#B85F00" stroke-width="{30*s}" stroke-linecap="round"/>')
    b.append(f'<path d="M{kx-95*s},{ky+70*s} A{110*s},{110*s} 0 1 1 {kx+95*s},{ky+70*s} L{kx+70*s},{ky+100*s} L{kx-70*s},{ky+100*s} Z" fill="{OR}" stroke="{INK}" stroke-width="12"/>')
    for sx in (-1, 1):
        b.append(f'<path d="M{cx+sx*200},{cy+110} Q{cx+sx*170},{cy+260} {cx+sx*70},{cy+250}" fill="none" stroke="{INK}" stroke-width="64" stroke-linecap="round"/>')
        b.append(f'<path d="M{cx+sx*200},{cy+110} Q{cx+sx*170},{cy+260} {cx+sx*70},{cy+250}" fill="none" stroke="#8E98A4" stroke-width="44" stroke-linecap="round"/>')
    # Head
    for sx in (-1, 1):
        b.append(f'<circle cx="{cx+sx*190}" cy="{cy-170}" r="100" fill="#8E98A4" stroke="{INK}" stroke-width="12"/><circle cx="{cx+sx*190}" cy="{cy-170}" r="60" fill="#E7C9D3"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy-60}" rx="220" ry="180" fill="#8E98A4" stroke="{INK}" stroke-width="12"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy-30}" rx="48" ry="66" fill="#2B2B33"/><ellipse cx="{cx-14}" cy="{cy-62}" rx="12" ry="16" fill="#FFFFFF" opacity="0.6"/>')
    for ex in (cx - 95, cx + 95):
        b.append(f'<circle cx="{ex}" cy="{cy-90}" r="18" fill="{INK}"/><circle cx="{ex+6}" cy="{cy-97}" r="6" fill="#FFFFFF"/>')
    b.append(f'<ellipse cx="{cx-140}" cy="{cy-20}" rx="26" ry="14" fill="{PINK}"/><ellipse cx="{cx+140}" cy="{cy-20}" rx="26" ry="14" fill="{PINK}"/>')
    b.append(f'<path d="M{cx-26},{cy+52} Q{cx},{cy+70} {cx+26},{cy+52}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    b.append(f'<rect x="{cx-230}" y="{cy-200}" width="460" height="36" rx="18" fill="{RED}" stroke="{INK}" stroke-width="8" transform="rotate(-4 {cx} {cy-182})"/>')
    b.append(lettering(text_d('Shrikhand-Regular', 'no worries,', 150, 600, 1260), CREAM, INK, 14, OR, 8, 10))
    b.append(lettering(text_d('Shrikhand-Regular', 'just reps.', 170, 600, 1440), OR, INK, 14, '#7A2E00', 8, 10))
    return svg('\n'.join(b)), 'black'

# ── 14. Shake it ─────────────────────────────────────────────────────────────
def shake_it():
    defs = (f'<linearGradient id="sunset" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{YEL}"/><stop offset="0.5" stop-color="{OR}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>')
    b = []
    b.append(lettering(text_d('Bungee-Regular', 'SHAKE IT', 190, 600, 360), 'url(#sunset)', INK, 18, LAV, 10, 12))
    cx, top = 600, 470
    b.append(f'<rect x="{cx-150}" y="{top}" width="300" height="70" rx="20" fill="{LAV}" stroke="{INK}" stroke-width="10"/>')
    b.append(f'<rect x="{cx-120}" y="{top-60}" width="70" height="70" rx="16" fill="{OR}" stroke="{INK}" stroke-width="10"/>')
    b.append(f'<path d="M{cx-165},{top+70} L{cx+165},{top+70} L{cx+150},{top+640} Q{cx},{top+690} {cx-150},{top+640} Z" fill="#9AD9F5" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>')
    b.append(f'<path d="M{cx-158},{top+330} L{cx+158},{top+330} L{cx+150},{top+640} Q{cx},{top+690} {cx-150},{top+640} Z" fill="#E9D5B5" stroke="{INK}" stroke-width="10"/>')
    for i in range(5):
        y = top + 150 + i * 90
        b.append(f'<rect x="{cx+90}" y="{y}" width="46" height="9" rx="4" fill="{INK}"/>')
    for ex in (cx - 55, cx + 35):
        b.append(f'<ellipse cx="{ex}" cy="{top+430}" rx="16" ry="21" fill="{INK}"/><circle cx="{ex+5}" cy="{top+422}" r="6" fill="#FFFFFF"/>')
    b.append(f'<path d="M{cx-45},{top+470} Q{cx-10},{top+505} {cx+25},{top+470}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    b.append(f'<ellipse cx="{cx-100}" cy="{top+470}" rx="18" ry="10" fill="{PINK}"/><ellipse cx="{cx+80}" cy="{top+470}" rx="18" ry="10" fill="{PINK}"/>')
    for sx in (-1, 1):
        for i in range(3):
            x = cx + sx * (230 + i * 40)
            b.append(f'<path d="M{x},{top+180+i*80} q{sx*30},40 0,80" fill="none" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/>')
    for (x, y, r) in [(330, 520, 22), (880, 560, 26), (300, 1080, 18), (900, 1060, 22), (820, 470, 14)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E9D5B5" stroke="{INK}" stroke-width="5"/>')
    b.append(lettering(text_d('Righteous-Regular', "'TIL YOU MAKE IT", 92, 600, 1380, tracking=4), CREAM, INK, 10, None))
    return svg('\n'.join(b), defs), 'black'

DESIGNS = {
    'rest-day-club': ('Rest Day Club', rest_day_club),
    'swing-gang': ('Swing Gang', swing_gang),
    'player-one': ('Player 1 Has Entered the Gym', player_one),
    'athletic-dept': ('Totality Athletic Dept.', athletic_dept),
    'the-kettlebell': ('The Kettlebell (tarot)', tarot),
    'lift-heavy-be-nice': ('Lift Heavy, Be Nice', be_nice),
    'coffee-then-squats': ('Coffee Then Squats', coffee_then_squats),
    'run-its-cardio': ("Run! It's Cardio!", cardio),
    'one-small-rep': ('One Small Rep', one_small_rep),
    'gains-loading': ('Gains Loading', gains_loading),
    'coach-texts': ('My Coach Texts Me at 5am', coach_texts),
    'heavy-as': ('Heavy As.', heavy_as),
    'no-worries-just-reps': ('No Worries, Just Reps', no_worries),
    'shake-it': ("Shake It 'Til You Make It", shake_it),
}
