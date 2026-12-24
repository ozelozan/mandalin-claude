# Logo ambleminden sekme/telefon simgeleri ve paylaşım görseli -> simge/   (Chromium: ~/tools/chromium)
import re,subprocess,pathlib,time,base64
from PIL import Image
k=pathlib.Path(__file__).resolve().parent; L=k.parents[2]/'logo/cikti'; o=k/'simge'; o.mkdir(exist_ok=True)
s=re.sub(r'<title>.*?</title>\s*|\s*(id|role|aria-label)="[^"]*"','',(L/'takip-prime-amblem.svg').read_text(),flags=re.S)
(o/'favicon.svg').write_text(s)
C=next((pathlib.Path.home()/'tools/chromium/browsers').glob('chromium-*/chrome-mac/Chromium.app/Contents/MacOS/Chromium'))
def cek(html,w,h,out,seffaf=False):
    f=o/'_g.html'; f.write_text('<!DOCTYPE html><meta charset=utf-8>'+html); out.unlink(missing_ok=True)
    p=subprocess.Popen([C,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h+200}',f'--screenshot={out}','--virtual-time-budget=4000']+(['--default-background-color=00000000'] if seffaf else [])+[f'file://{f}'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
    for _ in range(60):
        time.sleep(.3)
        if out.exists() and out.stat().st_size: time.sleep(.4); break
    p.kill(); p.wait(); f.unlink(); Image.open(out).crop((0,0,w,h)).save(out)
cek('<style>body{margin:0}svg{display:block;width:1024px;height:1024px}</style>'+s,1024,1024,o/'_b.png',True)
b=Image.open(o/'_b.png').convert('RGBA'); b=b.crop(b.getbbox()); n=max(b.size); q=Image.new('RGBA',(n,n)); q.paste(b,((n-b.width)//2,(n-b.height)//2))
def yap(px,ad,pay=0,zemin=None):
    i=round(px*(1-2*pay)); c=Image.new('RGBA',(px,px),zemin or (0,0,0,0)); m=q.resize((i,i),Image.LANCZOS); c.alpha_composite(m,((px-i)//2,)*2); (c.convert('RGB') if zemin else c).save(o/ad,optimize=True); return c
yap(48,'favicon-48.png'); yap(192,'icon-192.png'); yap(512,'icon-512.png',.06,(255,255,255,255)); yap(180,'apple-touch-icon.png',.09,(255,255,255,255))
q.resize((256,256),Image.LANCZOS).save(o/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
logo=re.sub(r'\bid="[^"]*"','',(L/'takip-prime-logo-yatay-koyu-zemin.svg').read_text()); f=base64.b64encode((k/'foto/ogrenci-1.webp').read_bytes()).decode()
cek(f'''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@500;700&family=Montserrat:wght@800&display=block"><style>html{{background:#152E4C}}body{{margin:0;width:1200px;height:630px;background:#152E4C;color:#fff;position:relative;overflow:hidden;font:500 32px/1.4 Figtree}}
.d{{position:absolute;right:62px;top:75px;width:480px;height:480px;border-radius:50%;background:#F3C94F}}img{{position:absolute;right:90px;bottom:0;height:590px}}.y{{position:absolute;left:72px;top:72px;width:560px}}.y svg{{width:330px;display:block}}h1{{font:800 66px/1.05 Montserrat;letter-spacing:-.02em;margin:76px 0 24px}}b{{display:inline-block;margin-top:34px;color:#F3C94F;font-weight:700}}</style>
<div class="d"></div><img src="data:image/webp;base64,{f}"><div class="y">{logo}<h1>Takip bizim işimiz.</h1>Bakırköy’de koçluk, özel ders ve<br>8 kişilik sınıflar.<br><b>takipprime.com</b></div>''',1200,630,o/'_p.png')
Image.open(o/'_p.png').convert('RGB').save(o/'paylasim.jpg',quality=86,optimize=True)
for x in ('_b.png','_p.png'): (o/x).unlink()
print(*[f'{p.name} {p.stat().st_size//1024}KB' for p in sorted(o.iterdir())])
