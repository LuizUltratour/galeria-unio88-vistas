"""
Gera thumbs (900 px) e large (2560 px, lightbox) a partir de assets/imagens/<CATEGORIA>/.
Saída: assets/thumbs/<categoria>/<nome>.jpg  e  assets/large/<categoria>/<nome>.jpg
(nomes normalizados: minúsculas, sem acento, espaços -> hífen; ver slug() em build_index.py)
Uso: py generate_thumbs.py [--force]
"""
from PIL import Image, ImageOps
import os, sys
from build_index import SRC, BASE, slug, list_images

FORCE = '--force' in sys.argv
JOBS = [('thumbs', 900, 82), ('large', 2560, 88)]

def flat(im):
    im = ImageOps.exif_transpose(im)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        bg = Image.new('RGB', im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[3])
        return bg
    return im.convert('RGB')

n = 0
for folder, fname in list_images():
    im = None
    for out_root, size, q in JOBS:
        out_dir = os.path.join(BASE, 'assets', out_root, slug(folder))
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, slug(os.path.splitext(fname)[0]) + '.jpg')
        if os.path.exists(out) and not FORCE:
            continue
        if im is None:
            im = flat(Image.open(os.path.join(SRC, folder, fname)))
        c = im.copy()
        c.thumbnail((size, size), Image.LANCZOS)
        c.save(out, 'JPEG', quality=q, optimize=True, progressive=True)
        n += 1
    print('ok', folder, '/', fname)
print('gerados:', n)
