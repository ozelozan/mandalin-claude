# ornek.html + logo SVG'leri -> cikti/index.html (tek dosya)
import re,pathlib
k=pathlib.Path(__file__).resolve().parent; L=k.parents[2]/'logo/cikti'
svg=lambda n:re.sub(r'\bid="[^"]*"','',re.sub(r'<\?xml.*?\?>|<!--.*?-->','',(L/n).read_text(),flags=re.S)).strip()
t=(k/'ornek.html').read_text()
t=t.replace('@@LOGO@@',svg('takip-prime-logo-yatay.svg')).replace('@@LOGOK@@',svg('takip-prime-logo-yatay-koyu-zemin.svg'))
(k.parent/'cikti/index.html').write_text(t); print(len(t))
