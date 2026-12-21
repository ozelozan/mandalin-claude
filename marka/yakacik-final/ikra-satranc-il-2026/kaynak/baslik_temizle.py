# ikra-zemin-kursu.png'deki eğik "TEBRİKLER İKRA!" başlığını siler (zemin rötuşla doldurulur) -> ikra-zemin-v3.png
import numpy as np
from PIL import Image, ImageFilter
from skimage.restoration import inpaint_biharmonic
im = Image.open("ikra-zemin-kursu.png").convert("RGB")
X0, Y0, X1, Y1 = 50, 72, 1080, 238
bolge = im.crop((X0, Y0, X1, Y1))
a = np.asarray(bolge).astype(int)
yazi = (a[..., 0] > 120) & (a[..., 1] > 70) & (a[..., 1] > a[..., 2] + 10) | (a.sum(-1) > 360)
# başlık şeridinin tamamı (gölge/kontur izleri dahil) kenarlardan doldurulur
m = Image.new("L", bolge.size, 0); m.paste(255, (10, 4, bolge.width-10, bolge.height-6))
k = 4
kb = bolge.resize((bolge.width//k, bolge.height//k), Image.LANCZOS)
km = np.asarray(m.resize(kb.size, Image.NEAREST)) > 0
dol = inpaint_biharmonic(np.asarray(kb)/255.0, km, channel_axis=-1)
dol = Image.fromarray((np.clip(dol, 0, 1)*255).astype("uint8")).resize(bolge.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
yumusak = m.filter(ImageFilter.GaussianBlur(4))
bolge = Image.composite(dol, bolge, yumusak)
# hafif film greni, dolgu bölgesi düz plastik görünmesin
gr = np.random.default_rng(1).normal(0, 2.2, (bolge.height, bolge.width, 1))
b = np.clip(np.asarray(bolge).astype(float) + gr*(np.asarray(yumusak)[..., None]/255), 0, 255).astype("uint8")
im.paste(Image.fromarray(b), (X0, Y0))
im.save("ikra-zemin-v3.png")
im.crop((0, 40, 1092, 300)).save("/private/tmp/claude-501/s/688621789040/bas.png")
