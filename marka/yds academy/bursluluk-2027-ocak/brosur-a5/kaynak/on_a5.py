# YDS Academy bursluluk görseli (4:5, 3375x4219, 300 dpi) → A5 ön yüz (152x214 mm, 2 mm taşmalı, 300 dpi).
# Görsel 149 mm genişliğe iner (yan 1,5 mm'ler taşma payında kalır, kenar sütunu uzatılır) → soldaki yazılar kesimden ≥6 mm.
# Üste düz sarı, alttaki beyaz iletişim bandının altına/üstüne düz beyaz eklenir; bant beyaz alanda dikey ortalanır.
from PIL import Image
from pathlib import Path
R = Path(__file__).resolve().parent.parent
MM = 300 / 25.4
PW, PH = round(152 * MM), round(214 * MM)          # 1795 x 2528
src = Image.open(R / 'girdi/on-orijinal.jpg').convert('RGB')
SW, SH = src.size
CUT = 3485                                          # sarı alan bitişi, beyaz bant başlangıcı
w = round(149 * MM); s = w / SW
TOP = round(12 * MM)                                # üstte eklenen düz sarı
YEL, WHT = src.getpixel((10, 5)), (255, 255, 255)

ust = src.crop((0, 0, SW, CUT)).resize((w, round(CUT * s)), Image.LANCZOS)
bant = src.crop((0, CUT, SW, SH)).resize((w, round((SH - CUT) * s)), Image.LANCZOS)
pg = Image.new('RGB', (PW, PH), WHT)
pg.paste(YEL, (0, 0, PW, TOP))
x0 = (PW - w) // 2
pg.paste(ust, (x0, TOP))
# yan taşma payı: kenar sütunlarını uzat
yb = TOP + ust.height
pg.paste(ust.crop((0, 0, 1, ust.height)).resize((x0, ust.height)), (0, TOP))
pg.paste(ust.crop((w - 1, 0, w, ust.height)).resize((PW - x0 - w, ust.height)), (x0 + w, TOP))
# beyaz bant: kalan beyaz alanda dikey ortala
bos = PH - yb
pg.paste(bant, (x0, yb + (bos - bant.height) // 2))
pg.save(R / 'girdi/on-a5.png', dpi=(300, 300))
print('ön', pg.size, 'sarı üst', TOP, 'görsel', ust.size, 'beyaz alan mm', round(bos / MM, 1), 'bant mm', round(bant.height / MM, 1))
