"""v2: Photoshop (Adobe Remove Background) kesimi + ışık/beyaz dengesi + saf beyaz fon.
Renk: fonun (kağıdın) ışık haritasına bölerek beyaz dengesi ve pozlama düzeltilir;
ton/doygunluk ayarı yapılmaz, taş renkleri korunur.
Kullanım: python3 kaynak/birlestir.py girdi/kolye-orijinal.webp girdi/kolye-photoshop-maske.png cikti/kolye-beyaz-fon-v2.jpg"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi

src, cut, out = sys.argv[1:4]
im = Image.open(src).convert("RGB")
a = np.asarray(im).astype(np.float32)
H, W, _ = a.shape
alpha = np.asarray(Image.open(cut).convert("RGBA"))[..., 3].astype(np.float32) / 255

# 1) Kağıdın ışık haritası: kolyeyi dışarıda bırakıp yalnız fondan tahmin
k = 8
bgmask = alpha < 0.02
fill = a.copy()
fill[~bgmask] = 0
wsum = ndi.gaussian_filter(bgmask.astype(np.float32), 40)
bg = np.stack([ndi.gaussian_filter(fill[..., c], 40) for c in range(3)], -1) / np.maximum(wsum, 1e-3)[..., None]
bg = np.clip(bg, 120, 255)
flat = np.clip(a / bg * 255.0, 0, 255)

# 2) Kenar arındırma: yarı saydam kenarlardaki gri fon rengini temizle
#    (renk = (gözlenen - (1-α)*fon) / α, fon artık beyaz)
al = alpha[..., None]
edge = (al > 0.05) & (al < 0.98)
dec = np.where(edge, np.clip((flat - (1 - al) * 255.0) / np.maximum(al, 0.05), 0, 255), flat)

# 3) Çok hafif temas gölgesi (referans gibi neredeyse yok)
sh = ndi.gaussian_filter(ndi.shift(alpha, (6, 2), order=1), 7) * 0.10
base = 255.0 * (1 - sh[..., None])
res = dec * al + base * (1 - al)
res = np.clip(res, 0, 255)

# 4) Kareye ortala (%12 boşluk)
ys, xs = np.where(alpha > 0.1)
pad = 20
y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad, H - 1)
x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad, W - 1)
crop = Image.fromarray(res[y0:y1 + 1, x0:x1 + 1].astype(np.uint8))
side = 2000
s = int(side * 0.78) / max(crop.size)
crop = crop.resize((round(crop.width * s), round(crop.height * s)), Image.LANCZOS)
canvas = Image.new("RGB", (side, side), (255, 255, 255))
canvas.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2))
canvas.save(out, quality=95, subsampling=0)

# ölçüm: taşlarda ton/doygunluk farkı
def hsv(x): return np.asarray(Image.fromarray(x.astype(np.uint8)).convert("HSV")).astype(float) / 255
ho, hf = hsv(a), hsv(flat)
core = alpha > 0.98
for nm, sel in {"mavi": core & (ho[..., 0] > .5) & (ho[..., 0] < .65) & (ho[..., 1] > .15),
                "altın": core & (ho[..., 0] > .08) & (ho[..., 0] < .17) & (ho[..., 1] > .4)}.items():
    print(nm, "ton farkı %.1f°" % (np.abs(hf[..., 0][sel] - ho[..., 0][sel]).mean() * 360),
          "doygunluk %.3f→%.3f" % (ho[..., 1][sel].mean(), hf[..., 1][sel].mean()),
          "parlaklık %.3f→%.3f" % (ho[..., 2][sel].mean(), hf[..., 2][sel].mean()))
