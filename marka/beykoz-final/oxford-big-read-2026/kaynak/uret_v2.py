"""v2: Magnific ile genişletilmiş zemine orijinal ChatGPT görselini (yazılar bozulmasın diye)
yumuşak kenarla geri koyar, 1080x1440'a indirir, dikey logoyu (amblem üstte, yazı altta) alt ortaya yerleştirir.

Kullanım: python3 kaynak/uret_v2.py [logo_yukseklik=290] [alt_bosluk=50] [logo_dosyasi] [cikti_adi]
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

K = Path(__file__).resolve().parent
W, H = 1080, 1440
logo_h = int(sys.argv[1]) if len(sys.argv) > 1 else 290
alt = int(sys.argv[2]) if len(sys.argv) > 2 else 50
LOGO = sys.argv[3] if len(sys.argv) > 3 else "logo-dikey.png"
CIKTI = K.parent / "cikti" / (sys.argv[4] if len(sys.argv) > 4 else "beykoz-final-oxford-big-read-v2.jpg")

zemin = Image.open(K / "genisletilmis-v2.png").convert("RGB")   # 1232x1640
orj = Image.open(K / "chatgpt-v1.png").convert("RGB")           # 1092x1440
OX, OY, F = 70, 1, 40  # hizalama ofseti (fark taramasıyla bulundu), kenar yumuşatma

maske = Image.new("L", orj.size, 0)
ImageDraw.Draw(maske).rectangle((F, 0, orj.width - F, orj.height - F), fill=255)
maske = maske.filter(ImageFilter.GaussianBlur(F / 2))
zemin.paste(orj, (OX, OY), maske)

# 1232x1640 -> 3:4 kırp, 1080x1440
hw = round(zemin.height * W / H)
x0 = (zemin.width - hw) // 2
img = zemin.crop((x0, 0, x0 + hw, zemin.height)).resize((W, H), Image.LANCZOS)

logo = Image.open(K / LOGO).convert("RGBA")
logo = logo.crop(logo.getbbox())
lw = round(logo.width * logo_h / logo.height)
logo = logo.resize((lw, logo_h), Image.LANCZOS)
img.paste(logo, ((W - lw) // 2, H - alt - logo_h), logo)
img.save(CIKTI, quality=95)
print(CIKTI.name, "logo", lw, "x", logo_h)
