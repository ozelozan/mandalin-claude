# ChatGPT ham görsellerini 1080x1350 zemine çevirir.
# ChatGPT'nin alttaki koyu bandı bizim logo bandımızın (y=1190) altına gelecek şekilde görsel ölçeklenir,
# eksik kalan yan şeritler aynalanarak yumuşak geçişle doldurulur. Çıktı: chatgpt/NN-zemin.png
import sys
from pathlib import Path
from PIL import Image, ImageOps

D = Path(__file__).resolve().parent.parent / 'chatgpt'
W, H, FOOT = 1080, 1350, 1190

# dosya: (ChatGPT bandının başladığı satır [ham piksel], üstten kırpma [ham piksel])
JOBS = {
    '01': ('01-ham-v4-maarif-model.png', 1262, 0),
    '02': ('02-ham-a.png', None, 0),   # koyu zemin: ölçek yok, yalnız 4:5 kırpma
    '03': ('03-ham-ogrencisiz.png', 1280, 0),
    '04': ('04-ham.png', 1295, 0),
}

CLAMP = {'01', '03'}  # öğrencisiz sürümler: kenar sütunu uzatılarak doldurulur (aynalama iz bırakıyordu)

def clamp_pad(img, pad):
    w, h = img.size
    out = Image.new('RGB', (w + 2 * pad, h))
    out.paste(img, (pad, 0))
    out.paste(img.crop((0, 0, 1, h)).resize((pad, h)), (0, 0))
    out.paste(img.crop((w - 1, 0, w, h)).resize((pad, h)), (w + pad, 0))
    return out

def mirror_pad(img, pad):
    w, h = img.size
    out = Image.new('RGB', (w + 2 * pad, h))
    out.paste(img, (pad, 0))
    L = ImageOps.mirror(img.crop((0, 0, pad, h))); R = ImageOps.mirror(img.crop((w - pad, 0, w, h)))
    out.paste(L, (0, 0)); out.paste(R, (w + pad, 0))
    return out

for k, (f, band, top) in JOBS.items():
    im = Image.open(D / f).convert('RGB')
    if top: im = im.crop((0, top, im.width, im.height))
    if band is None:
        s = W / im.width
        im = im.resize((W, round(im.height * s)), Image.LANCZOS)
    else:
        s = FOOT / (band - top)
        nw = round(im.width * s)
        im = im.resize((nw, round(im.height * s)), Image.LANCZOS)
        if nw < W: im = (clamp_pad if k in CLAMP else mirror_pad)(im, (W - nw + 1) // 2)
        im = im.crop(((im.width - W) // 2, 0, (im.width - W) // 2 + W, im.height))
    canvas = Image.new('RGB', (W, H), (31, 27, 24))
    canvas.paste(im.crop((0, 0, W, min(H, im.height))), (0, 0))
    canvas.save(D / f'{k}-zemin.png')
    print(k, f, 'ölçek', round(s, 3))
