# Eski sitedeki iki "Derecelerimiz" görselinden öğrenci portrelerini ayırır -> foto/der-*.jpg (daha iyi fotoğraf gelirse aynı adla değiştirin)
from PIL import Image,ImageEnhance
import pathlib
k=pathlib.Path(__file__).parent
for f,L in (('eski-site-1.png',[('kotil',320),('uslu',496),('karakutuk',680),('serbest',856),('koc',1036)]),('eski-site-2.jpg',[('acar',326),('altas',503),('oyman',686),('ayer',862),('turhan',1042),('ekberi',1219)])):
    i=Image.open(k/'dereceler'/f).convert('RGBA'); b=Image.new('RGBA',i.size,'white'); b.alpha_composite(i); b=b.convert('RGB')
    for a,y in L:
        p=b.crop((154-55,y-55,154+55,y+55)).resize((240,240),Image.LANCZOS)
        p=p.point([round(255*(v/255)**.82) for v in range(256)]*3); ImageEnhance.Sharpness(p).enhance(1.15).save(k/'foto'/f'der-{a}.jpg',quality=90)
