"""v5: v4 + eşit boşluk. "Project Deadline / 31 March" kartı üstteki kapaklara yapışıktı.
Kartı orijinal pikselleriyle keser, eski yerini zemin rengiyle doldurur ve
  kapakların altı → kart üstü  ==  kart altı → logo üstü
olacak şekilde aşağı taşır. Logo: Instagram ölçüsü (bkz. logo_ig_olcu.py), alt orta.

Kullanım: python3 kaynak/uret_v5.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

K = Path(__file__).resolve().parent
CIKTI = K.parent / "cikti" / "beykoz-final-oxford-big-read-v5.jpg"
W, H = 1080, 1440
LOGO_H, LOGO_ALT = 206, 52

# --- zemin (uret_v2 ile aynı) ---
zemin = Image.open(K / "genisletilmis-v2.png").convert("RGB")
orj = Image.open(K / "chatgpt-v1.png").convert("RGB")
OX, OY, F = 70, 1, 40
m = Image.new("L", orj.size, 0)
ImageDraw.Draw(m).rectangle((F, 0, orj.width - F, orj.height - F), fill=255)
zemin.paste(orj, (OX, OY), m.filter(ImageFilter.GaussianBlur(F / 2)))
hw = round(zemin.height * W / H)
x0 = (zemin.width - hw) // 2
img = zemin.crop((x0, 0, x0 + hw, zemin.height)).resize((W, H), Image.LANCZOS)

# --- kartı bul (lacivert pikseller) ---
p = img.load()
xs, ys = [], []
for y in range(850, 1080):
    for x in range(150, 930):
        r, g, b = p[x, y]
        if b > r + 40 and r < 80 and g < 80:
            xs.append(x); ys.append(y)
nx0, ny0, nx1, ny1 = min(xs), min(ys), max(xs) + 1, max(ys) + 1
KEN = 7                      # beyaz kenar çizgisi
cx0, cy0, cx1, cy1 = nx0 - KEN, ny0 - KEN, nx1 + KEN, ny1 + KEN
kart_h = cy1 - cy0
yaricap = (ny1 - ny0) // 2 + KEN

PAD = 22                     # gölge payı (kesilen alan)
bx0, by0, bx1, by1 = cx0 - PAD, cy0 - 4, cx1 + PAD, cy1 + PAD + 8
kart = img.crop((bx0, by0, bx1, by1))
km = Image.new("L", kart.size, 0)
ImageDraw.Draw(km).rounded_rectangle((PAD - 3, 1, kart.width - PAD + 3, kart.height - PAD - 8 + 3),
                                     radius=yaricap + 3, fill=255)
km = km.filter(ImageFilter.GaussianBlur(2))

# --- eski yeri doldur: her satırda soldaki ve sağdaki zemin arasında yatay geçiş ---
DX, DT, DB = 40, 2, 34          # dolgu payları (yan, üst, alt) — eski kartın gölgesi/parıltısı da silinsin
fx0, fy0, fx1, fy1 = cx0 - DX, cy0 - DT, cx1 + DX, cy1 + DB
dol = Image.new("RGB", (fx1 - fx0, fy1 - fy0))
dp = dol.load()
for yy in range(fy0, fy1):
    L = p[fx0 - 4, yy]; R = p[fx1 + 4, yy]
    for xx in range(fx1 - fx0):
        t = xx / (fx1 - fx0 - 1)
        dp[xx, yy - fy0] = tuple(round(L[i] * (1 - t) + R[i] * t) for i in range(3))
dol = dol.filter(ImageFilter.GaussianBlur(3))
dm = Image.new("L", dol.size, 0)
ImageDraw.Draw(dm).rectangle((10, 0, dol.width - 10, dol.height - 10), fill=255)
img.paste(dol, (fx0, fy0), dm.filter(ImageFilter.GaussianBlur(5)))

# --- eşit boşluk hesabı ---
# kapakların kart genişliğindeki en alt noktası: kart üstünden yukarı doğru zeminden farklı ilk satır
def zemin_mi(c):
    r, g, b = c
    return b > 200 and b > r + 15 and g > 170
kapak_alt = 0
for x in range(cx0, cx1, 4):
    y = cy0 - 3
    while y > 700 and zemin_mi(p[x, y]):
        y -= 1
    kapak_alt = max(kapak_alt, y + 1)
logo_ust = H - LOGO_ALT - LOGO_H
bosluk = (logo_ust - kapak_alt - kart_h) / 2
yeni_y = round(kapak_alt + bosluk)
img.paste(kart, (bx0, by0 + (yeni_y - cy0)), km)

# --- logo ---
logo = Image.open(K / "logo-dikey-ig.png").convert("RGBA")
logo = logo.crop(logo.getbbox())
lw = round(logo.width * LOGO_H / logo.height)
logo = logo.resize((lw, LOGO_H), Image.LANCZOS)
img.paste(logo, ((W - lw) // 2, logo_ust), logo)
img.save(CIKTI, quality=95)
print(CIKTI.name, f"kapak_alt={kapak_alt} kart={cy0}->{yeni_y} h={kart_h} bosluk={bosluk:.1f} logo_ust={logo_ust}")
