# ChatGPT'nin yandaki kızları sildiği görselin üstüne, öğrencinin ORİJİNAL piksellerini
# (yüz, saç, eller, kupa, madalya, gövde) hizalayıp geri basar. Yüz/saç/el AI'dan gelmez.
import numpy as np
from PIL import Image, ImageFilter
S = 3.0                                   # girdi kırpımı 380x460 -> 1140x1380
ai = Image.open("halime-chatgpt.png").convert("RGB")
org = Image.open("chatgpt-girdi.jpg").convert("RGB").resize(ai.size, Image.LANCZOS)
A = np.asarray(ai.convert("L"), float); O = np.asarray(org.convert("L"), float)
# Yüz+gövde bölgesinde en iyi kaydırmayı ve ölçeği ara
best = None
for sc in np.arange(0.96, 1.045, 0.01):
    o2 = org.resize((round(ai.width*sc), round(ai.height*sc)), Image.LANCZOS)
    O2 = np.asarray(o2.convert("L"), float)
    for dx in range(-40, 41, 2):
        for dy in range(-40, 41, 2):
            # AI'daki yüz bölgesi
            y0, y1, x0, x1 = 260, 700, 470, 700
            oy0, ox0 = y0 - dy, x0 - dx
            if oy0 < 0 or ox0 < 0 or oy0+(y1-y0) > O2.shape[0] or ox0+(x1-x0) > O2.shape[1]: continue
            a = A[y0:y1, x0:x1]; b = O2[oy0:oy0+(y1-y0), ox0:ox0+(x1-x0)]
            a = (a-a.mean())/a.std(); b = (b-b.mean())/b.std()
            c = (a*b).mean()
            if best is None or c > best[0]: best = (c, sc, dx, dy)
print("hizalama", best)
c, sc, dx, dy = best
o2 = org.resize((round(ai.width*sc), round(ai.height*sc)), Image.LANCZOS)
yer = Image.new("RGB", ai.size); yer.paste(o2.filter(ImageFilter.UnsharpMask(3, 90, 2)), (dx, dy))  # hafif netlik, şekil değişmez
# Maske: halime-dekupe alfası (sol-kirp koordinatı) -> girdi koordinatı (+135,+70) -> ölçek
m0 = Image.open("ham-sol.png").getchannel("A")
from ayir_maske import maske
m = maske(m0)                                     # 150x380, komşular hariç
tam = Image.new("L", (380, 460)); tam.paste(m, (135, 70))
tam = tam.resize((round(380*S*sc), round(460*S*sc)), Image.LANCZOS)
M = Image.new("L", ai.size); M.paste(tam, (dx, dy))
M = M.filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(5))
out = Image.composite(yer, ai, M)
out.save("halime-foto.png"); M.save("halime-maske.png")
# Tasarım kadrajı: üstteki bayrak parçası atılır, öğrenci büyür (oran ~0.78)
out.crop((170, 205, 1000, 1268)).save("halime-foto-kirp.png")
