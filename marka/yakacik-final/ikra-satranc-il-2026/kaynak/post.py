# İkra satranç postu (1080x1350):
# zemin = ChatGPT tasarımı kişisiz (ikra-zemin.png, düz yazılı v2'nin aynısı),
# öğrenci = ORİJİNAL fotoğraftan dekupe (ikra-dekupe.png, maske.py) — yüz, saç, eller, kupa birebir.
# Arkasına yumuşak sıcak ışık + zeminde gölge; sonra 4:5 tuval ve orijinal logo (tuval.py).
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from tuval import tuval, logo

zem = Image.open("ikra-zemin.png").convert("RGBA")          # 1092x1440
ogr = Image.open("ikra-dekupe.png").convert("RGBA")          # 251x725
H = 990; s = H / ogr.height
ogr = ogr.resize((round(ogr.width*s), H), Image.LANCZOS)
x, y = 40, 238                                               # ChatGPT'nin kızı koyduğu yer
# arka ışık (sıcak altın hale)
hale = Image.new("RGBA", zem.size, (0, 0, 0, 0))
ImageDraw.Draw(hale).ellipse((x-60, y+40, x+ogr.width+60, y+ogr.height-60), fill=(255, 170, 90, 70))
zem.alpha_composite(hale.filter(ImageFilter.GaussianBlur(70)))
# zemin gölgesi
gol = Image.new("RGBA", zem.size, (0, 0, 0, 0))
ImageDraw.Draw(gol).ellipse((x+20, y+H-28, x+ogr.width-10, y+H+18), fill=(20, 0, 8, 170))
zem.alpha_composite(gol.filter(ImageFilter.GaussianBlur(14)))
# öğrenci: renk/ton değişmez; kenar maskesi ~2 px içeri alınır (salon hâlesi), mavi masa kırıntısı atılır
import numpy as np
px = np.asarray(ogr).astype(int)
mavi = (px[..., 2] > px[..., 0] + 25) & (px[..., 2] > px[..., 1] + 10)     # masa kenarı kırıntısı
al = px[..., 3].copy(); al[mavi] = 0
a = Image.fromarray(al.astype("uint8")).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
ogr.putalpha(a)
zem.alpha_composite(ogr, (x, y))
out = tuval(zem.convert("RGB"))
logo(out).save("../ikra-satranc-post.png")
