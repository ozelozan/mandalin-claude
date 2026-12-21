# İkra satranç postu (1080x1350):
# zemin = ChatGPT tasarımı kişisiz, solda 3.lük kürsü (ikra-zemin-kursu.png; v2: üstte turnuva adı, düz yazılar),
# öğrenci = ORİJİNAL fotoğraftan dekupe (ikra-dekupe.png, maske.py) — yüz, saç, eller, kupa birebir.
# Arkasına yumuşak sıcak ışık + zeminde gölge; sonra 4:5 tuval ve orijinal logo (tuval.py).
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from tuval import tuval, logo

zem = Image.open("ikra-zemin-v3.png").convert("RGBA")       # 1092x1440, solda boş 3.lük kürsü, eğik başlık silinmiş (baslik_temizle.py)
zem.alpha_composite(Image.open("baslik.png").convert("RGBA"), (0, 166 - 85))   # düz başlık (baslik.py)
ogr = Image.open("ikra-dekupe.png").convert("RGBA")          # 251x725
AYAK_Y, MERKEZ_X = 988, 232                                # kürsü üst yüzeyinin ortası
H = 730; s = H / ogr.height
ogr = ogr.resize((round(ogr.width*s), H), Image.LANCZOS)
x, y = MERKEZ_X - ogr.width // 2, AYAK_Y - H
# arka ışık (sıcak altın hale)
hale = Image.new("RGBA", zem.size, (0, 0, 0, 0))
ImageDraw.Draw(hale).ellipse((x-60, y+40, x+ogr.width+60, y+ogr.height-60), fill=(255, 170, 90, 70))
zem.alpha_composite(hale.filter(ImageFilter.GaussianBlur(70)))
# kürsü üstünde ayak gölgesi
gol = Image.new("RGBA", zem.size, (0, 0, 0, 0))
ImageDraw.Draw(gol).ellipse((x+5, y+H-18, x+ogr.width, y+H+16), fill=(15, 0, 6, 235))
zem.alpha_composite(gol.filter(ImageFilter.GaussianBlur(9)))
# öğrenci: renk/ton değişmez; kenar maskesi ~2 px içeri alınır (salon hâlesi), mavi masa kırıntısı atılır
import numpy as np
px = np.asarray(ogr).astype(int)
mavi = (px[..., 2] > px[..., 0] + 25) & (px[..., 2] > px[..., 1] + 10)     # masa kenarı kırıntısı
h_, w_ = mavi.shape
bolge = np.zeros_like(mavi); bolge[int(h_*.15):int(h_*.42), :int(w_*.40)] = True   # yalnız kupanın yanı (kot pantolon hariç)
mavi &= bolge
al = px[..., 3].copy(); al[mavi] = 0
a = Image.fromarray(al.astype("uint8")).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
ogr.putalpha(a)
zem.alpha_composite(ogr, (x, y))
out = tuval(zem.convert("RGB"))
logo(out).save("../ikra-satranc-post.png")
