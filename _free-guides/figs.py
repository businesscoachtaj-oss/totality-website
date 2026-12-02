"""Graphics for the free guides. Each figure is inline SVG in the Totality look.
Use in a guide's markdown as a line on its own:  :::fig name
Figures only show what the guide's text already says. Example numbers are labelled as examples."""
import html

O, OD, INK, MUT, LINE, SOFT, SL = '#ED8008', '#C46800', '#272626', '#62605D', '#ECE6DF', '#FFF6EC', '#F7DFC2'
BL, GR, RD, GY = '#1565A0', '#2BB37A', '#D23B2F', '#9E9893'
F = 'font-family="Figtree, Arial, sans-serif"'
H = 'font-family="Bricolage Grotesque, Figtree, Arial, sans-serif"'


def e(t):
    return html.escape(str(t))


def svg(w, h, body, caption=None):
    cap = f'<figcaption>{e(caption)}</figcaption>' if caption else ''
    return f'<figure class="fig"><svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">{body}</svg>{cap}</figure>'


def t(x, y, s, size=22, fill=INK, w=600, anchor='start', font=F):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {font}>{e(s)}</text>'


def lines(x, y, rows, size=19, fill=MUT, w=500, anchor='start', gap=None):
    gap = gap or size * 1.3
    return ''.join(t(x, y + i * gap, r, size, fill, w, anchor) for i, r in enumerate(rows))


def box(x, y, w, h, fill=SOFT, stroke=None, r=16):
    s = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}/>'


def arrow(x1, y1, x2, y2, c=O):
    import math
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 14 * math.cos(a), y2 - 14 * math.sin(a)
    p1 = (hx + 8 * math.sin(a), hy - 8 * math.cos(a)); p2 = (hx - 8 * math.sin(a), hy + 8 * math.cos(a))
    return (f'<line x1="{x1}" y1="{y1}" x2="{hx}" y2="{hy}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {p1[0]},{p1[1]} {p2[0]},{p2[1]}" fill="{c}"/>')


def steps(items, caption=None, h=190, colour=O):
    """A left to right row of numbered steps joined by arrows. items = [(title, [lines])]"""
    n = len(items); gap = 34; w = (1000 - gap * (n - 1)) / n
    b = ''
    for i, (title, sub) in enumerate(items):
        x = i * (w + gap)
        b += box(x, 10, w, h - 20, SOFT if i < n - 1 else colour)
        tc = INK if i < n - 1 else '#fff'; sc = MUT if i < n - 1 else '#FFF6EC'
        b += t(x + 18, 52, f'{i + 1:02d}', 26, colour if i < n - 1 else '#fff', 800, font=H)
        b += t(x + 18, 88, title, 21, tc, 800)
        b += lines(x + 18, 118, sub, 16, sc, 500, gap=21)
        if i < n - 1:
            b += arrow(x + w + 4, h / 2, x + w + gap - 4, h / 2)
    return svg(1000, h, b, caption)


# ------------------------------------------------------------------ how to program
def program_loop():
    import math
    names = [('Assess', 'goals, history, limits'), ('Plan', 'weeks that build'), ('Run it', 'coach the person'),
             ('Track', 'loads, reps, effort'), ('Adjust', 'from what happened')]
    cx, cy, R = 500, 235, 150
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{SL}" stroke-width="10"/>'
    for k in range(5):
        a0 = -math.pi / 2 + k * 2 * math.pi / 5 + 0.36; a1 = a0 + 2 * math.pi / 5 - 0.72
        x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0); x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
        b += f'<path d="M{x0},{y0} A{R},{R} 0 0 1 {x1},{y1}" fill="none" stroke="{O}" stroke-width="10" stroke-linecap="round"/>'
        b += f'<circle cx="{x1}" cy="{y1}" r="11" fill="{O}"/>'
    for k, (n, s) in enumerate(names):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b += f'<circle cx="{x}" cy="{y}" r="44" fill="#fff" stroke="{O}" stroke-width="4"/>' + t(x, y + 9, f'{k + 1}', 28, O, 800, 'middle', H)
        lx = x + (70 if math.cos(a) > 0.2 else -70 if math.cos(a) < -0.2 else 62)
        anc = 'start' if math.cos(a) > 0.2 or k == 0 else 'end' if math.cos(a) < -0.2 else 'middle'
        ly = y - 4
        b += t(lx, ly, n, 23, INK, 800, anc) + t(lx, ly + 24, s, 17, MUT, 500, anc)
    b += t(cx, cy - 6, 'Every block', 20, MUT, 600, 'middle') + t(cx, cy + 22, 'builds on the last', 20, MUT, 600, 'middle')
    return svg(1000, 450, b, 'The programming loop. Each step feeds the next, and the loop runs again every block.')


def program_overload():
    weeks = [('Week 1', '3 × 10', 10), ('Week 2', '3 × 11', 11), ('Week 3', '3 × 12', 12), ('Week 4', '4 × 10', 13.3), ('Week 5', '3 × 8', 8)]
    b = ''; base = 300; x0 = 40; bw = 150; gap = 40
    for i, (wk, sr, v) in enumerate(weeks):
        hgt = v * 17; x = x0 + i * (bw + gap)
        col = O if i < 4 else BL
        b += box(x, base - hgt, bw, hgt, col, r=12)
        b += t(x + bw / 2, base - hgt + 34, sr, 22, '#fff', 800, 'middle')
        b += t(x + bw / 2, base + 30, wk, 18, INK, 700, 'middle')
        b += t(x + bw / 2, base + 52, '10 kg' if i < 4 else '12.5 kg', 16, MUT, 500, 'middle')
    b += t(x0, 40, 'Example: the client stuck on 10 kg dumbbells', 20, INK, 800)
    b += t(x0, 66, 'Add a rep, then a set, before adding weight', 17, MUT, 500)
    return svg(1000, 360, b, 'Overload shows across weeks. Reps go up, then a set, then the weight, starting back at the bottom of the rep range.')


def program_frequency():
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    def week(y, sets, label, note, col):
        s = t(0, y + 34, label, 20, INK, 800) + t(0, y + 58, note, 16, MUT, 500)
        for i, d in enumerate(days):
            x = 300 + i * 96; v = sets.get(i, 0)
            s += box(x, y, 82, 72, col if v else '#F6F3EF', r=12)
            s += t(x + 41, y + 30, d, 15, '#fff' if v else MUT, 600, 'middle')
            if v: s += t(x + 41, y + 58, f'{v} sets', 18, '#fff', 800, 'middle')
        return s
    b = week(10, {0: 12}, 'Once a week', 'harder to recover from', GY) + week(110, {0: 6, 3: 6}, 'Twice a week', 'same 12 sets, better results', O)
    return svg(1000, 200, b, 'Same weekly volume of squats, split two ways. Twice a week beats once a week; more than twice shows no strong extra benefit.')


def program_periodisation():
    import math
    def panel(x, title, sub, pts, col, labels=None):
        s = box(x, 0, 310, 300, '#fff', LINE, 16) + t(x + 20, 38, title, 22, INK, 800) + t(x + 20, 62, sub, 15, MUT, 500)
        gx, gy, gw, gh = x + 24, 90, 262, 160
        s += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
        p = ' '.join(f'{gx + i * gw / (len(pts) - 1)},{gy + gh - v * gh}' for i, v in enumerate(pts))
        s += f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>'
        s += t(gx, gy + gh + 26, 'Week 1', 14, MUT, 500) + t(gx + gw, gy + gh + 26, 'Week 12', 14, MUT, 500, 'end')
        for lx, ly, lt in (labels or []):
            s += t(lx, ly, lt, 14, col, 700, 'middle')
        return s
    lin = [0.15 + 0.07 * i for i in range(12)]
    und = [[0.85, 0.55, 0.3][i % 3] + i * 0.008 for i in range(12)]
    blk = [0.3, 0.32, 0.34, 0.36, 0.6, 0.63, 0.66, 0.69, 0.88, 0.92, 0.95, 0.97]
    b = panel(0, 'Linear', 'lighter to heavier over a block', lin, O)
    b += panel(345, 'Undulating', 'heavy, moderate, light each week', und, BL)
    b += panel(690, 'Block', 'set phases toward a date', blk, GR, [(752, 224, 'muscle'), (842, 174, 'strength'), (932, 128, 'peak')])
    return svg(1000, 300, b, 'Load across a 12 week block in the three main models. The lines show the shape, not exact loads.')


def program_session():
    parts = [('Warm up', 'ramp up sets', 18, GY), ('Main lift', 'track progress here', 34, O), ('Accessories', 'support the main lift', 32, BL), ('Finisher', 'if time allows', 16, GR)]
    b = ''; x = 0
    for n, s, w, c in parts:
        ww = w * 10
        b += f'<rect x="{x}" y="10" width="{ww - 6}" height="80" rx="14" fill="{c}"/>' + t(x + 16, 58, n, 22, '#fff', 800)
        b += t(x + 4, 122, s, 16, MUT, 500)
        x += ww
    return svg(1000, 140, b, 'The shape of a session, in order. Bar widths are a rough guide to time.')


def program_double():
    reps = [8, 9, 10, 10, 8, 9, 10]
    wts = ['20 kg'] * 4 + ['22.5 kg'] * 3
    b = ''; gx, gy, gh = 80, 40, 220
    for r in (8, 9, 10):
        y = gy + gh - (r - 7) * 66
        b += f'<line x1="{gx}" y1="{y}" x2="980" y2="{y}" stroke="{LINE}" stroke-width="2"/>' + t(gx - 14, y + 6, f'{r} reps', 16, MUT, 600, 'end')
    pts = []
    for i, r in enumerate(reps):
        x = gx + 50 + i * 135; y = gy + gh - (r - 7) * 66; pts.append((x, y))
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts[:4])}" fill="none" stroke="{O}" stroke-width="5"/>'
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts[4:])}" fill="none" stroke="{BL}" stroke-width="5"/>'
    for i, (x, y) in enumerate(pts):
        c = O if i < 4 else BL
        b += f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>' + t(x, gy + gh + 40, f'Session {i + 1}', 15, MUT, 600, 'middle') + t(x, gy + gh + 60, wts[i], 15, c, 700, 'middle')
    b += t(pts[3][0] + 20, pts[3][1] - 22, 'all sets at the top: add weight', 16, INK, 700)
    return svg(1000, 330, b, 'Example of double progression on a range of 8 to 10 reps: add reps until every set hits 10, then add a little weight and start again at 8.')


# ------------------------------------------------------------------ nutrition
def nutri_tdee():
    b = t(0, 34, 'Example: an equation says 2,400 kcal a day', 21, INK, 800)
    x0, x1 = 40, 960; y = 120
    def X(v): return x0 + (v - 1900) / (2900 - 1900) * (x1 - x0)
    b += f'<rect x="{X(2040)}" y="{y - 30}" width="{X(2760) - X(2040)}" height="60" rx="14" fill="{SL}"/>'
    b += f'<rect x="{X(2160)}" y="{y - 30}" width="{X(2640) - X(2160)}" height="60" rx="14" fill="{O}" opacity=".45"/>'
    b += f'<line x1="{X(2400)}" y1="{y - 46}" x2="{X(2400)}" y2="{y + 46}" stroke="{INK}" stroke-width="4"/>'
    for v in (2040, 2160, 2400, 2640, 2760):
        b += t(X(v), y + 74, f'{v:,}', 17, INK if v == 2400 else MUT, 700, 'middle')
    b += t(X(2400), y - 56, 'the estimate', 16, INK, 700, 'middle')
    b += t(X(2160), y + 100, '±10%', 15, OD, 700, 'middle') + t(X(2040), y + 100, '±15%', 15, MUT, 700, 'middle')
    return svg(1000, 240, b, 'Even the best equation is off by about 10 to 15% for one person. Start with the estimate, then adjust from two to three weeks of real weight trend.')


def nutri_protein():
    rows = [('Not training', 0.8, 0.8, GY, 'minimum, not a target'), ('Older adults', 1.0, 1.5, BL, '1.0 to 1.2, up to 1.5 with illness or injury'),
            ('Training for muscle', 1.6, 2.2, O, 'little extra gain above about 1.6')]
    x0, x1 = 300, 960
    def X(v): return x0 + v / 3.2 * (x1 - x0)
    b = ''
    for k in range(0, 4):
        x = X(k); b += f'<line x1="{x}" y1="10" x2="{x}" y2="236" stroke="{LINE}" stroke-width="2"/>' + t(x, 260, f'{k} g/kg', 15, MUT, 600, 'middle')
    for i, (n, lo, hi, c, note) in enumerate(rows):
        y = 34 + i * 72
        b += t(0, y + 8, n, 20, INK, 800) + t(0, y + 30, note, 14, MUT, 500)
        if lo == hi:
            b += f'<circle cx="{X(lo)}" cy="{y}" r="14" fill="{c}"/>'
        else:
            b += f'<rect x="{X(lo)}" y="{y - 14}" width="{X(hi) - X(lo)}" height="28" rx="14" fill="{c}"/>'
        b += t(X(hi) + 22, y + 7, f'{lo}' + (f' to {hi}' if hi != lo else '') + ' g per kg', 17, c, 800)
    return svg(1000, 280, b, 'Daily protein per kg of body weight. Lean, trained clients in a deficit use 2.3 to 3.1 g per kg of lean mass instead.')


def nutri_meals():
    def day(y, meals, label, note, col):
        s = t(0, y + 30, label, 20, INK, 800) + t(0, y + 54, note, 15, MUT, 500)
        x = 300
        for m, g in meals:
            w = max(g * 4.6, 84)
            s += box(x, y, w - 8, 66, col, r=12) + t(x + (w - 8) / 2, y + 30, f'{g} g', 19, '#fff', 800, 'middle') + t(x + (w - 8) / 2, y + 52, m, 13, '#fff', 600, 'middle')
            x += w
        return s
    b = day(10, [('Breakfast', 35), ('Lunch', 35), ('Snack', 30), ('Dinner', 40)], 'Spread out', '4 meals of 25 to 40 g', O)
    b += day(100, [('Breakfast', 10), ('Lunch', 20), ('Dinner', 110)], 'Bunched up', 'most at one meal', GY)
    return svg(1000, 180, b, 'Example: the same 140 g of protein in a day. Spread over three or four meals, each one has enough to switch on muscle building.')


def nutri_supplements():
    tiers = [('Strong', ['Creatine monohydrate, 3 to 5 g a day, no cycling. Caffeine, about 3 to 6 mg per kg, 30 to 60 minutes', 'before training. Protein powder as a convenient way to hit protein.'], GR),
             ('Promising', ['Fish oil, curcumin, most polyphenols. Fine to try, don\'t oversell.'], BL),
             ('Weak at usual doses', ['BCAAs (whole protein does the job better), most fat burners, extra amino acids on top', 'of enough protein.'], GY),
             ('Don\'t recommend', ['Prohormones, unregulated testosterone boosters, anything banned or high risk for contamination.'], RD)]
    b = ''; y = 0
    for n, s, c in tiers:
        hh = 52 + 22 * len(s)
        b += box(0, y, 1000, hh, c, r=14) + t(20, y + 32, n, 21, '#fff', 800) + lines(20, y + 58, s, 16, '#fff', 600, gap=22)
        y += hh + 10
    return svg(1000, y, b, 'Supplements by strength of evidence. Creatine is the most researched, safest and best value supplement for most clients.')


def nutri_scope():
    you = [['Healthy eating from the', 'Australian Dietary Guidelines'], ['General weight management:', 'energy, food quality, habits'], ['Food labels, balanced', 'meals and snacks']]
    apd = [['Meal plans for medical conditions'], ['Complex cases, medicine and', 'food questions'], ['Specialised or restrictive diets'], ['Signs of disordered eating']]
    b = box(0, 0, 480, 290, '#EAF6EF') + t(24, 44, 'You can coach', 24, GR, 800, font=H)
    b += ''.join(f'<circle cx="34" cy="{88 + i * 58}" r="7" fill="{GR}"/>' + lines(52, 94 + i * 58, s, 17, INK, 600, gap=21) for i, s in enumerate(you))
    b += box(520, 0, 480, 290, '#FBECEA') + t(544, 44, 'Refer to an APD', 24, RD, 800, font=H)
    ys = [88, 136, 206, 254]
    b += ''.join(f'<circle cx="554" cy="{ys[i]}" r="7" fill="{RD}"/>' + lines(572, ys[i] + 6, s, 17, INK, 600, gap=21) for i, s in enumerate(apd))
    return svg(1000, 290, b, 'Where a trainer\'s nutrition scope ends. Look for an Accredited Practising Dietitian through Dietitians Australia.')


# ------------------------------------------------------------------ how to start
def start_path():
    return steps([('Cert III', ['SIS30321', 'gym instructor']), ('Cert IV', ['SIS40221', 'personal trainer']),
                  ('Register', ['with AUSactive']), ('Insure', ['liability and', 'indemnity']),
                  ('First aid', ['and CPR,', 'kept current']), ('Train', ['your first', 'client'])], 'The usual path to your first client in Australia.', h=200)


def start_pay():
    x0, y0, w, h = 110, 30, 860, 280
    zero = y0 + 210
    b = f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="{INK}" stroke-width="2"/><line x1="{x0}" y1="{zero}" x2="{x0 + w}" y2="{zero}" stroke="{INK}" stroke-width="2"/>'
    b += t(x0 - 12, zero + 6, '$0', 16, MUT, 600, 'end')
    wage = zero - 80
    b += f'<line x1="{x0}" y1="{wage}" x2="{x0 + w}" y2="{wage}" stroke="{GY}" stroke-width="5"/>'
    b += f'<line x1="{x0}" y1="{zero}" x2="{x0 + w}" y2="{y0 + 70}" stroke="{BL}" stroke-width="5"/>'
    b += f'<line x1="{x0}" y1="{zero + 50}" x2="{x0 + w}" y2="{y0}" stroke="{O}" stroke-width="5"/>'
    b += t(x0 + w, y0 - 8 + 0, 'Rent or licence: highest ceiling', 16, O, 800, 'end')
    b += t(x0 + w, y0 + 98, 'Revenue share', 16, BL, 800, 'end')
    b += t(x0 + w, wage + 26, 'Wage: steady, lowest ceiling', 16, GY, 800, 'end')
    b += t(x0 + 14, zero + 72, 'With rent, a quiet week can cost you money', 15, O, 700)
    b += t(x0 + w / 2, y0 + h + 30, 'Sessions you train in a week', 17, INK, 700, 'middle')
    b += f'<text x="40" y="{y0 + 120}" font-size="17" font-weight="700" fill="{INK}" {F} transform="rotate(-90 40 {y0 + 120})" text-anchor="middle">What you take home</text>'
    return svg(1000, 345, b, 'How the three gym pay models compare as you get busier. An illustration of the shape only, not real rates.')


def start_floor():
    parts = [('The space: rent, gym fee or travel', BL, 70), ('Insurance and registration', GR, 44), ('Tax you\'ll owe', GY, 56), ('Unpaid admin and marketing hours', '#8E6AC8', 66)]
    b = ''; y = 380
    for n, c, hh in parts:
        y -= hh
        b += f'<rect x="40" y="{y}" width="300" height="{hh - 4}" rx="10" fill="{c}"/>' + t(360, y + hh / 2 + 4, n, 18, INK, 700)
    fl = y - 8
    b += f'<line x1="20" y1="{fl}" x2="980" y2="{fl}" stroke="{RD}" stroke-width="4" stroke-dasharray="10 8"/>' + t(360, fl - 12, 'Your floor: the least you can charge', 19, RD, 800)
    b += box(40, 16, 300, fl - 32, SOFT, O, 10) + t(190, (fl - 16) / 2 + 22, 'Your price', 22, OD, 800, 'middle')
    b += t(360, 44, 'Your price sits above the floor, after you check', 17, MUT, 600) + t(360, 66, 'what similar trainers near you charge', 17, MUT, 600)
    return svg(1000, 390, b, 'Work out your floor first: what one session really costs you. Your price sits above it.')


def start_gst():
    b = f'<rect x="40" y="60" width="920" height="40" rx="20" fill="#F6F3EF"/><rect x="40" y="60" width="620" height="40" rx="20" fill="{SL}"/>'
    b += f'<line x1="660" y1="40" x2="660" y2="120" stroke="{O}" stroke-width="5"/>' + t(660, 30, 'A$75,000 a year', 20, O, 800, 'middle')
    b += t(50, 145, 'GST optional', 18, MUT, 700) + t(680, 145, 'Must register within 21 days', 18, INK, 800)
    b += t(50, 88, 'GST turnover', 16, OD, 700)
    return svg(1000, 165, b, 'You must register for GST once your GST turnover reaches, or is expected to reach, A$75,000 a year.')


# ------------------------------------------------------------------ marketing
def mkt_order():
    return steps([('Message', ['a niche, one line', 'and an offer']), ('Places you own', ['Google profile, a', 'website, your list']),
                  ('Social media', ['3 or 4 themes,', 'a pace you keep']), ('Referrals', ['ask at set points,', 'partner locally']),
                  ('Paid ads', ['only once the rest', 'already works'])], 'The order that works. Each step makes the next one pay off.', h=200)


def mkt_oneline():
    parts = [('I help', 'who', 'busy parents', BL), ('get', 'result', 'stronger', O), ('through', 'how you coach', 'two 30 minute sessions a week', GR), ('without', 'what worries them', 'missing school pick up', '#8E6AC8')]
    b = ''; x = 0; ws = [210, 190, 330, 270]
    for (lead, slot, ex, c), w in zip(parts, ws):
        b += t(x + 4, 30, lead, 18, MUT, 700) + box(x, 44, w - 12, 72, c, r=14) + t(x + 16, 90, slot, 20, '#fff', 800)
        b += lines(x + 4, 146, [ex], 16, INK, 600)
        x += w
    b += t(0, 186, 'Example', 14, OD, 800)
    return svg(1000, 196, b, 'Fill in all four. If one is fuzzy, that is usually why the message isn\'t landing.')


def mkt_ladder():
    steps_ = [('Easy first step', ['a trial week or', 'an assessment'], 110), ('Main offer', ['e.g. 12 Week Strength', 'Reset, one price'], 180), ('Ongoing option', ['monthly coaching or a', 'plan when it ends'], 250)]
    b = ''
    for i, (n, s, hh) in enumerate(steps_):
        x = 40 + i * 320
        b += box(x, 300 - hh, 290, hh, [SL, O, OD][i], r=14) + t(x + 18, 300 - hh + 40, n, 22, INK if i == 0 else '#fff', 800)
        b += lines(x + 18, 300 - hh + 70, s, 16, MUT if i == 0 else '#FFF6EC', 600, gap=21)
        if i < 2: b += arrow(x + 296, 300 - hh - 10, x + 330, 300 - steps_[i + 1][2] - 10)
    return svg(1000, 310, b, 'A simple offer ladder: an easy way in, the main offer, and somewhere to go when it ends.')


def mkt_themes():
    import math
    th = [('Teaching', 'form fixes, why this exercise, client questions', 32, O), ('Behind the scenes', 'your training, how you build a week', 26, BL),
          ('Results', 'client stories in their words, with permission', 26, GR), ('Your business', 'new spots, openings. The smallest share', 16, GY)]
    cx, cy, R, r = 170, 150, 140, 78; a = -math.pi / 2; b = ''
    for n, s, v, c in th:
        a2 = a + v / 100 * 2 * math.pi; large = 1 if a2 - a > math.pi else 0
        p = (f'M{cx + R * math.cos(a)},{cy + R * math.sin(a)} A{R},{R} 0 {large} 1 {cx + R * math.cos(a2)},{cy + R * math.sin(a2)} '
             f'L{cx + r * math.cos(a2)},{cy + r * math.sin(a2)} A{r},{r} 0 {large} 0 {cx + r * math.cos(a)},{cy + r * math.sin(a)} Z')
        b += f'<path d="{p}" fill="{c}" stroke="#fff" stroke-width="4"/>'; a = a2
    b += t(cx, cy + 8, 'A week', 20, INK, 800, 'middle')
    for i, (n, s, v, c) in enumerate(th):
        y = 46 + i * 68
        b += f'<rect x="380" y="{y - 20}" width="22" height="22" rx="5" fill="{c}"/>' + t(416, y - 2, n, 21, INK, 800) + t(416, y + 22, s, 16, MUT, 500)
    return svg(1000, 300, b, 'An example mix across the four themes. Keep posts about your business the smallest share.')


def mkt_enquiry():
    return steps([('Enquiry', ['DM, call, form', 'or walk-in']), ('Reply same day', ['ideally within', 'a few hours']), ('Ask first', ['goals, history,', 'what gets in the way']),
                  ('One next step', ['a free intro or a', '15 minute call']), ('Booked', ['through a link,', 'not back and forth'])], 'What happens in the hours after someone messages you decides whether they book.', h=200)


# ------------------------------------------------------------------ crash course series
PU = '#8E6AC8'


def table_fig(head, rows, widths, caption, colours=None, size=17):
    """A simple coloured table. rows = [[cells]]; colours = per row accent for the first cell."""
    b = ''; x = 0; rh = 50
    for k, (h, w) in enumerate(zip(head, widths)):
        b += box(x, 0, w - 6, 46, INK, r=10) + t(x + 14, 30, h, 17, '#fff', 800); x += w
    for i, r in enumerate(rows):
        x = 0; y = 54 + i * (rh + 6)
        for k, (c, w) in enumerate(zip(r, widths)):
            fill = (colours[i] if colours and k == 0 else (SOFT if i % 2 == 0 else '#F6F3EF'))
            b += box(x, y, w - 6, rh, fill, r=10)
            col = '#fff' if colours and k == 0 else INK
            b += t(x + 14, y + 32, c, size, col, 800 if k == 0 else 600); x += w
    return svg(sum(widths), 54 + len(rows) * (rh + 6), b, caption)


def cc_cycles():
    b = box(0, 0, 1000, 60, O, r=14) + t(20, 39, 'Macrocycle: 6 to 12 months, or up to an event', 21, '#fff', 800)
    cols = [BL, GR, PU]; names = ['Block 1: muscle', 'Block 2: strength', 'Block 3: peak']
    for i in range(3):
        x = i * 340
        b += box(x, 76, 320, 56, cols[i], r=12) + t(x + 16, 111, names[i], 19, '#fff', 800)
        for w in range(4):
            wx = x + w * 80
            b += box(wx, 146, 72, 46, SOFT if w < 3 else '#F6F3EF', r=10) + t(wx + 36, 175, f'Wk {i * 4 + w + 1}', 14, INK if w < 3 else MUT, 700, 'middle')
    b += t(0, 222, 'Mesocycles (blocks) of 3 to 6 weeks, each with one focus. Each week is a microcycle.', 16, MUT, 600)
    return svg(1000, 236, b, 'How the three time frames fit together. Example only: block lengths and focus change with the client.')


def cc_dials():
    b = ''; gx, gy, gw, gh = 70, 30, 880, 200
    b += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
    vol = [0.85, 0.75, 0.62, 0.5, 0.4, 0.3]; ints = [0.35, 0.45, 0.56, 0.68, 0.8, 0.9]
    def pts(v): return ' '.join(f'{gx + i * gw / 5},{gy + gh - x * gh}' for i, x in enumerate(v))
    b += f'<polyline points="{pts(vol)}" fill="none" stroke="{BL}" stroke-width="6" stroke-linejoin="round"/>'
    b += f'<polyline points="{pts(ints)}" fill="none" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>'
    b += t(gx + 10, gy + gh - 0.85 * gh - 14, 'Volume: sets and reps', 18, BL, 800)
    b += t(gx + gw, gy + gh - 0.9 * gh - 14, 'Intensity: how heavy', 18, O, 800, 'end')
    b += t(gx, gy + gh + 28, 'Start of block', 15, MUT, 600) + t(gx + gw, gy + gh + 28, 'End of block', 15, MUT, 600, 'end')
    return svg(1000, 270, b, 'The two main dials. In a classic strength block, volume comes down as the weights go up.')


def cc_deload():
    vals = [0.55, 0.65, 0.75, 0.85, 0.4, 0.62, 0.72, 0.82, 0.92, 0.45]
    b = ''; base = 230; bw = 82; gap = 14
    for i, v in enumerate(vals):
        x = 20 + i * (bw + gap); hh = v * 190; dl = i in (4, 9)
        b += box(x, base - hh, bw, hh, GR if dl else O, r=10)
        b += t(x + bw / 2, base + 26, f'Wk {i + 1}', 15, MUT, 700, 'middle')
        if dl: b += t(x + bw / 2, base - hh - 12, 'deload', 15, GR, 800, 'middle')
    return svg(1000, 270, b, 'Example of training stress across ten weeks. Each deload lets fatigue drop, and the next block starts a little higher.')


def cc_simple_plan():
    return steps([('Build', ['weeks 1 to 4', '8 to 12 reps']), ('Deload', ['week 5', 'about half the sets']),
                  ('Build again', ['weeks 6 to 9', '6 to 10 reps, heavier']), ('Deload', ['week 10', 'then reassess'])],
                 'A ten week plan for general strength and muscle.', h=190)


# RPE and RIR
def cc_rpe_scale():
    rows = [('10', '0', 'Couldn\'t do another rep', RD), ('9.5', '0', 'Maybe a little more weight, no more reps', RD), ('9', '1', 'One more rep left', O),
            ('8.5', '1 or 2', 'Maybe two left', O), ('8', '2', 'Two more reps left', O), ('7', '3', 'Three left, bar moving well', BL),
            ('5 to 6', '4 to 6', 'Warm up or technique work', GY)]
    b = t(14, 26, 'RPE', 18, INK, 800) + t(160, 26, 'RIR', 18, INK, 800) + t(300, 26, 'What it feels like', 18, INK, 800)
    for i, (r, q, d, c) in enumerate(rows):
        y = 40 + i * 50
        b += box(0, y, 130, 42, c, r=10) + t(65, y + 29, r, 21, '#fff', 800, 'middle')
        b += box(146, y, 130, 42, SOFT, r=10) + t(211, y + 29, q, 19, INK, 800, 'middle')
        b += t(300, y + 29, d, 18, INK, 600)
    return svg(1000, 40 + len(rows) * 50, b, 'The RIR based RPE scale for lifting. RPE 10 means no reps left in reserve; each point lower is roughly one more rep left.')


def cc_rpe_accuracy():
    b = ''; gx, gy, gw, gh = 90, 40, 860, 190
    b += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
    for i, (lab, err) in enumerate([('0 to 1 left', 0.35), ('2 to 3 left', 0.6), ('4 to 5 left', 0.85), ('6 plus left', 1.0)]):
        x = gx + 30 + i * 215; hh = err * gh
        b += box(x, gy + gh - hh, 150, hh, [GR, O, OD, RD][i], r=12) + t(x + 75, gy + gh + 28, lab, 16, INK, 700, 'middle')
    b += t(gx, 24, 'How far off guesses tend to be, by how close the set ended to failure', 17, INK, 800)
    b += t(gx + gw, gy + gh + 56, 'Reps actually left in reserve', 15, MUT, 600, 'end')
    return svg(1000, 300, b, 'The shape of the research, not exact values: people judge reps in reserve best when close to failure and get worse the further away they are.')


def cc_rpe_loads():
    rows = [('Warm up', '60 kg × 5, 80 kg × 3, 95 kg × 2', GY), ('Top set', '105 kg × 5 at RPE 8', O), ('Back off sets', '3 × 5 at about 95 kg (10% less)', BL)]
    b = ''
    for i, (n, s, c) in enumerate(rows):
        y = i * 72
        b += box(0, y, 230, 60, c, r=12) + t(18, y + 38, n, 20, '#fff', 800) + box(246, y, 754, 60, SOFT, r=12) + t(266, y + 38, s, 19, INK, 700)
    b += t(0, 240, 'If the top set felt like RPE 9.5, take a little more off the back off sets. If RPE 7, add a little.', 16, MUT, 600)
    return svg(1000, 252, b, 'Example: using a top set at a target RPE to set the day\'s working weight.')


def cc_srpe():
    b = box(0, 0, 300, 120, SOFT) + t(150, 52, 'Session RPE', 20, INK, 800, 'middle') + t(150, 92, '7', 38, O, 800, 'middle', H)
    b += t(330, 76, '×', 40, MUT, 700, 'middle')
    b += box(360, 0, 300, 120, SOFT) + t(510, 52, 'Minutes', 20, INK, 800, 'middle') + t(510, 92, '60', 38, O, 800, 'middle', H)
    b += t(690, 76, '=', 40, MUT, 700, 'middle')
    b += box(720, 0, 280, 120, O) + t(860, 52, 'Session load', 20, '#fff', 800, 'middle') + t(860, 92, '420', 38, '#fff', 800, 'middle', H)
    return svg(1000, 124, b, 'Example of session RPE: ask for one 0 to 10 rating about 30 minutes after the session and multiply by its length. Add up a week to track load.')


# Hypertrophy
def cc_volume():
    import math
    b = ''; gx, gy, gw, gh = 90, 30, 860, 210
    b += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/><line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
    pts = ' '.join(f'{gx + s / 30 * gw},{gy + gh - (1 - math.exp(-s / 9)) * gh * 0.95}' for s in range(0, 31))
    b += f'<rect x="{gx + 10 / 30 * gw}" y="{gy}" width="{10 / 30 * gw}" height="{gh}" fill="{SL}" opacity=".6"/>'
    b += f'<polyline points="{pts}" fill="none" stroke="{O}" stroke-width="6"/>'
    for s in (0, 5, 10, 15, 20, 25, 30):
        b += t(gx + s / 30 * gw, gy + gh + 26, str(s), 15, MUT, 600, 'middle')
    b += t(gx + 15 / 30 * gw, gy + 26, 'where most people do well', 16, OD, 800, 'middle')
    b += t(gx + gw / 2, gy + gh + 52, 'Hard sets per muscle per week', 16, INK, 700, 'middle')
    b += f'<text x="40" y="{gy + gh / 2}" font-size="16" font-weight="700" fill="{INK}" {F} transform="rotate(-90 40 {gy + gh / 2})" text-anchor="middle">Muscle growth</text>'
    return svg(1000, 300, b, 'The shape of the evidence: more weekly sets give more growth, with smaller returns as you add more. The curve is an illustration, not exact values.')


def cc_failure():
    zones = [('4 or more left', 'warm ups, technique, power', GY), ('2 to 3 left', 'most working sets', O), ('0 to 1 left', 'last set of safe exercises', RD)]
    b = ''; x = 0
    for i, (n, s, c) in enumerate(zones):
        w = [360, 360, 280][i]
        b += box(x, 0, w - 10, 92, c, r=14) + t(x + 18, 40, n, 22, '#fff', 800) + t(x + 18, 70, s, 16, '#fff', 600); x += w
    b += arrow(20, 128, 980, 128, INK) + t(20, 160, 'Further from failure', 16, MUT, 700) + t(980, 160, 'Closer to failure', 16, MUT, 700, 'end')
    return svg(1000, 172, b, 'How close to failure to take sets. Growth improves as sets get closer to failure, but true failure adds fatigue, so save it for safe exercises.')


def cc_reprange():
    b = ''; x0, x1 = 60, 940
    def X(v): return x0 + (v - 20) / 80 * (x1 - x0)
    b += f'<rect x="{X(30)}" y="40" width="{X(85) - X(30)}" height="54" rx="14" fill="{O}"/>' + t((X(30) + X(85)) / 2, 74, 'Muscle grows across this whole range when sets are hard', 18, '#fff', 800, 'middle')
    b += f'<rect x="{X(80)}" y="110" width="{X(100) - X(80)}" height="54" rx="14" fill="{BL}"/>' + t((X(80) + X(100)) / 2, 144, 'Best for max strength', 17, '#fff', 800, 'middle')
    for v in (20, 30, 40, 50, 60, 70, 80, 90, 100):
        b += t(X(v), 196, f'{v}%', 15, MUT, 600, 'middle')
    b += t((x0 + x1) / 2, 222, 'Load as a % of one rep max', 16, INK, 700, 'middle')
    return svg(1000, 232, b, 'Light and heavy loads build similar muscle if sets are taken close to failure. Heavier loads build more maximal strength.')


# Strength
def cc_strength_zones():
    return table_fig(['% of 1RM', 'Reps per set', 'Mainly builds'], [['90 to 100%', '1 to 3', 'max strength, skill with heavy loads'], ['80 to 90%', '3 to 6', 'strength'],
                     ['67 to 80%', '6 to 12', 'muscle and strength'], ['Below 67%', '12 plus', 'muscle and muscular endurance']], [220, 220, 560],
                     'A rough guide. Everyone\'s reps at a given percentage differ, so use RPE or RIR alongside percentages.', [RD, O, BL, GY])


def cc_ramp():
    sets = [('Bar', 20, 10), ('40%', 40, 5), ('60%', 60, 3), ('75%', 75, 2), ('85%', 85, 1), ('Work', 100, 5)]
    b = ''; base = 230
    for i, (n, v, r) in enumerate(sets):
        x = 20 + i * 162; hh = v * 1.9; last = i == len(sets) - 1
        b += box(x, base - hh, 140, hh, O if last else SL, r=12)
        b += t(x + 70, base - hh + 32, f'× {r}', 20, '#fff' if last else OD, 800, 'middle') + t(x + 70, base + 28, n, 16, INK, 700, 'middle')
    return svg(1000, 262, b, 'A warm up ramp before a heavy set. Reps drop as the weight climbs so the client arrives at the working set fresh.')


def cc_strength_progress():
    rows = [('Beginner', 'add weight most sessions', 'often 6 to 12 months', GR), ('Intermediate', 'add weight week to week', 'years', BL), ('Advanced', 'progress over a block', 'small gains, careful planning', PU)]
    return table_fig(['Level', 'How often they can progress', 'How long it lasts'], [[a, b2, c] for a, b2, c, _ in rows], [230, 420, 350],
                     'A rough guide to how strength progress slows. Lifting history, age and recovery change this a lot.', [c for *_, c in rows])


# Gen pop
def cc_guidelines():
    items = [('30+ min', 'moderate to vigorous activity on most days, 2.5+ hours a week', O), ('2+ days', 'muscle strengthening, all main muscle groups', BL),
             ('3+ days', 'functional activity for mobility, balance and coordination', GR), ('7 to 9 h', 'sleep for adults (7 to 8 h for 65 plus)', PU)]
    b = ''
    for i, (big, s, c) in enumerate(items):
        x = (i % 2) * 505; y = (i // 2) * 120
        b += box(x, y, 495, 108, c, r=14) + t(x + 22, y + 58, big, 34, '#fff', 800, font=H) + lines(x + 190, y + 46, wrap(s, 30), 16, '#fff', 600, gap=21)
    return svg(1000, 228, b, 'Australia\'s 24 hour movement guidelines for adults 18 to 64 and older adults 65 plus, released 2025. Also: break up long sitting and aim for 7,000+ steps if tracking.')


def wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + ([cur] if cur else [])


def cc_patterns():
    pats = [('Squat', 'goblet squat, leg press'), ('Hinge', 'deadlift, hip thrust'), ('Push', 'push up, press'), ('Pull', 'row, pulldown'),
            ('Lunge', 'split squat, step up'), ('Carry', 'farmer\'s walk')]
    b = ''
    for i, (n, ex) in enumerate(pats):
        x = (i % 3) * 336; y = (i // 3) * 110
        b += box(x, y, 322, 98, SOFT, O if i % 2 == 0 else BL) + t(x + 20, y + 44, n, 24, INK, 800, font=H) + t(x + 20, y + 74, ex, 16, MUT, 600)
    return svg(1000, 210, b, 'Six movement patterns. A week that covers all six works every main muscle group.')


def cc_genpop_week():
    days = [('Mon', 'Full body A', O), ('Tue', 'Walk 30 min', GR), ('Wed', 'Rest or walk', '#F6F3EF'), ('Thu', 'Full body B', O), ('Fri', 'Walk 30 min', GR), ('Sat', 'Sport or hike', BL), ('Sun', 'Rest', '#F6F3EF')]
    b = ''
    for i, (d, s, c) in enumerate(days):
        x = i * 143; dark = c not in ('#F6F3EF',)
        b += box(x, 0, 133, 120, c, r=12) + t(x + 66, 36, d, 18, '#fff' if dark else MUT, 800, 'middle')
        b += lines(x + 66, 72, wrap(s, 12), 15, '#fff' if dark else MUT, 600, 'middle', 19)
    return svg(1000, 124, b, 'Example week for a busy adult: two full body sessions, plus walking and something they enjoy. It meets the guidelines without living in the gym.')


# Older adults
def cc_older_priorities():
    items = [('Strength', ['legs and grip first', 'rise from a chair,', 'carry the shopping'], O), ('Power', ['move with intent', 'helps catch a trip'], BL),
             ('Balance', ['progress safely', 'single leg, stepping'], GR), ('Aerobic', ['walking, cycling', 'most days'], PU)]
    b = ''
    for i, (n, s, c) in enumerate(items):
        x = i * 252
        b += box(x, 0, 238, 170, c, r=14) + t(x + 20, 48, n, 24, '#fff', 800, font=H) + lines(x + 20, 88, s, 16, '#fff', 600, gap=24)
    return svg(1000, 172, b, 'Priorities for older clients. Strength and power fade fastest with age, and both can be trained back up at any age.')


def cc_older_tests():
    return table_fig(['Simple test', 'What it shows', 'Re-test'], [['30 second chair stand', 'leg strength', 'every 6 to 8 weeks'],
                     ['Timed up and go', 'mobility, falls risk', 'every 6 to 8 weeks'], ['Single leg stand', 'static balance', 'every 6 to 8 weeks'],
                     ['Grip strength', 'overall strength', 'every 3 months']], [330, 380, 290],
                     'Quick tests that need little equipment. Track the client against their own last result.', [O, BL, GR, PU])


def cc_older_progress():
    return steps([('Seated or supported', ['chair, rail or', 'wall nearby']), ('Standing, both feet', ['body weight', 'or light load']),
                  ('Load it', ['dumbbells, bands,', 'machines']), ('Single leg, power', ['step ups, lifting', 'with speed'])],
                 'Progress older clients by adding challenge one step at a time. Most can reach step 3 or 4.', h=190)


# Fat loss
def cc_energy_out():
    parts = [('Resting metabolism', 60, GY), ('NEAT: daily movement', 20, GR), ('Exercise', 10, O), ('Digesting food', 10, BL)]
    b = ''; x = 0
    for n, v, c in parts:
        w = v * 10
        b += f'<rect x="{x}" y="10" width="{w - 6}" height="80" rx="14" fill="{c}"/>' + t(x + 14, 58, f'{v}%' if v > 9 else '', 22, '#fff', 800)
        x += w
    y = 128
    for i, (n, v, c) in enumerate(parts):
        xx = (i % 2) * 500; yy = y + (i // 2) * 34
        b += f'<rect x="{xx}" y="{yy - 16}" width="20" height="20" rx="5" fill="{c}"/>' + t(xx + 32, yy, f'{n}, about {v}%', 17, INK, 700)
    return svg(1000, 190, b, 'Where a typical person\'s daily energy goes. Rough shares that vary a lot between people. Daily movement often matters more than the workouts themselves.')


def cc_fatloss_pillars():
    items = [('Eat a little less', 'a modest deficit they can keep', O), ('Keep lifting', 'protects muscle while dieting', BL), ('Move more every day', 'steps and less sitting', GR), ('Sleep and patience', 'weekly trends, not daily weigh ins', PU)]
    b = ''
    for i, (n, s, c) in enumerate(items):
        x = i * 252
        b += box(x, 0, 238, 140, c, r=14) + lines(x + 18, 44, wrap(n, 16), 21, '#fff', 800, gap=26) + lines(x + 18, 104, wrap(s, 24), 15, '#fff', 600, gap=19)
    return svg(1000, 142, b, 'The four parts of a fat loss plan a trainer can coach.')


def cc_trend():
    import math
    vals = [80 - 0.07 * d + 0.6 * math.sin(d * 1.7) + 0.35 * math.cos(d * 0.9) for d in range(42)]
    b = ''; gx, gy, gw, gh = 70, 20, 900, 200
    lo, hi = 76.5, 81.2
    def Y(v): return gy + gh - (v - lo) / (hi - lo) * gh
    for d, v in enumerate(vals):
        b += f'<circle cx="{gx + d * gw / 41}" cy="{Y(v)}" r="5" fill="{GY}"/>'
    avg = [sum(vals[max(0, d - 6):d + 1]) / len(vals[max(0, d - 6):d + 1]) for d in range(42)]
    b += f'<polyline points="{" ".join(f"{gx + d * gw / 41},{Y(v)}" for d, v in enumerate(avg))}" fill="none" stroke="{O}" stroke-width="6"/>'
    b += t(gx, gy + gh + 30, 'Day 1', 15, MUT, 600) + t(gx + gw, gy + gh + 30, 'Day 42', 15, MUT, 600, 'end')
    b += t(gx + gw, gy + 20, '7 day average', 17, O, 800, 'end') + t(gx + gw, gy + 42, 'daily weigh ins', 15, GY, 700, 'end')
    return svg(1000, 250, b, 'Example: daily weight bounces around with water and food. The 7 day average shows the real trend.')


# Scope
def cc_scope_zones():
    cols = [('Within scope', '#EAF6EF', GR, ['Screen clients with the APSS', 'Fitness tests in your training', 'Design and run exercise', 'programmes', 'Healthy eating info from the', 'Australian Dietary Guidelines', 'Goal setting and motivation']),
            ('With clearance or guidance', SOFT, O, ['Clients with a stable, managed', 'condition, with written', 'guidance from their doctor', 'or allied health practitioner', 'Return to training after', 'rehab is finished']),
            ('Refer on', '#FBECEA', RD, ['Diagnosing anything', 'Treating injuries', 'Rehab exercise on your own', 'Meal plans, diets for medical', 'conditions', 'Counselling'])]
    b = ''
    for i, (n, bg, c, ls) in enumerate(cols):
        x = i * 340
        b += box(x, 0, 326, 330, bg) + t(x + 20, 42, n, 21, c, 800, font=H) + lines(x + 20, 84, ls, 16, INK, 600, gap=33)
    return svg(1000, 330, b, 'A summary of a registered trainer\'s scope. Check the current AUSactive scope of practice for your registration category.')


def cc_referral():
    return steps([('Notice', ['a red flag, pain or', 'a question outside scope']), ('Pause', ['stop or modify', 'that part of training']),
                  ('Refer', ['GP, physio, APD', 'or psychologist']), ('Get guidance', ['written advice on', 'what is safe']), ('Train', ['within that advice,', 'keep notes'])],
                 'A simple referral loop. Keep a note of what you saw, who you referred to and what they advised.', h=200)


# Screening
def cc_apss_flow():
    b = box(0, 0, 300, 120, O) + lines(20, 44, ['Stage 1', '6 health questions'], 21, '#fff', 800, gap=30) + t(20, 104, 'everyone, compulsory', 15, '#FFF6EC', 600)
    b += arrow(306, 40, 370, 40, RD) + t(338, 30, 'yes', 16, RD, 800, 'middle')
    b += box(376, 0, 300, 90, '#FBECEA', RD) + lines(396, 38, ['Get guidance from a doctor', 'or allied health first'], 17, INK, 700, gap=24)
    b += arrow(150, 126, 150, 176, GR) + t(166, 160, 'all no', 16, GR, 800)
    b += box(0, 182, 300, 110, BL) + lines(20, 222, ['Question 7: weekly', 'activity'], 20, '#fff', 800, gap=28)
    b += arrow(306, 236, 370, 236, BL)
    b += box(376, 182, 300, 110, SOFT) + lines(396, 222, ['Stage 2: risk factors', 'with you, recommended'], 18, INK, 700, gap=26)
    b += arrow(682, 236, 746, 236, O)
    b += box(752, 182, 248, 110, SOFT) + lines(772, 222, ['Set intensity and', 'how to progress'], 18, INK, 700, gap=26)
    return svg(1000, 296, b, 'How the Adult Pre-Exercise Screening System (APSS version 2, 2019) flows. Higher intensity work has extra steps in the full system.')


def cc_intensity():
    return table_fig(['Intensity', '% of max heart rate', 'RPE (0 to 10)', 'Talk test'], [['Light', '40 to under 55%', '1 to 2', 'easy chat'], ['Moderate', '55 to under 70%', '3 to 4', 'can hold a conversation'],
                     ['Vigorous', '70 to under 90%', '5 to 6', 'hard to talk'], ['High', '90% and up', '7 plus', 'barely a word']], [210, 260, 200, 330],
                     'Intensity levels from the APSS. Max heart rate is estimated as 220 minus age, which can be well off for one person.', [GR, BL, O, RD])


# Retention
def cc_first90():
    b = f'<line x1="100" y1="90" x2="900" y2="90" stroke="{SL}" stroke-width="10" stroke-linecap="round"/>'
    pts = [('Day 1', ['welcome, induction,', 'a programme']), ('Week 1', ['check in: how', 'did it go?']), ('Week 3', ['first progress', 'check']),
           ('Week 6', ['review goals,', 'book a session']), ('Day 90', ['celebrate, set', 'the next goal'])]
    for i, (n, s) in enumerate(pts):
        x = 100 + i * 200
        b += f'<circle cx="{x}" cy="90" r="16" fill="{O}"/>' + t(x, 56, n, 19, INK, 800, 'middle') + lines(x, 136, s, 15, MUT, 600, 'middle', 19)
    return svg(1000, 176, b, 'Example touch points for a new member\'s first 90 days, when most members decide whether the gym is for them.')


def cc_churn():
    b = box(0, 0, 300, 120, SOFT) + t(150, 46, 'Cancelled this month', 17, INK, 800, 'middle') + t(150, 96, '12', 40, O, 800, 'middle', H)
    b += t(330, 76, '÷', 40, MUT, 700, 'middle')
    b += box(360, 0, 300, 120, SOFT) + t(510, 46, 'Members at the start', 17, INK, 800, 'middle') + t(510, 96, '400', 40, O, 800, 'middle', H)
    b += t(690, 76, '=', 40, MUT, 700, 'middle')
    b += box(720, 0, 280, 120, O) + t(860, 46, 'Monthly churn', 17, '#fff', 800, 'middle') + t(860, 96, '3%', 40, '#fff', 800, 'middle', H)
    return svg(1000, 124, b, 'Example: work out churn the same way every month so you can see the trend.')


def cc_at_risk():
    return table_fig(['Signal', 'What to do'], [['No visit in 14 days', 'a friendly personal message'], ['Visits halved this month', 'offer a programme review'],
                     ['Missed a payment', 'contact quickly and kindly'], ['Never booked a session', 'invite them to a free intro']], [400, 600],
                     'Example warning signs and a response for each. Act early, while the member is still deciding.', [O, O, RD, BL])


# Safety
def cc_incident_flow():
    return steps([('Help', ['first aid, call', '000 if needed']), ('Make safe', ['stop others', 'getting hurt']), ('Notify?', ['serious? tell your', 'regulator at once']),
                  ('Preserve', ['leave the scene', 'if notifiable']), ('Record', ['write it up,', 'keep 5+ years'])], 'What to do when something goes wrong. Write it down while it\'s fresh.', h=200)


def cc_risk_matrix():
    b = ''; labs = ['Rare', 'Possible', 'Likely']; sev = ['Minor', 'Moderate', 'Serious']
    cols = [[GR, GR, O], [GR, O, RD], [O, RD, RD]]
    for r in range(3):
        for c in range(3):
            x = 180 + c * 200; y = 20 + (2 - r) * 80
            b += box(x, y, 190, 70, cols[r][c], r=10)
    for i, l in enumerate(labs): b += t(275 + i * 200, 290, l, 17, INK, 700, 'middle')
    for i, s in enumerate(sev): b += t(166, 20 + (2 - i) * 80 + 42, s, 17, INK, 700, 'end')
    b += t(475, 318, 'How likely', 16, MUT, 700, 'middle') + t(10, 12, 'How bad', 16, MUT, 700)
    ex = [('Green: manage as usual', GR), ('Amber: add controls, watch it', O), ('Red: fix before use', RD)]
    for i, (s, c) in enumerate(ex):
        b += f'<rect x="810" y="{60 + i * 60}" width="22" height="22" rx="5" fill="{c}"/>' + lines(842, 78 + i * 60, wrap(s, 16), 15, INK, 700, gap=18)
    return svg(1000, 328, b, 'A simple risk matrix for equipment and areas of the gym. Rate each hazard, then deal with the reds first.')


# Hiring
def cc_relationship():
    rows = [('Control', 'you set hours and methods', 'they decide how and when'), ('Financial risk', 'paid either way', 'can profit or lose'),
            ('Equipment', 'your gym, your gear', 'their own'), ('Delegation', 'must do it themselves', 'can send someone else'),
            ('Clients', 'your members', 'their own client base')]
    b = t(260, 24, 'Points to employee', 17, BL, 800) + t(640, 24, 'Points to contractor', 17, O, 800)
    for i, (f, e1, c) in enumerate(rows):
        y = 40 + i * 58
        b += box(0, y, 240, 48, INK, r=10) + t(16, y + 31, f, 17, '#fff', 800)
        b += box(256, y, 364, 48, '#E8F0F8', r=10) + t(272, y + 31, e1, 16, INK, 600)
        b += box(636, y, 364, 48, SOFT, r=10) + t(652, y + 31, c, 16, INK, 600)
    return svg(1000, 40 + len(rows) * 58, b, 'Some of the factors in the whole of relationship test. No single factor decides it; the real working arrangement does.')


def cc_payday():
    b = f'<line x1="40" y1="80" x2="960" y2="80" stroke="{SL}" stroke-width="10" stroke-linecap="round"/>'
    b += f'<circle cx="80" cy="80" r="18" fill="{O}"/>' + t(80, 40, 'Payday', 19, INK, 800, 'middle') + t(80, 128, 'wages and super', 15, MUT, 600, 'middle') + t(80, 148, 'paid together', 15, MUT, 600, 'middle')
    b += f'<rect x="80" y="70" width="560" height="20" rx="10" fill="{O}" opacity=".35"/>'
    b += f'<circle cx="640" cy="80" r="18" fill="{GR}"/>' + t(640, 40, '7 business days', 19, INK, 800, 'middle') + t(640, 128, 'super must reach', 15, MUT, 600, 'middle') + t(640, 148, 'the fund', 15, MUT, 600, 'middle')
    return svg(1000, 160, b, 'Payday Super, from 1 July 2026: super is due each payday and must reach the employee\'s fund within 7 business days (20 for a new employee\'s first payment).')


# ------------------------------------------------------------------ crash course v2 (periodisation)
def cc_ff():
    import math
    b = ''; gx, gy, gw, gh = 70, 30, 880, 220
    b += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
    def series(f):
        return ' '.join(f'{gx + d / 40 * gw},{gy + gh - f(d) * gh}' for d in range(0, 41))
    fit = lambda d: 0.25 + 0.5 * (1 - math.exp(-d / 18))
    fat = lambda d: (0.15 + 0.45 * (1 - math.exp(-d / 6))) if d < 28 else (0.15 + 0.45 * (1 - math.exp(-28 / 6))) * math.exp(-(d - 28) / 3)
    perf = lambda d: 0.3 + 0.85 * (fit(d) - fat(d))
    b += f'<rect x="{gx + 28 / 40 * gw}" y="{gy}" width="{12 / 40 * gw}" height="{gh}" fill="#EAF6EF"/>' + t(gx + 34 / 40 * gw, gy + 22, 'deload', 16, GR, 800, 'middle')
    b += f'<polyline points="{series(fit)}" fill="none" stroke="{BL}" stroke-width="5"/>'
    b += f'<polyline points="{series(fat)}" fill="none" stroke="{RD}" stroke-width="5" stroke-dasharray="10 7"/>'
    b += f'<polyline points="{series(perf)}" fill="none" stroke="{O}" stroke-width="7"/>'
    b += t(gx + 6, gy + gh + 28, 'Start of block', 15, MUT, 600) + t(gx + gw, gy + gh + 28, 'After the deload', 15, MUT, 600, 'end')
    items = [('Fitness', BL), ('Fatigue', RD), ('What the client can show', O)]
    for i, (n, c) in enumerate(items):
        b += f'<rect x="{gx + i * 250}" y="{gy + gh + 46}" width="22" height="8" rx="4" fill="{c}"/>' + t(gx + 30 + i * 250, gy + gh + 56, n, 16, INK, 700)
    return svg(1000, 320, b, 'The fitness and fatigue idea. Hard training builds fitness slowly and fatigue quickly. When fatigue drops in a deload, the fitness underneath shows. An illustration, not real data.')


def cc_sra():
    import math
    b = ''; gx, gy, gw, gh = 70, 20, 880, 200; base = gy + gh * 0.72
    b += f'<line x1="{gx}" y1="{base}" x2="{gx + gw}" y2="{base}" stroke="{LINE}" stroke-width="2" stroke-dasharray="6 6"/>' + t(gx + gw, base + 22, 'starting level', 15, MUT, 700, 'end')
    def lvl(k, d):
        return k * 0.15 + (-0.25 * math.sin(math.pi * d / 45) if d < 45 else 0.15 * math.sin(math.pi * (d - 45) / 110))
    pts = []
    for k in range(3):
        for d in range(0, 101):
            pts.append(f'{gx + (k * 100 + d) / 300 * gw},{base - gh * lvl(k, d)}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{O}" stroke-width="6"/>'
    for k, lab in enumerate(['Session 1', 'Session 2', 'Session 3']):
        x = gx + k * 100 / 300 * gw; y = base - gh * k * 0.15
        b += f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>' + t(x + 4, y - 18, lab, 15, INK, 700)
    b += t(gx + 22 / 300 * gw, base + gh * 0.25 + 26, 'tired', 15, RD, 800, 'middle') + t(gx + 72 / 300 * gw, base + 26, 'recovered, a bit better', 15, GR, 800, 'middle')
    return svg(1000, 240, b, 'Stimulus, recovery, adaptation. Each session makes the client a bit worse for a while, then a bit better than before. The next session lands best near the top of the curve.')


def cc_volume_ramp():
    sets = [10, 12, 14, 16, 6]
    b = ''; base = 230
    for i, v in enumerate(sets):
        x = 40 + i * 190; hh = v * 11.5; dl = i == 4
        b += box(x, base - hh, 150, hh, GR if dl else O, r=12)
        b += t(x + 75, base - hh + 34, f'{v} sets', 20, '#fff', 800, 'middle') + t(x + 75, base + 28, 'Deload' if dl else f'Week {i + 1}', 16, INK, 700, 'middle')
    return svg(1000, 262, b, 'Example: weekly hard sets for one muscle across a 5 week block. Start near the low end of what works, add a little each week, then deload.')


def cc_dup_week():
    days = [('Monday', 'Heavy', '5 × 3 at RPE 8', RD), ('Wednesday', 'Moderate', '4 × 6 at RPE 7 to 8', O), ('Friday', 'Volume', '3 × 10 at RPE 7', BL)]
    b = ''
    for i, (d, n, s, c) in enumerate(days):
        x = i * 340
        b += box(x, 0, 326, 150, c, r=14) + t(x + 20, 40, d, 17, '#fff', 700) + t(x + 20, 86, n, 30, '#fff', 800, font=H) + t(x + 20, 126, s, 18, '#fff', 700)
    return svg(1000, 152, b, 'Daily undulating periodisation: the same lift trained three ways in one week. Here, a squat.')


def cc_year():
    blocks = [(0, 4, 'Build', O), (4, 5, 'D', GR), (5, 9, 'Build', O), (9, 10, 'D', GR), (10, 14, 'Strength', BL), (14, 15, 'D', GR), (15, 18, 'Peak', RD), (18, 20, 'Test', GY),
              (20, 24, 'Build', O), (24, 25, 'D', GR), (25, 29, 'Build', O), (29, 30, 'D', GR), (30, 34, 'Strength', BL), (34, 35, 'D', GR), (35, 38, 'Peak', RD), (38, 40, 'Test', GY),
              (40, 46, 'Maintain', PU), (46, 52, 'Restart', O)]
    b = ''
    for a, z, n, c in blocks:
        x = a / 52 * 1000; w = (z - a) / 52 * 1000
        b += f'<rect x="{x + 1}" y="10" width="{w - 2}" height="70" rx="8" fill="{c}"/>'
        if w > 34: b += t(x + w / 2, 52, n, 13 if w < 70 else 15, '#fff', 800, 'middle')
    for m, lab in enumerate(['Jan', 'Mar', 'May', 'Jul', 'Sep', 'Nov']):
        b += t(m * 2 * 1000 / 12 + 4, 106, lab, 15, MUT, 700)
    return svg(1000, 116, b, 'Example year for a recreational lifter with two strength tests. The short green blocks are deload weeks. The plan is a guide and gets rewritten as life happens.')


# ------------------------------------------------------------------ crash course v2 (RPE, muscle, strength)
def cc_repspeed():
    sp = [1.0, 0.97, 0.93, 0.88, 0.82, 0.74, 0.64, 0.5]
    b = ''; base = 220
    for i, v in enumerate(sp):
        x = 40 + i * 118; hh = v * 180; rir = len(sp) - 1 - i
        c = GR if rir >= 4 else O if rir >= 2 else RD
        b += box(x, base - hh, 96, hh, c, r=10) + t(x + 48, base + 26, f'Rep {i + 1}', 15, INK, 700, 'middle')
        b += t(x + 48, base - hh + 28, f'{rir} left', 15, '#fff', 800, 'middle')
    return svg(1000, 252, b, 'How rep speed slows through a hard set. When reps slow down clearly, the client is usually within 2 or 3 reps of failure. An illustration, not exact values.')


def cc_cr10():
    return table_fig(['Rating', 'How it feels', 'Talk test'], [['0 to 1', 'resting, very easy', 'sing'], ['2 to 3', 'easy, warm up pace', 'full conversation'],
                     ['4 to 5', 'moderate, breathing harder', 'sentences'], ['6 to 7', 'hard, uncomfortable', 'a few words'], ['8 to 9', 'very hard', 'a word or two'], ['10', 'maximal', 'nothing']],
                     [180, 480, 340], 'A 0 to 10 effort scale for cardio and whole sessions (based on the Borg CR10 scale).', [GR, GR, BL, O, RD, RD])


def cc_autoreg():
    return steps([('Plan', ['5 reps at', 'RPE 8']), ('Warm up', ['ramp to the', 'first set']), ('Rate', ['first set felt', 'like RPE 9']), ('Adjust', ['take 2.5 to 5%', 'off next set']), ('Record', ['load, reps', 'and RPE'])],
                 'Autoregulation in one session: the plan sets the target effort, and today\'s performance sets the load.', h=190)


def cc_muscle_map():
    rows = [('Chest', 'bench press, push up, fly', 10, 16), ('Back', 'row, pulldown, pull up', 10, 18), ('Shoulders (side)', 'lateral raise, overhead press', 8, 16),
            ('Quads', 'squat, leg press, split squat', 8, 16), ('Hamstrings', 'RDL, leg curl', 6, 12), ('Glutes', 'hip thrust, squat, lunge', 6, 14), ('Arms', 'curls, pushdowns, presses', 6, 14)]
    b = t(0, 22, 'Muscle', 17, INK, 800) + t(220, 22, 'Examples', 17, INK, 800) + t(640, 22, 'Typical hard sets a week', 17, INK, 800)
    for i, (m, ex, lo, hi) in enumerate(rows):
        y = 38 + i * 46
        b += t(0, y + 26, m, 17, INK, 800) + t(220, y + 26, ex, 15, MUT, 600)
        x0 = 640 + lo * 16; w = (hi - lo) * 16
        b += f'<rect x="640" y="{y + 12}" width="320" height="18" rx="9" fill="{SL}"/><rect x="{x0}" y="{y + 12}" width="{w}" height="18" rx="9" fill="{O}"/>'
        b += t(x0 + w + 6 if x0 + w < 930 else x0 - 6, y + 27, f'{lo} to {hi}', 14, INK, 800, 'start' if x0 + w < 930 else 'end')
    return svg(1000, 38 + len(rows) * 46, b, 'Rough starting ranges for trained clients, counting compound lifts toward the main muscles they train. Beginners need less.')


def cc_split_compare():
    rows = [['Full body, 3 days', 'each muscle 3 times', 'beginners, busy clients'], ['Upper and lower, 4 days', 'each muscle 2 times', 'most intermediates'],
            ['Push, pull, legs, 3 to 6 days', '1 to 2 times', 'clients who like longer sessions'], ['Body part split, 5 days', 'once', 'advanced, lots of time']]
    return table_fig(['Split', 'Frequency per muscle', 'Suits'], rows, [360, 300, 340], 'Common training splits. Any of them works when weekly hard sets and effort are right.', [O, O, BL, GY], size=15)


def cc_lengthened():
    b = box(0, 0, 490, 150, SOFT) + t(20, 40, 'Full range or the stretched end', 19, INK, 800) + lines(20, 76, ['deep squats, full RDLs,', 'incline curls, overhead extensions,', 'deficit push ups'], 16, MUT, 600, gap=22)
    b += box(510, 0, 490, 150, '#F6F3EF') + t(530, 40, 'Short end only', 19, INK, 800) + lines(530, 76, ['quarter squats, top half curls,', 'partial pulldowns'], 16, MUT, 600, gap=22)
    b += t(20, 180, 'Research so far favours training through a full range, especially the stretched position.', 16, OD, 800)
    return svg(1000, 190, b, 'Range of motion. Training at longer muscle lengths looks helpful for growth; shortened partials alone look less effective.')


def cc_1rm_methods():
    return table_fig(['Method', 'How', 'Good for'], [['True 1RM test', 'work up to one max single', 'experienced lifters, competitions'], ['Rep max test', 'heaviest weight for 3 or 5 good reps', 'most clients'],
                     ['Estimated from a set', 'a set of 3 to 8 plus its RPE', 'regular tracking'], ['Same weight, more reps', 'repeat a set from last block', 'beginners, older clients']],
                     [270, 380, 350], 'Ways to measure strength. Pick one and repeat it the same way every time.', [RD, O, BL, GR], size=15)


def cc_bar_path():
    b = ''
    for i, (n, ps) in enumerate([('Squat', ['brace before', 'each rep', 'knees track', 'over toes', 'bar over', 'mid foot']), ('Bench', ['shoulder blades', 'pinned', 'feet planted', 'bar to lower', 'chest']), ('Deadlift', ['bar close', 'to legs', 'push the floor', 'away', 'hips and shoulders', 'rise together'])]):
        x = i * 337
        b += box(x, 0, 326, 190, SOFT, [O, BL, GR][i]) + t(x + 20, 40, n, 24, INK, 800, font=H) + lines(x + 20, 74, ps, 15, MUT, 600, gap=20)
    return svg(1000, 192, b, 'A few technique cues per lift. Pick one cue at a time; too many cues at once make lifts worse.')


# ------------------------------------------------------------------ crash course v2 (gen pop, older, fat loss)
def cc_assess():
    rows = [['Squat to a box', 'depth, knees, balance', 'goblet squat or box squat'], ['Hip hinge with a dowel', 'back stays flat', 'RDL or kettlebell deadlift'],
            ['Push up (or incline)', 'body stays straight', 'press variation and load'], ['Row or band pull', 'shoulder blades move', 'row variation'],
            ['Split squat', 'balance, knee control', 'lunge or step up height'], ['Carry 20 m', 'posture, grip', 'carry weight']]
    return table_fig(['Movement', 'Watch for', 'Tells you'], rows, [300, 330, 370], 'A simple movement check for a first session. Keep it short, positive and practical.', [O, O, BL, BL, GR, GR], size=15)


def cc_habit():
    return steps([('Cue', ['same time,', 'same place']), ('Routine', ['a session they', 'can finish']), ('Reward', ['progress shown,', 'praise, fun']), ('Repeat', ['weeks become', 'a habit'])],
                 'How a training habit forms. Make the cue obvious, the session doable and the reward clear.', h=190)


def cc_dropout():
    import math
    b = ''; gx, gy, gw, gh = 70, 20, 880, 200
    b += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
    p1 = ' '.join(f'{gx + m / 12 * gw},{gy + gh - (0.15 + 0.85 * math.exp(-m / 3.2)) * gh}' for m in [x / 4 for x in range(49)])
    p2 = ' '.join(f'{gx + m / 12 * gw},{gy + gh - (0.45 + 0.55 * math.exp(-m / 3.5)) * gh}' for m in [x / 4 for x in range(49)])
    b += f'<polyline points="{p1}" fill="none" stroke="{GY}" stroke-width="5" stroke-dasharray="10 7"/><polyline points="{p2}" fill="none" stroke="{O}" stroke-width="6"/>'
    for m in (0, 3, 6, 9, 12): b += t(gx + m / 12 * gw, gy + gh + 26, f'{m} mo', 15, MUT, 600, 'middle')
    b += t(gx + gw, gy + gh * 0.45 - 8, 'with support, a plan, early wins', 16, O, 800, 'end') + t(gx + gw, gy + gh * 0.82 - 8, 'left alone', 16, GY, 800, 'end')
    return svg(1000, 250, b, 'The shape of the problem: many new exercisers stop within the first few months. Support early on changes the curve. An illustration, not exact data.')


def cc_sit_stand():
    return table_fig(['Age', 'Below average', 'Average range', 'Above average'], [['60 to 64', 'under 12', '12 to 17', 'over 17'], ['65 to 69', 'under 11', '11 to 16', 'over 16'],
                     ['70 to 74', 'under 10', '10 to 15', 'over 15'], ['75 to 79', 'under 10', '10 to 15', 'over 15'], ['80 to 84', 'under 9', '9 to 14', 'over 14']],
                     [180, 260, 280, 280], '30 second chair stand, women (men usually score 1 to 2 more). Ranges from the Senior Fitness Test. Use them as a rough guide and track the client against themselves.', [BL, BL, BL, BL, BL], size=15)


def cc_balance_ladder():
    return steps([('Feet together', ['hands near', 'a rail']), ('Semi tandem', ['one foot half', 'in front']), ('Tandem', ['heel to toe']), ('One leg', ['then eyes', 'closed briefly']), ('Moving', ['stepping, turning,', 'reaching'])],
                 'A balance progression. Move on when the client can hold each stage steadily for about 30 seconds, always with support within reach.', h=190, colour=GR)


def cc_older_session():
    rows = [['Warm up', '8 to 10 min', 'walk or bike, sit to stands, arm circles'], ['Strength', '20 min', 'leg press, row, step up, chest press'], ['Power', '5 min', 'fast sit to stand, light ball throws'],
            ['Balance', '5 to 10 min', 'ladder level that suits them'], ['Floor practice', '3 min', 'down to the floor and back up'], ['Cool down', '5 min', 'easy walk, stretches they enjoy']]
    return table_fig(['Part', 'Time', 'Examples'], rows, [230, 200, 570], 'A 50 to 60 minute session for an older client.', [GY, O, BL, GR, PU, GY], size=15)


def cc_deficit():
    return table_fig(['Rate of loss', 'Per week (80 kg client)', 'Notes'], [['0.25 to 0.5%', '0.2 to 0.4 kg', 'easy to keep, best for lean or older clients'], ['0.5 to 1%', '0.4 to 0.8 kg', 'a good target for most'],
                     ['over 1%', 'over 0.8 kg', 'harder to keep, more muscle loss risk']], [250, 320, 430], 'Rates of weight loss as a share of body weight. Slower is usually easier to keep up.', [GR, O, RD], size=15)


def cc_plate():
    b = f'<circle cx="250" cy="150" r="140" fill="{SOFT}" stroke="{LINE}" stroke-width="3"/>'
    b += f'<path d="M250 150 L250 10 A140 140 0 0 1 250 290 Z" fill="{GR}"/>'
    b += f'<path d="M250 150 L250 290 A140 140 0 0 1 110 150 Z" fill="{O}"/>'
    b += f'<path d="M250 150 L110 150 A140 140 0 0 1 250 10 Z" fill="{BL}"/>'
    b += t(330, 156, 'Veg, salad', 18, '#fff', 800, 'middle') + t(196, 214, 'Protein', 17, '#fff', 800, 'middle') + t(196, 100, 'Carbs', 17, '#fff', 800, 'middle')
    b += lines(450, 60, ['Half the plate vegetables or salad', 'A quarter lean protein', 'A quarter wholegrain carbs or starchy veg', 'A little healthy fat', 'Water as the main drink'], 18, INK, 700, gap=40)
    return svg(1000, 300, b, 'A simple plate guide, in line with the Australian Dietary Guidelines. General information, not a meal plan.')


def cc_steps_ramp():
    vals = [4200, 5000, 5800, 6500, 7200, 8000]
    b = ''; base = 230
    for i, v in enumerate(vals):
        x = 40 + i * 158; hh = v / 8000 * 190
        b += box(x, base - hh, 128, hh, GR, r=12) + t(x + 64, base - hh + 30, f'{v:,}', 18, '#fff', 800, 'middle') + t(x + 64, base + 26, 'Now' if i == 0 else f'Week {i * 2}', 15, INK, 700, 'middle')
    return svg(1000, 262, b, 'Example: raising a daily step average gradually over 10 weeks. Each step up is small enough to stick.')


# ------------------------------------------------------------------ crash course v2 (scope, screening, gyms)
def cc_referral_list():
    rows = [['GP', 'new symptoms, clearance, medications, anything unclear'], ['Physiotherapist', 'injuries, pain, rehab'], ['Accredited Exercise Physiologist', 'exercise for medical conditions and injuries'],
            ['Accredited Practising Dietitian', 'meal plans, medical nutrition, disordered eating'], ['Psychologist', 'mental health, disordered eating, big life stress'], ['Podiatrist', 'feet, footwear, lower leg pain']]
    return table_fig(['Who', 'Refer for'], rows, [400, 600], 'Who to refer to. Build a short list of local professionals you trust.', [RD, BL, BL, GR, PU, GY], size=15)


def cc_red_flags():
    rows = [['Chest pain, pressure or tightness', 'stop, call 000 if severe or ongoing'], ['Fainting, dizziness, confusion', 'stop, sit or lie them down, get help'],
            ['Unusual breathlessness', 'stop, assess, refer'], ['New numbness, tingling, weakness', 'stop that exercise, refer'], ['Sharp or worsening joint pain', 'stop or modify, refer if it persists'],
            ['Unexplained weight loss, night pain, fevers', 'refer to their GP']]
    return table_fig(['Warning sign', 'What to do'], rows, [480, 520], 'Warning signs that mean stop and refer. If in doubt, stop.', [RD, RD, O, O, O, BL], size=15)


def cc_q7():
    b = box(0, 0, 300, 120, SOFT) + t(150, 46, 'Moderate minutes', 17, INK, 800, 'middle') + t(150, 96, '90', 40, BL, 800, 'middle', H)
    b += t(330, 76, '+', 40, MUT, 700, 'middle')
    b += box(360, 0, 300, 120, SOFT) + t(510, 46, 'Vigorous minutes × 2', 17, INK, 800, 'middle') + t(510, 96, '30 × 2', 40, O, 800, 'middle', H)
    b += t(690, 76, '=', 40, MUT, 700, 'middle')
    b += box(720, 0, 280, 120, GR) + t(860, 46, 'Weighted total', 17, '#fff', 800, 'middle') + t(860, 96, '150', 40, '#fff', 800, 'middle', H)
    return svg(1000, 124, b, 'Question 7 example: vigorous minutes count double. Under 150 weighted minutes a week means start light to moderate and build up.')


def cc_ltv():
    b = box(0, 0, 300, 120, SOFT) + t(150, 46, 'Monthly fee', 17, INK, 800, 'middle') + t(150, 96, '$70', 40, O, 800, 'middle', H)
    b += t(330, 76, '×', 40, MUT, 700, 'middle')
    b += box(360, 0, 300, 120, SOFT) + t(510, 46, 'Average months stayed', 17, INK, 800, 'middle') + t(510, 96, '14', 40, O, 800, 'middle', H)
    b += t(690, 76, '=', 40, MUT, 700, 'middle')
    b += box(720, 0, 280, 120, O) + t(860, 46, 'Value of a member', 17, '#fff', 800, 'middle') + t(860, 96, '$980', 40, '#fff', 800, 'middle', H)
    return svg(1000, 124, b, 'Example: a member\'s lifetime value. Keeping members 3 months longer on average is worth $210 each here.')


def cc_survival():
    import math
    b = ''; gx, gy, gw, gh = 80, 20, 870, 200
    b += f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{LINE}" stroke-width="2"/>'
    for rate, c, lab, dy in [(0.05, GY, '5% monthly churn', 30), (0.03, O, '3% monthly churn', -16)]:
        pts = ' '.join(f'{gx + m / 24 * gw},{gy + gh - (1 - rate) ** m * gh}' for m in range(25))
        b += f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="6"/>'
        b += t(gx + gw * 0.62, gy + gh - (1 - rate) ** 15 * gh + dy, f'{lab}: {round(100 * (1 - rate) ** 24)}% left after 2 years', 16, c, 800, 'middle')
    for m in (0, 6, 12, 18, 24): b += t(gx + m / 24 * gw, gy + gh + 26, f'{m} mo', 15, MUT, 600, 'middle')
    return svg(1000, 250, b, 'Of 100 members who join together, how many are left after 2 years at two churn rates. Small monthly differences add up.')


def cc_hierarchy():
    lv = [('Eliminate', 'remove the hazard', GR), ('Substitute', 'swap for something safer', GR), ('Isolate', 'separate people from it', BL), ('Engineering', 'safety bars, guards, mats', BL), ('Admin', 'rules, signs, training', O), ('PPE', 'gloves, shoes', RD)]
    b = ''
    for i, (n, sd, c) in enumerate(lv):
        w = 1000 - i * 90; x = i * 45; y = i * 46
        b += f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="10" fill="{c}"/>' + t(x + 18, y + 27, n, 18, '#fff', 800) + t(x + w - 18, y + 27, sd, 16, '#fff', 600, 'end')
    return svg(1000, 276, b, 'The hierarchy of controls. Work from the top: the higher the control, the better it protects people.')


def cc_inspect():
    rows = [['Daily', 'walkways clear, spills, cables, broken equipment tagged out, first aid kit', 'staff on shift'], ['Weekly', 'cables, pins, pulleys, upholstery, bolts on racks and benches', 'manager or nominated staff'],
            ['Monthly', 'AED status light and pads, emergency lights, signage, extinguishers visible', 'manager'], ['As the maker says', 'servicing of cardio and plate loaded machines', 'qualified technician']]
    return table_fig(['When', 'Check', 'Who'], rows, [200, 560, 240], 'An example inspection schedule. Log every check and every fix.', [O, O, BL, GY], size=15)


def cc_pt_models():
    rows = [['Employee PT', 'gym sets hours and prices; pays award wages and super', 'gym keeps session income'], ['Rent paying PT', 'own business; pays the gym a weekly fee', 'PT keeps session income'],
            ['Commission split', 'PT runs sessions, gym takes a share', 'depends on the real arrangement']]
    return table_fig(['Model', 'How it works', 'Income'], rows, [240, 470, 290], 'Common ways gyms work with trainers. How it works day to day decides the legal relationship.', [BL, O, PU], size=15)


def cc_hiring_steps():
    return steps([('Decide', ['employee or', 'contractor']), ('Advertise', ['role, pay,', 'requirements']), ('Check', ['registration, first', 'aid, insurance']), ('Paperwork', ['contract, Fair Work', 'statements, TFN']), ('Induct', ['safety, systems,', 'expectations'])],
                 'Bringing on a trainer. Each step is covered in this guide.', h=190)


FIGS = {k: v for k, v in globals().items() if k.startswith(('program_', 'nutri_', 'start_', 'mkt_', 'cc_')) and callable(v)}
