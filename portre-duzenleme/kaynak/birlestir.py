"""Genişletilmiş görselin içine orijinal (büyütülmüş) fotoğrafı geri bindirir,
böylece yüz ve saç piksel piksel orijinal kalır. Sonra renk/ton ayarı yapar.

Kullanım: python3 kaynak/birlestir.py  (portre-duzenleme klasöründen)
"""
import numpy as np
from PIL import Image, ImageFilter

W, H = 2560, 3200          # genişletme tuvali
X0, Y0 = 768, 180          # orijinalin tuvaldeki yeri
FEATHER = 70               # kenar geçiş genişliği (px)

exp = Image.open("ara/02-expand.png").convert("RGB").resize((W, H), Image.LANCZOS)
up = Image.open("ara/01-upscale.jpg").convert("RGB")
uw, uh = up.size

# Hizalamayı ince ayarla: yüz bölgesinde ±12 px arama
e = np.asarray(exp.convert("L"), dtype=np.float32)
u = np.asarray(up.convert("L"), dtype=np.float32)
patch = u[300:1100, 200:900]
best = None
for dy in range(-12, 13, 2):
    for dx in range(-12, 13, 2):
        y, x = Y0 + 300 + dy, X0 + 200 + dx
        d = np.mean(np.abs(e[y:y + 800, x:x + 700] - patch))
        if best is None or d < best[0]:
            best = (d, dx, dy)
_, dx, dy = best
X, Y = X0 + dx, Y0 + dy
print("hizalama kayması:", dx, dy, "fark:", round(best[0], 2))

# Kenarları yumuşak maske: orijinalin sol/sağ/alt kenarında geçiş
m = np.ones((uh, uw), np.float32)
ramp = np.linspace(0, 1, FEATHER, dtype=np.float32)
m[:, :FEATHER] *= ramp[None, :]
m[:, -FEATHER:] *= ramp[::-1][None, :]
m[-FEATHER:, :] *= ramp[::-1][:, None]
m[:FEATHER, :] *= ramp[:, None]
mask = Image.fromarray((m * 255).astype(np.uint8))

comp = exp.copy()
comp.paste(up, (X, Y), mask)
comp.save("ara/03-birlesik.png")

# v2: yapay zekânın ürettiği el/önkol (büyük el, 6 parmak) kadraja girmesin diye
# 4:5 oranında, yüz ortada kalacak şekilde göğüs hizasından kırp.
CROP = (320, 80, 320 + 1920, 80 + 2400)
comp = comp.crop(CROP)

# --- Renk / ton ayarı ---
a = np.asarray(comp, dtype=np.float32) / 255.0
# hafif pozlama + yumuşak S eğrisi
a = np.clip(a * 1.04, 0, 1)
a = a + 0.10 * (a - 0.5) * (1 - np.abs(2 * a - 1))
# renk sıcaklığı: sarı-yeşil kaymayı hafif nötrle, sıcaklığı koru
a[..., 0] *= 1.01   # R
a[..., 1] *= 0.99   # G
a[..., 2] *= 1.02   # B
# doygunluğu hafif azalt (ten turuncu kaçmasın)
lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[..., None]
a = lum + (a - lum) * 0.94
out = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
# hafif netlik
out = out.filter(ImageFilter.UnsharpMask(radius=2, percent=40, threshold=3))

out.save("portre-duzenlenmis-1920x2400.jpg", quality=95)
out.resize((1080, 1350), Image.LANCZOS).save("portre-duzenlenmis-1080x1350.jpg", quality=95)
print("tamam")
