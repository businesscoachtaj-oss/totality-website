# merch/designs/src/tali_designs.py: Totality
# ADDED (4 Dec 2026, Taj: "make some of our own with Tali and everything"): tee designs built around
# the 3D Tali renders (affiliate kit). Never the wink-hip pose (Taj, 4 Dec: "Not this one ever").
# Each Tali gets a thick bone outline so her dark limbs read on a black shirt. Lettering is
# outlined from open licence fonts. Previews only until Taj approves.
import io, os, math
import cairosvg
from PIL import Image, ImageFilter, ImageChops
from designlib import text_d, arc_text_d, lettering, svg, star, halftone, text_width

HERE = os.path.dirname(os.path.abspath(__file__))
TALI = '/home/claude/totality-website-mock/affiliate-kit/tali/3d'
OUT = os.path.join(HERE, '..', 'tali')
OR, PU, BL, BONE, INK, RED = '#ED8008', '#6C3483', '#1565A0', '#F4E9D8', '#141414', '#D8432B'
W, H = 1200, 1600

def render(body, defs=''):
    png = cairosvg.svg2png(bytestring=svg(body, defs).encode(), output_width=W, output_height=H)
    return Image.open(io.BytesIO(png)).convert('RGBA')

def tali(name, height, outline=10, colour=BONE):
    im = Image.open(os.path.join(TALI, f'tali-3d-{name}.png')).convert('RGBA')
    im = im.crop(im.getbbox())
    k = height / im.height
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    pad = outline + 4
    big = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    big.alpha_composite(im, (pad, pad))
    a = big.getchannel('A').point(lambda v: 255 if v > 40 else 0)
    ring = a.filter(ImageFilter.MaxFilter(outline * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
    base = Image.new('RGBA', big.size, colour); base.putalpha(ring)
    base.alpha_composite(big)
    return base

def place(canvas, im, cx, top):
    canvas.alpha_composite(im, (round(cx - im.width / 2), round(top)))

def fit(font_, s, size, maxw, tracking=0):
    w = text_width(font_, s, size, tracking)
    return size if w <= maxw else size * maxw / w

def wordmark(y, size=34, fill=BONE):
    return lettering(text_d('ArchivoBlack-Regular', 'TOTALITY', size, W / 2, y, tracking=size * 0.35), fill)

def save(name, im):
    os.makedirs(OUT, exist_ok=True)
    im.save(os.path.join(OUT, f'{name}.png'))
    prev = Image.new('RGBA', im.size, (18, 18, 18, 255)); prev.alpha_composite(im)
    prev.convert('RGB').resize((600, 800), Image.LANCZOS).save(os.path.join(OUT, f'{name}-preview.jpg'), quality=88)
    print('ok', name)

# 1. Tali Wants You (old recruiting poster, public domain idea; our own layout)
def wants_you():
    body = (f'<rect x="90" y="70" width="1020" height="1430" rx="18" fill="{BONE}"/>'
            f'<rect x="120" y="100" width="960" height="1370" rx="10" fill="none" stroke="{INK}" stroke-width="6"/>'
            + lettering(text_d('AlfaSlabOne-Regular', 'TALI', 110, W / 2, 250, tracking=8), OR, INK, 10)
            + lettering(text_d('AlfaSlabOne-Regular', 'WANTS YOU', fit('AlfaSlabOne-Regular', 'WANTS YOU', 150, 840, 2), W / 2, 400, tracking=2), BL, INK, 10))
    foot = (lettering(text_d('AlfaSlabOne-Regular', 'FOR ONE MORE REP', fit('AlfaSlabOne-Regular', 'FOR ONE MORE REP', 92, 840, 2), W / 2, 1385, tracking=2), RED, INK, 8)
            + f'<rect x="300" y="1418" width="600" height="6" fill="{INK}"/>' + wordmark(1460, 28, INK))
    c = render(body)
    place(c, tali('point-close', 860, 6, INK), W / 2, 440)
    c.alpha_composite(render(f'<rect x="120" y="1290" width="960" height="180" fill="{BONE}"/>' + foot))
    return c

# 2. Do Not Disturb door hanger
def do_not_disturb():
    hanger = (f'<path d="M260 60 H940 Q990 60 990 110 V1490 Q990 1540 940 1540 H260 Q210 1540 210 1490 V110 Q210 60 260 60 Z" fill="{PU}"/>'
              f'<circle cx="600" cy="230" r="105" fill="#000" />'
              f'<path d="M600 125 A105 105 0 0 1 705 230" fill="none" stroke="{OR}" stroke-width="10"/>')
    txt = (lettering(text_d('ArchivoBlack-Regular', 'DO NOT', 118, W / 2, 470), BONE)
           + lettering(text_d('ArchivoBlack-Regular', 'DISTURB', 118, W / 2, 600), OR)
           + lettering(text_d('ArchivoBlack-Regular', 'RECOVERY IN PROGRESS', 50, W / 2, 1440, tracking=3), BONE))
    # punch the hole through
    c = render(hanger)
    hole = render(f'<circle cx="600" cy="230" r="95" fill="#fff"/>').getchannel('A')
    a = ImageChops.subtract(c.getchannel('A'), hole); c.putalpha(a)
    c.alpha_composite(render(f'<path d="M600 135 A95 95 0 0 1 695 230" fill="none" stroke="{OR}" stroke-width="10"/>' + txt))
    place(c, tali('beanbag', 720, 8), W / 2, 650)
    return c

# 3. Overthinking my programme
def overthinking():
    words = [('SETS?', 260, 190, -8, OR), ('REPS?', 920, 170, 7, BL), ('RPE 8?', 960, 420, -5, OR),
             ('DELOAD??', 250, 430, 6, PU), ('MORE VOLUME?', 330, 660, -4, BL), ('CARDIO?!', 930, 650, 5, RED)]
    body = ''
    for s, x, y, rot, col in words:
        d = text_d('Bangers-Regular', s, 86, 0, 0)
        w = text_width('Bangers-Regular', s, 86) + 70
        body += (f'<g transform="translate({x},{y}) rotate({rot})">'
                 f'<rect x="{-w/2}" y="-78" width="{w}" height="104" rx="52" fill="{BONE}" stroke="{INK}" stroke-width="6"/>'
                 + lettering(d, col) + '</g>')
    # thought bubble dots leading to Tali's head
    for (x, y, r) in [(600, 470, 22), (615, 540, 15), (628, 595, 10)]:
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BONE}" stroke="{INK}" stroke-width="4"/>'
    foot = (lettering(text_d('ArchivoBlack-Regular', 'OVERTHINKING', 104, W / 2, 1450), BONE, INK, 6)
            + lettering(text_d('ArchivoBlack-Regular', 'MY PROGRAMME', 74, W / 2, 1545, tracking=4), OR))
    c = render(body)
    place(c, tali('thinking', 760, 8), W / 2 + 30, 610)
    c.alpha_composite(render(foot))
    return c

# 4. Peace, Love & Protein (70s)
def peace_love():
    rays = ''
    for i, col in enumerate([PU, BL, OR, '#F2B33D']):
        r = 560 - i * 70
        rays += f'<path d="M{600-r} 1150 A{r} {r} 0 0 1 {600+r} 1150 Z" fill="{col}"/>'
    top = (lettering(arc_text_d('Shrikhand-Regular', 'PEACE, LOVE', 120, 600, 1150, 700, tracking=4), BONE, INK, 12, INK, 8, 8))
    foot = (lettering(text_d('Shrikhand-Regular', '& Protein', 150, W / 2, 1380), OR, INK, 12, INK, 8, 8)
            + wordmark(1500, 32))
    c = render(rays + top)
    place(c, tali('peace', 700, 8), W / 2, 470)
    c.alpha_composite(render(foot))
    return c

# 5. Low battery
def low_battery():
    bat = (f'<rect x="250" y="140" width="640" height="300" rx="40" fill="none" stroke="{BONE}" stroke-width="26"/>'
           f'<rect x="900" y="230" width="50" height="120" rx="14" fill="{BONE}"/>'
           f'<rect x="290" y="180" width="110" height="220" rx="14" fill="{RED}"/>'
           + lettering(text_d('ArchivoBlack-Regular', '3%', 120, 650, 335), BONE))
    foot = (lettering(text_d('ArchivoBlack-Regular', 'SOCIAL BATTERY', fit('ArchivoBlack-Regular', 'SOCIAL BATTERY', 130, 1060), W / 2, 1290), OR, INK, 8)
            + lettering(text_d('ArchivoBlack-Regular', 'CRITICALLY LOW', fit('ArchivoBlack-Regular', 'CRITICALLY LOW', 104, 1000), W / 2, 1420), BONE, INK, 8)
            + wordmark(1525, 30))
    c = render(bat)
    place(c, tali('rug', 640, 8), W / 2, 520)
    c.alpha_composite(render(foot))
    return c

# 6. Form check: approved
def approved():
    top = (lettering(text_d('ArchivoBlack-Regular', 'FORM CHECK', 120, W / 2, 190, tracking=4), BONE))
    stamp_t = text_d('AlfaSlabOne-Regular', 'APPROVED', 120, 0, 40)
    stamp = (f'<g transform="translate(600,1250) rotate(-12)">'
             f'<rect x="-380" y="-110" width="760" height="200" rx="26" fill="none" stroke="{RED}" stroke-width="18"/>'
             f'<rect x="-352" y="-84" width="704" height="148" rx="14" fill="none" stroke="{RED}" stroke-width="6"/>'
             + lettering(stamp_t, RED) + '</g>')
    foot = wordmark(1520, 30)
    c = render(top)
    place(c, tali('thumbs-full', 1060, 8), W / 2 - 160, 250)
    s = render(stamp)
    # rubber stamp texture: knock out speckles
    import random
    rnd = random.Random(4)
    noise = Image.new('L', (W, H)); noise.putdata([255 if rnd.random() > 0.16 else 0 for _ in range(W * H)])
    noise = noise.filter(ImageFilter.GaussianBlur(0.8)).point(lambda v: 255 if v > 120 else 0)
    s.putalpha(ImageChops.multiply(s.getchannel('A'), noise))
    c.alpha_composite(s)
    c.alpha_composite(render(foot))
    return c

if __name__ == '__main__':
    for name, fn in [('tali-wants-you', wants_you), ('tali-do-not-disturb', do_not_disturb), ('tali-overthinking', overthinking),
                     ('tali-peace-love-protein', peace_love), ('tali-low-battery', low_battery), ('tali-form-check', approved)]:
        save(name, fn())
