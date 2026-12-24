# RGB broşür PDF'ini baskı için CMYK'ya (Coated FOGRA39) çevirir; yazılar vektör kalır, koyu metin K100 olur.
# v2: uret2.py ham çıktısını çevirir, sonra özgün deneme sayfasını kendi CMYK'sıyla ekler. Kullanım: cmyk2.py C
import sys,re,io,os
import fitz
from PIL import Image,ImageCms
K=sys.argv[1];os.chdir(os.path.dirname(os.path.abspath(__file__)))
ICC='/Library/Application Support/Adobe/Color/Profiles/Recommended/CoatedFOGRA39.icc'
srgb=ImageCms.createProfile('sRGB')
tr=ImageCms.buildTransform(srgb,ICC,'RGB','CMYK',renderingIntent=1,flags=0x2000)  # göreli + siyah nokta telafisi
src=f'ham-{K}.pdf';out=f'../cikti/Bahat-Tanitim-Brosuru-v2-kapak-{K}-BASKI-CMYK.pdf'
d=fitz.open(src);tablo={}
def renk(m):
    r,g,b=[round(float(v)*255) for v in m.group(1).split()]
    if (r,g,b)==(255,255,255): c=(0,0,0,0)
    elif max(r,g,b)<=52: c=(0,0,0,1)
    else: c=[round(v/255,2) for v in ImageCms.applyTransform(Image.new('RGB',(1,1),(r,g,b)),tr).getpixel((0,0))]
    tablo[r,g,b]=[round(v*100) for v in c]
    return (' '.join(f'{v:g}' for v in c)+(' k' if m.group(2)==b'rg' else ' K')).encode()
for x in range(1,d.xref_length()):
    if not d.xref_is_stream(x): continue
    if d.xref_get_key(x,'Subtype')[1]=='/Image':
        if 'ICCBased' not in d.xref_get_key(x,'ColorSpace')[1]: continue
        w,h=[int(d.xref_get_key(x,k)[1]) for k in('Width','Height')]
        if d.xref_get_key(x,'Filter')[1]=='/DCTDecode':
            im=Image.open(io.BytesIO(d.xref_stream_raw(x))).convert('RGB')
            b=io.BytesIO();ImageCms.applyTransform(im,tr).save(b,'JPEG',quality=95,subsampling=0)
            d.update_stream(x,b.getvalue(),compress=False)
            d.xref_set_key(x,'Filter','/DCTDecode');d.xref_set_key(x,'Decode','[1 0 1 0 1 0 1 0]')
        else:
            im=ImageCms.applyTransform(Image.frombytes('RGB',(w,h),d.xref_stream(x)),tr)
            d.update_stream(x,im.tobytes());d.xref_set_key(x,'DecodeParms','null')
        d.xref_set_key(x,'ColorSpace','/DeviceCMYK')
for p in d:
    for x in p.get_contents():
        d.update_stream(x,re.sub(rb'((?:[\d.]+ ){2}[\d.]+) (rg|RG)\b',renk,d.xref_stream(x)))
    p.set_bleedbox(p.mediabox)
i=d.get_new_xref();d.update_object(i,'<</N 4>>');d.update_stream(i,open(ICC,'rb').read())
o=d.get_new_xref();d.update_object(o,f'<</Type/OutputIntent/S/GTS_PDFX/OutputConditionIdentifier(FOGRA39)/RegistryName(http://www.color.org)/Info(Coated FOGRA39)/DestOutputProfile {i} 0 R>>')
d.xref_set_key(d.pdf_catalog(),'OutputIntents',f'[{o} 0 R]')
from uret2 import bitir
bitir(d,out)
for k,v in tablo.items(): print('RGB',k,'-> CMYK',v)
