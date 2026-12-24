# ana-sayfa.html + logo SVG + foto/ -> cikti/index.html (tek dosya, fotoğraflar gömülü)
import re,base64,pathlib
k=pathlib.Path(__file__).resolve().parent; L=k.parents[2]/'logo/cikti'
svg=lambda n:re.sub(r'\bid="[^"]*"','',re.sub(r'<\?xml.*?\?>|<!--.*?-->','',(L/n).read_text(),flags=re.S)).strip()
t=(k/'ana-sayfa.html').read_text()
for a,b in {'@@LOGO@@':'takip-prime-logo-yatay.svg','@@LOGOK@@':'takip-prime-logo-yatay-koyu-zemin.svg','@@AMBLEM@@':'takip-prime-amblem-koyu-zemin.svg'}.items(): t=t.replace(a,svg(b))
t=t.replace('@@HARITA@@',(k/'harita.svg').read_text())
# her fotoğraf bir kez gömülür, img[data-f] ile dağıtılır
F={p.stem:f'data:image/{"webp" if p.suffix==".webp" else "jpeg"};base64,'+base64.b64encode(p.read_bytes()).decode() for p in sorted((k/'foto').glob('*.*')) if p.suffix in('.jpg','.webp')}
t=re.sub(r'data-f="([^"]+)"',lambda m:f'src="{F[m[1]]}"',t)
(k.parent/'cikti/index.html').write_text(t); print(len(t)//1024,'KB')
