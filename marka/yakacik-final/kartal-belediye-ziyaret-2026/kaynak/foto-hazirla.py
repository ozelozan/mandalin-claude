# Fotoğraf hazırlama: Magnific ile sola genişletilmiş kare + orijinal pikseller üstüne geri basılır
# (yüzler ve kişiler AI'dan geçmez), kişiler ortaya gelecek şekilde 4:5 kırpılır, hafif ton düzeltmesi.
from PIL import Image, ImageEnhance, ImageFilter
import pathlib
K = pathlib.Path(__file__).resolve().parent
orj = Image.open(K/"foto-orijinal.jpg").convert("RGB")
gen = Image.open(K/"foto-genisletilmis.png").convert("RGB").resize((988,1024), Image.LANCZOS)
X = 220
# orijinali yumuşak kenarla geri bas (sol kenarda 24 px geçiş)
mask = Image.new("L", orj.size, 255)
px = mask.load()
for x in range(24):
    for y in range(orj.size[1]):
        px[x,y] = int(255*x/24)
gen.paste(orj, (X,0), mask)
gen.save(K/"foto-birlesik.png")
# Koltuk kaldırma: Magnific retouch (precise) çıktısı yalnız maske içinde kullanılır; geri kalan pikseller aynen kalır.
from PIL import ImageFilter as _F
kol = Image.open(K/"foto-koltuksuz.png").convert("RGB").resize(gen.size, Image.LANCZOS)
mk = Image.open(K/"maske-koltuk.png").convert("L").filter(_F.GaussianBlur(2))
gen = Image.composite(kol, gen, mk)
# Üst kısım fotoğraf (1080x1030), alt kısım lacivert bant. Tavan kırpılır, kişiler yatayda ortada.
cx = 415; W = 830; H = round(W*1030/1080); Y0 = 175
kare = gen.crop((cx-W//2, Y0, cx-W//2+W, Y0+H)).resize((1080,1030), Image.LANCZOS)
kare = ImageEnhance.Brightness(kare).enhance(1.04)
kare = ImageEnhance.Contrast(kare).enhance(1.06)
kare = ImageEnhance.Color(kare).enhance(1.05)
kare = kare.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
kare.save(K/"foto-post.jpg", quality=95)
print("ok")
