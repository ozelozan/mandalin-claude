# ornek.html + logo SVG'leri -> cikti/index.html (tek dosya)
import re,pathlib
k=pathlib.Path(__file__).resolve().parent; L=k.parents[2]/'logo/cikti'
svg=lambda n:re.sub(r'<\?xml.*?\?>|<!--.*?-->','',(L/n).read_text(),flags=re.S).strip()
t=(k/'ornek.html').read_text()
t=t.replace('@@AMBLEM@@',svg('takip-prime-amblem.svg')).replace('@@LOGO@@',re.sub(r'\bid="','id="kz-',svg('takip-prime-logo-koyu-zemin.svg')))
(k.parent/'cikti/index.html').write_text(t); print(len(t))
