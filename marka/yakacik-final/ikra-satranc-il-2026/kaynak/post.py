# İkra satranç postu (1080x1350):
# zemin = ChatGPT tasarımı kişisiz, solda 3.lük kürsü (ikra-zemin-kursu.png; v2: üstte turnuva adı, düz yazılar),
# öğrenci = ORİJİNAL fotoğraftan dekupe (ikra-dekupe.png, maske.py) — yüz, saç, eller, kupa birebir.
# Arkasına yumuşak sıcak ışık + zeminde gölge; sonra 4:5 tuval ve orijinal logo (tuval.py).
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from tuval import tuval, logo

zem = Image.open("ikra-zemin-v3.png").convert("RGBA")       # 1092x1440, solda boş 3.lük kürsü, eğik başlık silinmiş (baslik_temizle.py)
zem.alpha_composite(Image.open("baslik.png").convert("RGBA"), (0, 166 - 85))   # düz başlık (baslik.py)
ogr = Image.open("ikra-dekupe.png").convert("RGBA")          # 251x725
# Kürsü üst yüzeyi (1092x1440): arka kenar y≈944, ön kenar y≈982, yatay orta x≈207 (ön kenar 25-405, görsel orta tuval sonrası ölçüldü).
# Tabanlar yüzeyin derinlik ortasına basar; yatay ortalama ayakkabıların ortasına göre (kupa dahil değil).
AYAK_Y, MERKEZ_X = 968, 207
H = 730; s = H / ogr.height
ogr = ogr.resize((round(ogr.width*s), H), Image.LANCZOS)
# ayakkabıların gerçek alt kenarı ve yatay ortası maskeden ölçülür (dekupenin altında saydam pay var)
import numpy as np
_al = np.asarray(ogr.getchannel("A")) > 128
_satir = np.where(_al.any(1))[0]; TABAN = _satir.max()
_alt = _al[TABAN-40:TABAN+1]; _xs = np.where(_alt.any(0))[0]
ORTA = (_xs.min() + _xs.max()) / 2
x, y = round(MERKEZ_X - ORTA), round(AYAK_Y - TABAN + 9)   # +9: eriyen kenar ve açık taban payı
# arka ışık (sıcak altın hale)
hale = Image.new("RGBA", zem.size, (0, 0, 0, 0))
ImageDraw.Draw(hale).ellipse((x-60, y+40, x+ogr.width+60, y+ogr.height-60), fill=(255, 170, 90, 70))
zem.alpha_composite(hale.filter(ImageFilter.GaussianBlur(70)))
# kürsü üstünde gölgeler (yüzey yukarıdan görüldüğü için basık elips): geniş yumuşak + her ayakkabı altında koyu temas
gol = Image.new("RGBA", zem.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gol)
gd.ellipse((MERKEZ_X-95, AYAK_Y-14, MERKEZ_X+95, AYAK_Y+12), fill=(15, 0, 6, 150))
zem.alpha_composite(gol.filter(ImageFilter.GaussianBlur(10)))
tem = Image.new("RGBA", zem.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tem)
for ox in (-28, 26):                       # sol / sağ ayakkabı
    td.ellipse((MERKEZ_X+ox-30, AYAK_Y-7, MERKEZ_X+ox+30, AYAK_Y+6), fill=(8, 0, 3, 235))
zem.alpha_composite(tem.filter(ImageFilter.GaussianBlur(3.5)))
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
