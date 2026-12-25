# ana-sayfa.html + ic.py/ic.css/ic.js + logo SVG + foto/ -> cikti/index.html (tek dosya, fotoğraflar bir kez gömülü)
import re,base64,json,pathlib,sys
k=pathlib.Path(__file__).resolve().parent; L=k.parents[2]/'logo/cikti'; sys.path.insert(0,str(k)); sys.dont_write_bytecode=True
import ic
from yertutucu import isle
I=k.parents[3]/'mandalin-ajans/site-imzasi'
svg=lambda n:re.sub(r'\bid="[^"]*"','',re.sub(r'<\?xml.*?\?>|<!--.*?-->','',(L/n).read_text(),flags=re.S)).strip()
t=(k/'ana-sayfa.html').read_text().replace('@@ICCSS@@',(k/'ic.css').read_text()).replace('@@IC@@',ic.HTML).replace('@@ICJS@@',(k/'ic.js').read_text())
for a,b in {'@@LOGO@@':'takip-prime-logo-yatay.svg','@@LOGOK@@':'takip-prime-logo-yatay-koyu-zemin.svg','@@AMBLEM@@':'takip-prime-amblem-koyu-zemin.svg'}.items(): t=t.replace(a,svg(b))
n=ic.N; ve=lambda L:', '.join(L[:-1])+' ve '+L[-1] if len(L)>1 else L[0]; b1,_,b2=n['burs'].partition(' ')
for a,b in {'BITIS':n['bitis'],'BAS':n['baslangic'],'SNF':ic.SNF,'TARIH':n['tarih'],'GUN':ve([g[1] for g in n['gunler']]),'SN':str(len(n['seanslar'])),'SAAT':ve(n['seanslar']),'B1':b1,'B2':b2}.items(): t=t.replace(f'@@{a}@@',b)
t=t.replace('@@HARITA@@',(k/'harita.svg').read_text())
F={p.stem:f'data:image/{"webp" if p.suffix==".webp" else "jpeg"};base64,'+base64.b64encode(p.read_bytes()).decode() for p in sorted((k/'foto').glob('*.*')) if p.suffix in('.jpg','.webp')}
eksik=set(re.findall(r'<img data-f="([^"]+)"',t))-set(F); assert not eksik,eksik
bag={x for x in re.findall(r'href="#/([^"]*)"',t)}-set(ic.S)-{'','${y[3]}'}; assert not bag,('olmayan sayfa',bag)
t=t.replace('@@IMZA@@',(I/'imza.html').read_text().replace('@@MANDALIN@@','data:image/webp;base64,'+base64.b64encode((I/'mandalin-logo-168.webp').read_bytes()).decode()))
t=t.replace('@@IKON@@','<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,'+base64.b64encode((k/'simge/favicon.svg').read_bytes()).decode()+'">')
t=isle(t); t=t.replace('@@FOTO@@',json.dumps(F)); (k.parent/'cikti/index.html').write_text(t); print(len(t)//1024,'KB',len(ic.S),'iç sayfa')
