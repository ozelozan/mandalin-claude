# Instagram profil ızgarası önizlemesi (en yeni sol üstte)
import sys
from pathlib import Path
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent.parent
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'GOP_'
order = ['referans/bursluluk-hediyeli-v4.png', P+'04_2028-lgs-kayit_krem_1080x1350.png', P+'03_1-5-yillik-kurs_hardal_1080x1350.png',
         P+'02_5-6-7-sinif-kayit_komur_1080x1350.png', P+'01_maarif-deneme-kulubu_krem_1080x1350.png', 'referans/premium-lig-ozan.webp']
w, h, g = 360, 450, 6
img = Image.new('RGB', (3*w + 2*g, 2*h + g), 'white')
for i, f in enumerate(order):
    im = Image.open(D/f).convert('RGB').resize((w, h), Image.LANCZOS)
    img.paste(im, ((i % 3)*(w+g), (i//3)*(h+g)))
img.save(D/('onizleme-instagram-izgara' + ('-v2-chatgpt' if len(sys.argv) > 1 else '') + '.jpg'), quality=90)
