# GOP Fen Bilimleri — Maarif (ön) + Premium Lig (arka) A5 broşür. Sayfa 152x214 mm (A5 + 2 mm taşma).
# Arka yüz: Ozan'ın Illustrator dosyasının (girdi/premium-lig.ai, 1. artboard 1080x1350) vektör olarak yerleştirilmesi.
# Post 4:5, A5 daha uzun: artboard üç parçaya bölünür (başlık / yayın ızgarası + kupa / logo bandı), düz renkli
# satırlardan kesilir ve aralara aynı renkte boşluk eklenir. Hiçbir öğe yeniden çizilmez, ölçek tek (152 mm / 1080 pt).
# Alt bantlara adres + web satırı eklenir (on.js şeridi). Ön yüz kaynak/on.js ile cikti/_on.pdf olarak üretilir; bu betik ikisini birleştirir ve 300 dpi önizleme çıkarır.
import fitz
from pathlib import Path
R = Path(__file__).resolve().parent.parent
MM = 72 / 25.4
PW, PH = 152 * MM, 214 * MM
src = fitz.open(R / 'girdi/premium-lig.ai')
s = PW / 1080
OR, KO = (1, 153 / 255, 0), (33 / 255, 26 / 255, 22 / 255)
# kesim satırları (artboard pt): 0-440 başlık, 440-1190 ızgara + kupa, 1190-1350 logo bandı
UST, ARA = 4 * MM, 7 * MM                      # üste ve başlık-ızgara arasına eklenen turuncu
A0, A1, B1, C1 = 0, 440, 1190, 1350
C0, C2 = 1210, 1328                             # logo bandının içerik satırları (üst/alt düz koyu kenarlar hariç)

doc = fitz.open()
on = fitz.open(R / 'cikti/_on.pdf'); doc.insert_pdf(on)
p = doc.new_page(width=PW, height=PH)
hA, hB, hC = (A1 - A0) * s, (B1 - A1) * s, (C1 - B1) * s
yB = UST + hA + ARA
yC = yB + hB
p.draw_rect(fitz.Rect(0, 0, PW, yC), color=None, fill=OR)
p.draw_rect(fitz.Rect(0, yC, PW, PH), color=None, fill=KO)
p.show_pdf_page(fitz.Rect(0, UST, PW, UST + hA), src, 0, clip=fitz.Rect(0, A0, 1080, A1))
p.show_pdf_page(fitz.Rect(0, yB, PW, yC), src, 0, clip=fitz.Rect(0, A1, 1080, B1))
# logo bandı içeriği üstte, altında adres + web şeridi (on.js üretir, 8 mm); yazının altı sayfa kenarından ~8,6 mm (kesimden ~6,6 mm) yukarıda
ad = fitz.open(R / 'cikti/_adres.pdf'); hS = 8 * MM
yS = PH - 6.5 * MM - hS
hC = (C2 - C0) * s
yCc = yC + (yS - yC - hC) / 2
p.show_pdf_page(fitz.Rect(0, yCc, PW, yCc + hC), src, 0, clip=fitz.Rect(0, C0, 1080, C2))
p.show_pdf_page(fitz.Rect(0, yS, PW, yS + hS), ad, 0)
out = R / 'cikti'
doc.save(out / 'GOP_maarif-premium-lig_brosur_A5_baski.pdf', garbage=3, deflate=True)
print('arka: başlık', round(UST / MM, 1), 'ızgara', round(yB / MM, 1), 'bant', round(yC / MM, 1), 'mm; bant içerik kayması', round((yCc - yC) / MM, 1), 'mm')
for i, ad in enumerate(['on', 'arka']):
    doc[i].get_pixmap(dpi=300).save(out / f'GOP_maarif-premium-lig_brosur_A5_{ad}_onizleme.png')
(out / '_on.pdf').unlink(); (out / '_adres.pdf').unlink()
