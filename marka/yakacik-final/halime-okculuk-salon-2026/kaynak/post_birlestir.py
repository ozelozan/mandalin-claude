# ChatGPT okçuluk postu (halime-post-chatgpt-1.png) -> 1080x1350 teslim.
# 1) Kızın yüz/saç/el/kupa bölgesi ChatGPT'nin çizimi yerine ORİJİNAL fotoğraf pikselleriyle değiştirilir
#    (halime-foto.png, orijinal pikseller birlestir.py ile zaten basılı) — ölçek+kaydırma korelasyonla hizalanır.
# 2) Kurum logosu orijinal dosyadan (amblem + beyaz yazı) alt ortaya büyük basılır.
import numpy as np
from PIL import Image, ImageFilter
from skimage.feature import match_template

tas = Image.open("halime-post-chatgpt-1.png").convert("RGB")
src = Image.open("halime-foto.png").convert("RGB")
msk = Image.open("halime-maske.png").convert("L")
T = np.asarray(tas.convert("L"), float)

# Şablon: kaynakta yüz + gövde üstü + eller (maske kutusunun üst kısmı)
bx0, by0, bx1, by1 = msk.getbbox()
ty1 = by0 + int((by1 - by0) * 0.42)
best = None
for s in np.arange(0.70, 1.20, 0.01):
    sw, sh = round(src.width * s), round(src.height * s)
    S = np.asarray(src.resize((sw, sh), Image.LANCZOS).convert("L"), float)
    tpl = S[int(by0*s):int(ty1*s), int(bx0*s):int(bx1*s)]
    r = match_template(T[150:800, 250:850], tpl)
    iy, ix = np.unravel_index(np.argmax(r), r.shape)
    if best is None or r[iy, ix] > best[0]:
        best = (r[iy, ix], s, ix + 250 - int(bx0*s), iy + 150 - int(by0*s))
print("hizalama skor=%.3f ölçek=%.2f dx=%d dy=%d" % best)
_, s, dx, dy = best
sw, sh = round(src.width * s), round(src.height * s)
yer = Image.new("RGB", tas.size); yer.paste(src.resize((sw, sh), Image.LANCZOS), (dx, dy))
M = Image.new("L", tas.size); M.paste(msk.resize((sw, sh), Image.LANCZOS), (dx, dy))
# yalnız üst gövde (yüz, saç, eller, kupa, madalya); bacaklar ChatGPT'den
kes = Image.new("L", tas.size, 0); kes.paste(255, (0, 0, tas.width, dy + int(by0*s) + int((by1-by0)*s*0.50)))
M = Image.fromarray(np.minimum(np.asarray(M), np.asarray(kes)))
M = M.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(4))
# Renk eşitleme: orijinal piksellerin kanal ortalama/sapması tasarımdaki aynı bölgeye çekilir (şekil değişmez)
Y = np.asarray(yer, float); A = np.asarray(tas, float); m = np.asarray(M) > 200
for c in range(3):
    ys, as_ = Y[..., c][m], A[..., c][m]
    Y[..., c] = (Y[..., c] - ys.mean()) / ys.std() * as_.std() + as_.mean()
yer = Image.fromarray(np.clip(Y, 0, 255).astype("uint8"))
out = Image.composite(yer, tas, M)
out.save("halime-post-yuzlu.png")

# 4:5 tuval + orijinal logo (tuval.py)
from tuval import tuval, logo
logo(tuval(out)).save("../halime-okculuk-post-chatgpt.png")
