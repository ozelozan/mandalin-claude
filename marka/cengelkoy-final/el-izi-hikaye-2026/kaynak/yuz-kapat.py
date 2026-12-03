# Grup fotoğrafında yalnızca öğrencilerin yüzlerini gülen yüz / çiçek çıkartmasıyla kapatır.
# Yüz kutuları kaynak/yuz.py (YuNet) çıktısından; öğretmenler (0,1,37) ve lamba/afiş yanlış tespitleri çıkarıldı.
from PIL import Image, ImageDraw
import math, random
KUTULAR = [[171,576,30,35],[209,620,22,26],[229,634,29,36],[239,583,25,29],[245,660,41,48],[289,561,26,33],
 [356,578,26,31],[384,638,28,28],[437,583,23,31],[497,570,25,31],[532,635,29,29],[597,573,23,26],[642,571,20,24],
 [653,626,23,26],[687,575,20,25],[732,598,22,30],[756,572,17,23],[800,572,18,23],[811,603,23,30],[861,567,22,24],
 [886,629,23,26],[899,571,18,24],[949,617,26,29],[952,566,17,23],[1003,563,20,25],[1011,611,27,27],[1037,550,23,27],
 [1094,572,18,25],[1138,616,21,29],[1155,580,24,32],[1196,584,31,34]]
EKSTRA = [[1222,562,22,26]]  # elle eklenen yüzler (x,y,w,h)
S = 8  # süperörnekleme
YAPRAK = ['#ff5a8a', '#ff8a1f', '#3fa9f5', '#9b5de5', '#e2231a', '#2ec4b6']

def gulen(d):
    D = 100 * S; c = Image.new('RGBA', (D, D), (0, 0, 0, 0)); g = ImageDraw.Draw(c)
    g.ellipse([3*S, 3*S, 97*S, 97*S], fill='#ffd23f', outline='#1b1f6e', width=5*S)
    g.ellipse([30*S, 32*S, 40*S, 47*S], fill='#1b1f6e'); g.ellipse([60*S, 32*S, 70*S, 47*S], fill='#1b1f6e')
    g.ellipse([18*S, 52*S, 30*S, 62*S], fill='#ff8fa3'); g.ellipse([70*S, 52*S, 82*S, 62*S], fill='#ff8fa3')
    g.arc([26*S, 38*S, 74*S, 78*S], 20, 160, fill='#1b1f6e', width=6*S)
    return c.resize((d, d), Image.LANCZOS)

def cicek(d, renk, n):
    D = 100 * S; c = Image.new('RGBA', (D, D), (0, 0, 0, 0)); g = ImageDraw.Draw(c)
    r = 17 * S
    for i in range(n):
        a = 2 * math.pi * i / n; x = 50*S + 31*S*math.cos(a); y = 50*S + 31*S*math.sin(a)
        g.ellipse([x-r, y-r, x+r, y+r], fill=renk, outline='#ffffff', width=2*S)
    g.ellipse([22*S, 22*S, 78*S, 78*S], fill='#ffd23f', outline='#ffffff', width=3*S)
    g.ellipse([37*S, 40*S, 44*S, 50*S], fill='#1b1f6e'); g.ellipse([56*S, 40*S, 63*S, 50*S], fill='#1b1f6e')
    g.arc([36*S, 42*S, 64*S, 66*S], 20, 160, fill='#1b1f6e', width=4*S)
    return c.resize((d, d), Image.LANCZOS)

img = Image.open('kaynak/orijinal/grup.jpg').convert('RGBA')
random.seed(7)
for i, (x, y, w, h) in enumerate(KUTULAR + EKSTRA):
    cx, cy = x + w/2, y + h/2 - h*0.05
    if i % 2 == 0:
        d = int(max(w, h) * 1.45); st = gulen(d)
    else:
        d = int(max(w, h) * 1.95); st = cicek(d, YAPRAK[(i//2) % len(YAPRAK)], 6 if i % 4 == 1 else 8)
    st = st.rotate(random.uniform(-12, 12), resample=Image.BICUBIC, expand=True)
    gol = Image.new('RGBA', st.size, (0, 0, 0, 0)); a = st.split()[3].point(lambda v: int(v*0.35))
    gol.putalpha(a); gol = Image.composite(Image.new('RGBA', st.size, (0, 0, 0, 90)), gol, a)
    px, py = int(cx - st.width/2), int(cy - st.height/2)
    img.alpha_composite(st, (px, py))
img.convert('RGB').save('gorseller/grup-yuzler-kapali.jpg', quality=94)
print('tamam', len(KUTULAR + EKSTRA))
