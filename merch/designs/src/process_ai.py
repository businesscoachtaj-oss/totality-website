# merch/designs/src/process_ai.py: Totality
# ADDED (3 Dec 2026): turns the three Canva artworks (merch/designs/raw) into print files.
#   leg-day-of-the-dead   black background removed for a black tee; the missing "OF" put back in
#                          the title gap (lettering from Bangers, SIL OFL)
#   outback-strength-club white around the badge removed, prints on any tee
#   doms                  near-white removed, printed on a white tee
import io, os
import cairosvg
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from designlib import lettering, svg, text_d
from render import fit_print, TEE

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'raw')
OUT = os.path.join(HERE, '..')

def knock_out(im, dark=True, lo=18, hi=60):
    """Alpha from brightness: dark=True removes black, else removes white."""
    rgb = im.convert('RGB')
    l = rgb.convert('L')
    if not dark:
        l = ImageChops.invert(l)
    a = l.point(lambda v: 0 if v <= lo else 255 if v >= hi else int((v - lo) * 255 / (hi - lo)))
    out = rgb.convert('RGBA'); out.putalpha(a)
    return out

def flood_out(im, tol=40):
    """Removes the background colour connected to the corners."""
    rgb = im.convert('RGB')
    mask = Image.new('L', rgb.size, 0)
    work = rgb.copy()
    marker = (255, 0, 255)
    for xy in [(0, 0), (rgb.width - 1, 0), (0, rgb.height - 1), (rgb.width - 1, rgb.height - 1)]:
        ImageDraw.floodfill(work, xy, marker, thresh=tol)
    r, g, b = work.split()
    m = Image.merge('RGB', (r, g, b)).point(lambda v: v)
    px = work.load()
    a = Image.new('L', rgb.size, 255)
    ap = a.load()
    for y in range(rgb.height):
        for x in range(rgb.width):
            if px[x, y] == marker:
                ap[x, y] = 0
    a = a.filter(ImageFilter.GaussianBlur(1.2))
    out = rgb.convert('RGBA'); out.putalpha(a)
    return out

def of_patch(w, h):
    d = text_d('Bangers-Regular', 'OF', 230, 600, 760)
    s = svg(lettering(d, '#ED8008', '#F6E7C8', 22, '#6FC795', 18, 14), w=1200, h=1000)
    png = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=1200, output_height=1000))).convert('RGBA')
    png = png.crop(png.getbbox())
    k = min(w / png.width, h / png.height)
    return png.resize((int(png.width * k), int(png.height * k)), Image.LANCZOS).rotate(4, expand=True, resample=Image.BICUBIC)

def save(name, art, tee):
    os.makedirs(os.path.join(OUT, 'print'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'preview'), exist_ok=True)
    fit_print(art).save(os.path.join(OUT, 'print', f'{name}.png'), optimize=True)
    prev = Image.new('RGBA', (600, 800), TEE[tee] + (255,))
    small = art.copy(); small.thumbnail((600, 800), Image.LANCZOS)
    prev.alpha_composite(small, ((600 - small.width) // 2, 0))
    prev.convert('RGB').save(os.path.join(OUT, 'preview', f'{name}.png'))
    print('ok', name)

if __name__ == '__main__':
    # Leg Day of the Dead
    im = Image.open(os.path.join(RAW, 'leg-day-of-the-dead.png')).convert('RGB')
    patch = of_patch(200, 230)
    im.paste(patch, (1240 - patch.width // 2, 520 - patch.height // 2), patch)
    save('leg-day-of-the-dead', knock_out(im, dark=True), 'black')
    # Canva swapped the two exports: doms.png holds the badge and outback-strength-club.png holds DOMS.
    badge = Image.open(os.path.join(RAW, 'doms.png'))
    small = badge.convert('RGB').resize((badge.width // 2, badge.height // 2))
    cut = flood_out(small, tol=28)
    save('outback-strength-club', cut.resize(badge.size, Image.LANCZOS), 'black')
    doms = Image.open(os.path.join(RAW, 'outback-strength-club.png'))
    save('doms', knock_out(doms, dark=False, lo=6, hi=30), 'white')
