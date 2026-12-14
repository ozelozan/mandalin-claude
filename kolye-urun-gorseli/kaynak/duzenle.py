"""Kolye ürün görseli: düz beyaz fon, ışık/beyaz dengesi, taş renkleri korunur.
Yöntem: fonun aydınlatmasını (gölge/gradyan) tahmin edip görüntüyü ona böleriz
(flat-field). Böylece kağıt her yerde saf beyaz olur, taşlar yalnızca aynı ışık
düzeltmesini alır; doygunluk/ton değişikliği yapılmaz. Sonra kolye maskelenip
fon 255'e sabitlenir ve kolye kareye ortalanır."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
a = np.asarray(im).astype(np.float32)
H, W, _ = a.shape

# 1) Fon aydınlatma haritası (kanal başına): küçült, maksimum filtre, yumuşat, büyüt
k = 8
small = np.asarray(im.resize((W // k, H // k), Image.BILINEAR)).astype(np.float32)
bg = np.stack([ndi.gaussian_filter(ndi.maximum_filter(small[..., c], size=21), 6) for c in range(3)], -1)
bg = np.asarray(Image.fromarray(np.clip(bg, 1, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32)

flat = np.clip(a / bg * 255.0, 0, 255)

# 2) Kolye maskesi: beyazdan belirgin uzaklaşan pikseller
d = (255 - flat).max(-1)
m = d > float(sys.argv[3]) if len(sys.argv) > 3 else d > 30
# gölge: renksiz (kroma düşük) ve görece aydınlık gri pikseller -> fon sayılır
chroma = flat.max(-1) - flat.min(-1)
shadow = (chroma < 9) & (flat.min(-1) > 100)
m &= ~shadow
m = ndi.binary_opening(m, iterations=1)
lab, n = ndi.label(m)
sizes = ndi.sum(m, lab, range(1, n + 1))
keep = np.isin(lab, np.where(sizes > 400)[0] + 1)
keep = ndi.binary_closing(keep, iterations=3)
# yalnız küçük delikleri doldur (boncuk içi parlamalar); halkanın içi fon kalır
holes = ndi.binary_fill_holes(keep) & ~keep
hl, hn = ndi.label(holes)
hs = ndi.sum(holes, hl, range(1, hn + 1))
keep |= np.isin(hl, np.where(hs < 20000)[0] + 1)
keep = ndi.binary_dilation(keep, iterations=1)
alpha = np.clip(ndi.gaussian_filter(keep.astype(np.float32), 1.2), 0, 1)[..., None]

res = flat * alpha + 255.0 * (1 - alpha)
res = np.clip(res, 0, 255).astype(np.uint8)

# 3) Kare tuvale ortala (%12 kenar boşluğu)
ys, xs = np.where(keep)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
crop = Image.fromarray(res[y0:y1 + 1, x0:x1 + 1])
side = 2000
inner = int(side * 0.76)
s = inner / max(crop.size)
crop = crop.resize((round(crop.width * s), round(crop.height * s)), Image.LANCZOS)
canvas = Image.new("RGB", (side, side), (255, 255, 255))
canvas.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2))
canvas.save(out, quality=95, subsampling=0)
Image.fromarray((keep * 255).astype(np.uint8)).save(out.rsplit(".", 1)[0] + "-maske.png")
print("bg ortalama", bg.reshape(-1, 3).mean(0).round(1), "bbox", (x0, y0, x1, y1))
