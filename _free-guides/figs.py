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


FIGS = {k: v for k, v in globals().items() if k.startswith(('program_', 'nutri_', 'start_', 'mkt_')) and callable(v)}
