# merch/designs/src/render.py: Totality
# ADDED (3 Dec 2026): turns each design into
#   merch/designs/svg/<name>.svg        the source artwork
#   merch/designs/print/<name>.png      the print file, 3600 x 4800 px (12 x 16 in at 300 dpi), transparent
#   merch/designs/preview/<name>.png    a small preview on the tee colour
# Usage: python3 render.py [name ...]
import io, os, sys
import cairosvg
from PIL import Image
from designs import DESIGNS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..')
TEE = {'black': (18, 18, 18), 'white': (245, 245, 245), 'navy': (31, 42, 68)}

def fit_print(png: Image.Image) -> Image.Image:
    """Crop to the artwork and place it top-centre in a 3600 x 4800 transparent canvas."""
    box = png.getbbox()
    art = png.crop(box) if box else png
    W, H = 3600, 4800
    k = min(W / art.width, H / art.height)
    art = art.resize((round(art.width * k), round(art.height * k)), Image.LANCZOS)
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    canvas.paste(art, ((W - art.width) // 2, 0), art)
    return canvas

def main(names):
    for d in ('svg', 'print', 'preview'):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    for name in names:
        title, fn = DESIGNS[name]
        s, tee = fn()
        open(os.path.join(OUT, 'svg', f'{name}.svg'), 'w').write(s)
        big = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=3600, output_height=4800))).convert('RGBA')
        fit_print(big).save(os.path.join(OUT, 'print', f'{name}.png'), optimize=True)
        prev = Image.new('RGBA', (600, 800), TEE[tee] + (255,))
        small = big.resize((600, 800), Image.LANCZOS)
        prev.alpha_composite(small)
        prev.convert('RGB').save(os.path.join(OUT, 'preview', f'{name}.png'))
        print('ok', name)

if __name__ == '__main__':
    main(sys.argv[1:] or list(DESIGNS))
