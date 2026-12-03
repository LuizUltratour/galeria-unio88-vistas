"""Gera index.html a partir de index.src.html + pastas de assets/imagens/<CATEGORIA>/.
Cada subpasta é uma categoria da galeria.
Uso: py generate_thumbs.py  e depois  py build_index.py"""
import os, re, json, unicodedata
BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, 'assets', 'imagens')
EXTS = ('.png', '.jpg', '.jpeg', '.webp')

# ordem e rótulos das categorias (nome da pasta normalizado -> rótulo); pastas não listadas vão ao fim
CATS = [
    ('PAISAGEM', 'Paisagem'),
    ('CLUBE NAUTICO', 'Clube Náutico'),
    ('ENCONTROS', 'Encontros'),
    ('MOVIMENTO', 'Movimento'),
    ('WELLNESS', 'Wellness'),
    ('PORTARIA', 'Portaria'),
]

def norm(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().upper()
def slug(s): return re.sub(r'[^a-z0-9]+', '-', norm(s).lower()).strip('-')
def nkey(s): return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', norm(s))]

def list_images():
    for folder in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, folder)
        if not os.path.isdir(p): continue
        for f in sorted(os.listdir(p), key=lambda f: nkey(os.path.splitext(f)[0])):
            if os.path.splitext(f)[1].lower() in EXTS:
                yield folder, f

if __name__ == '__main__':
    order = {k: i for i, (k, _) in enumerate(CATS)}
    labels = dict(CATS)
    folders = sorted({fo for fo, _ in list_images()}, key=lambda fo: (order.get(norm(fo), 99), norm(fo)))
    cats = [{'id': slug(fo), 'label': labels.get(norm(fo), fo.title())} for fo in folders]
    lab = {c['id']: c['label'] for c in cats}
    items, cnt = [], {}
    for fo in folders:
        for folder, f in list_images():
            if folder != fo: continue
            cid = slug(folder)
            cnt[cid] = cnt.get(cid, 0) + 1
            it = [cid + '/' + slug(os.path.splitext(f)[0]), cid]   # sem título: mesma categoria = mesmo local
            if cnt[cid] % 7 == 1: it.append(1)   # destaque "wide" a cada 7 itens
            items.append(it)
    html = open(os.path.join(BASE, 'index.src.html'), encoding='utf-8').read()
    html = html.replace('/*CATS*/[]', json.dumps(cats, ensure_ascii=False))
    html = html.replace('/*ITEMS*/[]', json.dumps(items, ensure_ascii=False))
    open(os.path.join(BASE, 'index.html'), 'w', encoding='utf-8', newline='\n').write(html)
    print(len(cats), 'categorias,', len(items), 'itens')
