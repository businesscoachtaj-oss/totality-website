# merch/designs/src/process_chatgpt.py: Totality
# ADDED (4 Dec 2026, Taj: "Love those"): print files for the designs made with ChatGPT on 4 Dec
# (merch/designs/raw). They already have transparent backgrounds, so they print on any dark
# garment. Creation of Gains has arms cut off by the left and right edges of the artwork, so
# those edges dissolve into the shirt with a grainy fade (whole pixels only, no
# half-transparent ones, which print badly with DTG).
import os, random
from PIL import Image, ImageFilter
from render import fit_print, TEE

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'raw')
OUT = os.path.join(HERE, '..')

NAMES = ['we-can-lift-it', 'creation-of-gains', 'thinking-about-leg-day', 'great-wave-of-gains',
         'vitruvian-lifter', 'ring-of-gyges', 'icarus', 'drop-bear-country', 'strength-tarot',
         'nekomancer', 'dumpster-druid']

def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def grain_fade(im, bands, seed=7):
    """bands: (side, y0, y1, width). Pixels near that side inside y0..y1 are dropped at random,
    more often closer to the edge, so the art breaks up like a worn print."""
    im = im.copy()
    w, h = im.size
    rnd = random.Random(seed)
    noise = Image.new('L', (w, h))
    noise.putdata([rnd.randrange(256) for _ in range(w * h)])
    noise = noise.filter(ImageFilter.GaussianBlur(1.1))
    lo, hi = noise.getextrema()
    n = noise.load()
    a = im.getchannel('A')
    ap = a.load()
    for side, y0, y1, bw in bands:
        ramp = 60
        xs = range(w - bw, w) if side == 'right' else range(0, bw)
        for y in range(max(0, y0 - ramp), min(h, y1 + ramp)):
            vy = smooth((y - (y0 - ramp)) / ramp) * smooth(((y1 + ramp) - y) / ramp)
            for x in xs:
                d = (w - 1 - x) if side == 'right' else x
                keep = 1 - vy * (1 - smooth(d / bw))
                r = (n[x, y] - lo) / max(1, hi - lo)
                if r > keep:
                    ap[x, y] = 0
    im.putalpha(a)
    return im

def save(name, art):
    os.makedirs(os.path.join(OUT, 'print'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'preview'), exist_ok=True)
    big = fit_print(art).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=3))
    big.save(os.path.join(OUT, 'print', f'{name}.png'), optimize=True)
    prev = Image.new('RGBA', (600, 800), TEE['black'] + (255,))
    small = art.copy(); small.thumbnail((600, 800), Image.LANCZOS)
    prev.alpha_composite(small, ((600 - small.width) // 2, 0))
    prev.convert('RGB').save(os.path.join(OUT, 'preview', f'{name}.png'))
    print('ok', name)

if __name__ == '__main__':
    for name in NAMES:
        art = Image.open(os.path.join(RAW, f'{name}.png')).convert('RGBA')
        if name == 'creation-of-gains':
            art = grain_fade(art, [('right', 400, 1130, 130), ('left', 900, 1390, 120)])
        save(name, art)
