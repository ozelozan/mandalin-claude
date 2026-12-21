# Kerem Alp Bilgin satranç postu (1080x1350) — İkra postunun aynası, zümrüt yeşili zemin:
# zemin = ChatGPT, yazısız, sağda boş 3.lük kürsü (kerem-zemin.png); yazılar = yazilar.py (düz Montserrat);
# öğrenci = ORİJİNAL fotoğraftan Vision dekupe (kerem-dekupe.png): yüz, saç, eller, kupa birebir.
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from tuval import tuval, logo

zem = Image.open("kerem-zemin.png").convert("RGBA")          # 1092x1440
zem.alpha_composite(Image.open("yazilar.png").convert("RGBA"))
ogr = Image.open("kerem-dekupe.png").convert("RGBA")          # 318x1012
# Kürsü üst yüzeyi: arka kenar y≈908, ön kenar y≈955, uçlar x 670-1042 -> orta x≈856
AYAK_Y, MERKEZ_X = 936, 856
H = 720; s = H / ogr.height
ogr = ogr.resize((round(ogr.width*s), H), Image.LANCZOS)
# ayakkabıların alt kenarı ve yatay ortası maskeden ölçülür
_al = np.asarray(ogr.getchannel("A")) > 128
TABAN = np.where(_al.any(1))[0].max()
_xs = np.where(_al[TABAN-40:TABAN+1].any(0))[0]
ORTA = (_xs.min() + _xs.max()) / 2
x, y = round(MERKEZ_X - ORTA), round(AYAK_Y - TABAN + 6)
# arka ışık (sıcak altın hale)
hale = Image.new("RGBA", zem.size, (0, 0, 0, 0))
ImageDraw.Draw(hale).ellipse((x-60, y+40, x+ogr.width+60, y+ogr.height-60), fill=(255, 190, 110, 60))
zem.alpha_composite(hale.filter(ImageFilter.GaussianBlur(70)))
# kürsü üstünde gölgeler: geniş yumuşak + her ayakkabı altında koyu temas
gol = Image.new("RGBA", zem.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gol)
gd.ellipse((MERKEZ_X-100, AYAK_Y-13, MERKEZ_X+100, AYAK_Y+12), fill=(0, 12, 6, 160))
zem.alpha_composite(gol.filter(ImageFilter.GaussianBlur(10)))
tem = Image.new("RGBA", zem.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tem)
ayak = np.where(_al[TABAN-10:TABAN+1].any(0))[0]          # iki ayakkabının x aralıkları
for grup in np.split(ayak, np.where(np.diff(ayak) > 4)[0] + 1):
    cx = x + (grup[0] + grup[-1]) / 2; w = (grup[-1] - grup[0]) / 2 + 6
    alt = y + np.where(_al[:, grup[0]:grup[-1]+1].any(1))[0].max() - 6   # bu ayakkabının kendi tabanı (geride olan daha yukarıda)
    td.ellipse((cx-w, alt-7, cx+w, alt+6), fill=(0, 8, 4, 235))
zem.alpha_composite(tem.filter(ImageFilter.GaussianBlur(3.5)))
# öğrenci: renk/ton değişmez; kenar ~2 px içeri (salon hâlesi)
a = ogr.getchannel("A").filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
ogr.putalpha(a)
zem.alpha_composite(ogr, (x, y))
print("öğrenci", x, y, x+ogr.width, y+ogr.height)
out = tuval(zem.convert("RGB"))
logo(out).save("../kerem-alp-satranc-post.png")
