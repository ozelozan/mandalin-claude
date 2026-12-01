"""Beykoz dikey logosunu, Beykoz Final Instagram'daki gönderide (DgHNs5dCurc, 24 Kasım) kullanılan
orana göre kurar. Ölçüm (1638x2048 gönderide, renkli piksel sınırları):
  amblem renkli genişlik 156 / yazı genişlik 390 = 0.40
  amblem altı ile yazı üstü arası 37 / yazı yüksekliği 91 = 0.41
  yazı genişliği / görsel genişliği = 390/1638 = 0.238
  alt boşluk (yazı altı → görsel altı) = 73/2048 = 0.036
Orijinal dosyada (kurum_logolar/beykoz logo.png) amblem 0.448, boşluk 0.46 → amblem 0.40'a indirilir.
Parçalar orijinal pikseller, yeniden çizim/renk değişimi yok.

Kullanım: python3 logo_ig_olcu.py <girdi.png> <cikti.png>
"""
import sys
from PIL import Image

AMBLEM_ORAN, BOSLUK_ORAN = 0.40, 0.41

src = Image.open(sys.argv[1]).convert("RGBA")
px = src.load()
W, H = src.size


def renkli(im):
    p = im.load(); xs = []; ys = []
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = p[x, y]
            if a > 128 and ((b > r + 40 and r < 90 and g < 90) or (r > 170 and g < 90 and b < 90)):
                xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1


a = src.split()[3]
y = 0
while a.crop((0, y, W, y + 1)).getbbox() is not None:
    y += 1
amblem = src.crop((0, 0, W, y)); amblem = amblem.crop(amblem.getbbox())
yazi = src.crop((0, y, W, H)); yazi = yazi.crop(yazi.getbbox())

ax0, ay0, ax1, ay1 = renkli(amblem)
tx0, ty0, tx1, ty1 = renkli(yazi)
yazi_w, yazi_h = tx1 - tx0, ty1 - ty0

k = AMBLEM_ORAN * yazi_w / (ax1 - ax0)          # amblem ölçek katsayısı
amblem = amblem.resize((round(amblem.width * k), round(amblem.height * k)), Image.LANCZOS)
alt_pay = round((amblem.height / k - ay1) * k)   # renkli alt sınırdan dosya altına kalan (çerçeve)
ust_pay = ty0                                    # yazı dosyasında renkli üstten önceki pay
gap = round(BOSLUK_ORAN * yazi_h) - alt_pay - ust_pay

Wout = max(amblem.width, yazi.width)
out = Image.new("RGBA", (Wout, amblem.height + gap + yazi.height), (0, 0, 0, 0))
out.paste(amblem, ((Wout - amblem.width) // 2, 0), amblem)
out.paste(yazi, ((Wout - yazi.width) // 2, amblem.height + gap), yazi)
out.save(sys.argv[2])
print(sys.argv[2], out.size, "k", round(k, 3), "gap", gap)
