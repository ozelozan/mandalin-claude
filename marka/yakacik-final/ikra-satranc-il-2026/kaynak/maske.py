# İkra maskesi: Vision insan maskesi (ikra-maske-kaynak.png) ∪ kupa maskesi (kupa-ham.png, kupa-kirp ofseti 100,220).
# Kupanın altındaki masa/sandalye ayakları ve soldaki mavi masa kenarı çıkarılır.
from PIL import Image, ImageChops, ImageDraw
kisi = Image.open("ikra-maske-kaynak.png")
k = Image.open("kupa-ham.png").getchannel("A")
d = ImageDraw.Draw(k); d.rectangle((0, 179, 120, 200), fill=0); d.rectangle((0, 136, 44, 200), fill=0)
km = Image.new("L", kisi.size, 0); km.paste(k, (100, 220))
a = ImageChops.lighter(kisi.getchannel("A"), km)
src = Image.open("chatgpt-girdi.jpg").convert("RGBA"); src.putalpha(a)
src.crop(a.getbbox()).save("ikra-dekupe.png"); print(a.getbbox())
