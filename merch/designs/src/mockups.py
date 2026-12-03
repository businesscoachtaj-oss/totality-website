# merch/designs/src/mockups.py: Totality
# ADDED (3 Dec 2026): puts each print file on the real AS Colour Staple tee photo from Printful
# (merch/photos/as5001-black.jpg and -white.jpg) for the store. The shirt's folds and light are kept
# on the print. Output: merch/designs/mockups/<name>.jpg (1400 x 1400, chest crop).
import os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
PRINT = os.path.join(HERE, '..', 'print')
OUT = os.path.join(HERE, '..', 'mockups')
PHOTO = {'black': 'as5001-black', 'white': 'as5001-white'}
# Print area on the 700 x 1000 photo: 12 x 16 in, centred on the chest, under the collar.
BOX = (228, 352, 230, 307)
CROP = (0, 190, 700, 890)
K = 2

def mockup(name, tee):
    photo = Image.open(os.path.join(ROOT, 'merch', 'photos', f'{PHOTO[tee]}.jpg')).convert('RGB')
    photo = photo.resize((photo.width * K, photo.height * K), Image.LANCZOS)
    x, y, w, h = [v * K for v in BOX]
    art = Image.open(os.path.join(PRINT, f'{name}.png')).convert('RGBA').resize((w, h), Image.LANCZOS)
    region = np.asarray(photo.crop((x, y, x + w, y + h)).convert('L')).astype(np.float32)
    a = np.asarray(art).astype(np.float32)
    rgb, alpha = a[..., :3], a[..., 3:] / 255.0
    if tee == 'white':
        shade = (region / 255.0)[..., None]
        rgb = rgb * (0.25 + 0.75 * shade)
    else:
        med = float(np.median(region))
        shade = np.clip(0.9 + (region - med) / 90.0, 0.72, 1.12)[..., None]
        rgb = rgb * shade
        alpha = alpha * 0.97
    base = np.asarray(photo.crop((x, y, x + w, y + h))).astype(np.float32)
    out = base * (1 - alpha) + rgb * alpha
    photo.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (x, y))
    c = [v * K for v in CROP]
    os.makedirs(OUT, exist_ok=True)
    photo.crop(c).save(os.path.join(OUT, f'{name}.jpg'), quality=86)
    print('ok', name)

if __name__ == '__main__':
    from designs import DESIGNS
    todo = {n: fn()[1] for n, (t, fn) in DESIGNS.items()}
    todo.update({'leg-day-of-the-dead': 'black', 'outback-strength-club': 'black', 'doms': 'white'})
    for n in (sys.argv[1:] or todo):
        mockup(n, todo[n])
