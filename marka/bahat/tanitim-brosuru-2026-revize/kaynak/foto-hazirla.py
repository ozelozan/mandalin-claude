# Kutu fotoğrafları: renk sapmasını hafif düzelt, aç, 2:1 kutu oranına kırp (41x20,5 mm @ ~700 dpi).
import sys,cv2,numpy as np
from PIL import Image,ImageOps
from pathlib import Path
S,B=map(Path,sys.argv[1:3]);G=B/'2026/Bahat Kurs Gaziosmanpaşa';T=B/'2026/Bahat Kurs Sultangazi';out=Path('gorsel/kutu');out.mkdir(exist_ok=True)
# ad: (dosya, dikey merkez 0-1, beyaz dengesi gücü, genişlik oranı, yatay merkez)
L=dict(
 sinif_mor=(S/'k_mor.png',.68,.3,1,.5), sinif_mavi=(T/'bahat sultangazi-4.jpg',.535,.0,1,.5), sinif_yesil=(T/'bahat sultangazi-5.jpg',.57,.0,1,.5), sinif_kahve=(T/'bahat sultangazi-1.jpg',.575,.0,1,.5),
 birebir=(S/'k_birebir.png',.52,.8,.86,.42), math=(S/'k_math.png',.49,.6,1,.5), rehber=(S/'k_rehber.png',.52,.5,1,.5), ofis=(G/'IMG_4221.JPG.jpeg',.5,.0,.86,.5),
 calisma=(S/'k_calisma.png',.66,.4,1,.5), kut_arka=(S/'m_kut_arka3.png',.50,.4,1,.5), kut_cikmaz=(S/'m_kut_cikmaz.png',.50,.4,1,.5), kut_mahzen=(S/'m_kut_mahzen.png',.50,.0,1,.5),
 teras=(S/'m_teras.png',.50,.0,1,.5), alacati=(S/'m_alacati.png',.50,.2,1,.5), kafe=(S/'k_kafe.png',.62,.6,1,.5), sari=(S/'k_sari.png',.66,.0,1,.5), turuncu=(S/'k_turuncu.png',.66,.0,1,.5), lobi=(S/'k_lobi.png',.55,.0,1,.5))
for ad,(f,cy,wb,wr,cx) in L.items():
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');W,H=im.size;w=W*wr;h=w/2.21
    y=min(max(cy*H-h/2,0),H-h)
    if ad.startswith(('kut_','teras','alacati')): y=min(y,.632*H-h)   # videodaki isim bandının üstünde kal
    x=min(max(cx*W-w/2,0),W-w)
    im=im.crop([round(v) for v in (x,y,x+w,y+h)]).resize((1160,525),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)/255
    if wb:
        m=np.percentile(a.reshape(-1,3),92,axis=0);a=a*(1+wb*(m.max()/m-1))
    l=a.mean();g=np.clip(np.log(.52)/np.log(max(l,.05)),.62,1.05);a=np.clip(a,0,1)**g
    Image.fromarray((a*255).astype(np.uint8)).save(out/f'{ad}.jpg',quality=94,subsampling=0)
# v2 büyük fotoğraflar (86x59 mm, 1,46:1): ad: (dosya, yatay merkez, dikey merkez, genişlik oranı, beyaz dengesi)
B2=dict(sinif_mor=(S/'k_mor.png',.5,.6,1,.3),sinif_mavi=(T/'bahat sultangazi-4.jpg',.5,.6,1,0),kut_arka=(S/'m_kut_arka3.png',.5,.44,1,.4),kut_cikmaz=(S/'m_kut_cikmaz.png',.5,.44,1,.4))
for ad,(f,cx,cy,wr,wb) in B2.items():
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');W,H=im.size;w=W*wr;h=w/1.46
    if h>H: h=H;w=h*1.46
    x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h)
    a=np.asarray(im.crop([round(q) for q in (x,y,x+w,y+h)]).resize((1460,1000),Image.LANCZOS)).astype(np.float32)/255
    if wb: m=np.percentile(a.reshape(-1,3),92,axis=0);a=a*(1+wb*(m.max()/m-1))
    l=a.mean();g=np.clip(np.log(.52)/np.log(max(l,.05)),.62,1.05);a=np.clip(a,0,1)**g
    Image.fromarray((a*255).astype(np.uint8)).save(out/f'b_{ad}.jpg',quality=94,subsampling=0)
v=Image.open('/Volumes/Mini_MAN/mandalin-claude/marka/kurum_logolar/bahat logo.png').convert('RGBA');v=v.crop((1697,80,v.width,365))
a=np.array(v);a[...,3]=np.where(a[...,3]<200,0,a[...,3]);Image.fromarray(a).save('gorsel/vip.png')
