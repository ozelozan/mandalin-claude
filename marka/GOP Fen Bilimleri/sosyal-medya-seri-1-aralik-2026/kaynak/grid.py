# Instagram profil ızgarası önizlemeleri (en yeni sol üstte).
# dengeli: 1 ve 3 görselli, 2 ve 4 sade  |  tamami-gorselli: 4 postun hepsi ChatGPT görselli
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent.parent
PL = 'referans/premium-lig-ozan-v2.webp'
SETS = {
    'dengeli': ['GOP_04_2028-lgs-kayit_krem_1080x1350.png', 'GOP_02_5-6-7-sinif-kayit_komur_1080x1350.png'],
    'tamami-gorselli': ['alternatif/GOP_v2-ChatGPT_04_2028-lgs-kayit_krem_1080x1350.png', 'alternatif/GOP_v2-ChatGPT_02_5-6-7-sinif-kayit_komur_1080x1350.png'],
    '2028-hardal': ['GOP_04_2028-lgs-kayit_HARDAL-secenek_1080x1350.png', 'alternatif/GOP_v2-ChatGPT_02_5-6-7-sinif-kayit_komur_1080x1350.png'],
}
w, h, g = 360, 450, 6
def grid(p4, p2):
    order = ['referans/bursluluk-hediyeli-v4.png', p4, 'GOP_03_1-5-yillik-kurs_krem_1080x1350.png',
             p2, 'GOP_01_maarif-deneme-kulubu_krem_1080x1350.png', PL]
    img = Image.new('RGB', (3*w + 2*g, 2*h + g), 'white')
    for i, f in enumerate(order):
        img.paste(Image.open(D/f).convert('RGB').resize((w, h), Image.LANCZOS), ((i % 3)*(w+g), (i//3)*(h+g)))
    return img
out = {}
for k, (p4, p2) in SETS.items():
    if not ((D/p4).exists() and (D/p2).exists()): print('atlandı (dosya yok):', k); continue
    out[k] = grid(p4, p2); out[k].save(D/f'onizleme-izgara-{k}.jpg', quality=90)
# yan yana karşılaştırma (iki set de varsa)
if 'dengeli' not in out and '2028-hardal' in out:
    F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 34)
    a, b = out['tamami-gorselli'], out['2028-hardal']
    c = Image.new('RGB', (a.width*2 + 60, a.height + 80), 'white'); d = ImageDraw.Draw(c)
    c.paste(a, (0, 80)); c.paste(b, (a.width + 60, 80))
    d.text((10, 22), 'A — 2028 LGS krem', fill=(31, 27, 24), font=F)
    d.text((a.width + 70, 22), 'B — 2028 LGS hardal', fill=(31, 27, 24), font=F)
    c.save(D/'onizleme-izgara-2028-secenek.jpg', quality=88)
if len(out) == 2 and 'dengeli' in out:
    F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 34)
    a, b = out['tamami-gorselli'], out['dengeli']
    c = Image.new('RGB', (a.width*2 + 60, a.height + 80), 'white'); d = ImageDraw.Draw(c)
    c.paste(a, (0, 80)); c.paste(b, (a.width + 60, 80))
    d.text((10, 22), 'A — Tamamı görselli (alternatifler)', fill=(31, 27, 24), font=F)
    d.text((a.width + 70, 22), 'B — Dengeli (2 ve 4 sade)', fill=(31, 27, 24), font=F)
    c.save(D/'onizleme-izgara-karsilastirma.jpg', quality=88)
