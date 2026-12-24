# Deneme kulübü sayfasındaki yayınevi logolarını ve kartalı 17 Eylül broşür PDF'inden 900 dpi keser.
import fitz,sys,os
import numpy as np
from PIL import Image
d=fitz.open(sys.argv[1]);p=d[1];k=p.rect.width/2000;os.makedirs('gorsel/yayin',exist_ok=True)
def kes(x0,y0,x1,y1,dpi=900):
    m=p.get_pixmap(dpi=dpi,clip=fitz.Rect(x0*k,y0*k,x1*k,y1*k));return Image.frombytes('RGB',(m.width,m.height),m.samples)
A=[709,789,869,949,1028,1108,1188];B=[709,794,880,965,1050,1136,1221]
for ad,X,w,Y,h in (('yks',A,74,(146,220,293),53),('lgs',B,79,(603,685,767),57)):
    for r,y in enumerate(Y):
        for c,x in enumerate(X):
            if r==2 and c==6: continue
            kes(x+1.5,y+1.5,x+w-1.5,y+h).save(f'gorsel/yayin/{ad}-{r*7+c+1:02d}.png')
for ad,box in (('kartal',(790,28,917,134)),):
    a=np.asarray(kes(*box,dpi=1200)).astype(float);bg=np.percentile(a[...,0],50);al=np.clip((a[...,0]-bg-55)/(255-bg-75),0,1)
    o=np.zeros(a.shape[:2]+(4,),np.uint8);o[...,:3]=255;o[...,3]=(al*255).astype(np.uint8);Image.fromarray(o).save('gorsel/kartal.png')
if len(sys.argv)>2:
    kes(700,140,1310,370,300).save(sys.argv[2]+'/z1.png');kes(700,597,1310,845,300).save(sys.argv[2]+'/z2.png')
