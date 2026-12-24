# Photoshop dekupesi (fonu silinmiş PNG) -> renk halesi giderilmiş, kırpılmış webp: kenar.py giris.png cikis.webp
import sys; from PIL import Image,ImageFilter; import numpy as np
a=Image.open(sys.argv[1]).convert('RGBA'); a=a.crop(a.getchannel('A').point(lambda v:255*(v>20)).getbbox()); al=a.getchannel('A')
core=np.array(al.filter(ImageFilter.MinFilter(7)),float)/255; core[core<.97]=0; rgb=np.array(a.convert('RGB'),float)
bl=lambda x:np.array(Image.fromarray(x.astype('uint8')).filter(ImageFilter.GaussianBlur(5)),float)
w=bl(core*255)/255; f=np.stack([bl(rgb[...,i]*core)/np.maximum(w,.02) for i in range(3)],-1).clip(0,255)
m=core[...,None]; ok=(w>.03)[...,None]; o=np.where(m>0,rgb,np.where(ok,f,rgb*.5))
al=al.point(lambda v:max(0,min(255,int((v-40)*255/200))))
o=Image.fromarray(o.astype('uint8')); o.putalpha(al); o.thumbnail((1100,1300)); o.save(sys.argv[2],quality=88); print(o.size)
