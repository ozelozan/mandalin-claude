"""Beykoz dikey logosunda amblemi yazıya göre küçültür (orijinal parçalar, yeniden çizim/renk değişimi yok).

Kullanım: python3 logo_dikey_duzenle.py <girdi.png> <cikti.png> [amblem_genislik_orani=0.40] [bosluk_orani=0.10]
  amblem_genislik_orani: amblem genişliği / yazı genişliği
  bosluk_orani: amblem-yazı arası boşluk / yazı bloğu yüksekliği
"""
import sys
from PIL import Image

src = Image.open(sys.argv[1]).convert("RGBA")
oran = float(sys.argv[3]) if len(sys.argv) > 3 else 0.40
bosluk_oran = float(sys.argv[4]) if len(sys.argv) > 4 else 0.10

# amblem ile yazı arasındaki tamamen saydam satır bandını bul
a = src.split()[3]
bos = [a.crop((0, y, src.width, y + 1)).getbbox() is None for y in range(src.height)]
y = 0
while not bos[y]:
    y += 1
kes = y  # amblemin bittiği ilk boş satır
amblem = src.crop((0, 0, src.width, kes))
amblem = amblem.crop(amblem.getbbox())
yazi = src.crop((0, kes, src.width, src.height))
yazi = yazi.crop(yazi.getbbox())

aw = round(yazi.width * oran)
ah = round(amblem.height * aw / amblem.width)
amblem = amblem.resize((aw, ah), Image.LANCZOS)
gap = round(yazi.height * bosluk_oran)

W = max(aw, yazi.width)
out = Image.new("RGBA", (W, ah + gap + yazi.height), (0, 0, 0, 0))
out.paste(amblem, ((W - aw) // 2, 0), amblem)
out.paste(yazi, ((W - yazi.width) // 2, ah + gap), yazi)
out.save(sys.argv[2])
print(sys.argv[2], out.size, "amblem", aw, ah, "yazi", yazi.size)
