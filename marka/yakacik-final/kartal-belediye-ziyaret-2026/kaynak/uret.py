# Yakacık Final — Kartal Belediyesi ziyareti kurumsal postu (1080x1350, 4:5)
# Fotoğraf: foto-hazirla.py çıktısı (foto-post.jpg). Logo: orijinal dosyalar, yazı beyazlatılır, plaka yok.
import subprocess, pathlib
K = pathlib.Path(__file__).resolve().parent
OUT = K.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
HTML = f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{position:relative;font-family:'Public Sans',sans-serif;-webkit-font-smoothing:antialiased;background:#0B1442}}
.abs{{position:absolute}}
.bg{{inset:0;background:url(foto-post.jpg) center/cover no-repeat}}
.ust{{left:0;right:0;top:0;height:290px;background:linear-gradient(180deg,rgba(9,16,58,.86) 0,rgba(9,16,58,.55) 55%,rgba(9,16,58,0))}}
.alt{{left:0;right:0;bottom:0;height:360px;background:linear-gradient(0deg,rgba(9,16,58,.95) 0,rgba(9,16,58,.78) 45%,rgba(9,16,58,0))}}
.baslik{{top:62px;left:0;right:0;text-align:center;color:#fff}}
.k{{display:inline-flex;align-items:center;gap:16px;font-family:'Archivo';font-weight:700;font-size:20px;letter-spacing:.2em;color:#F2C14E}}
.k:before,.k:after{{content:"";width:46px;height:2px;background:linear-gradient(90deg,transparent,#F2C14E)}}
.k:after{{transform:scaleX(-1)}}
.b{{margin-top:14px;font-family:'Archivo';font-weight:900;font-stretch:104%;font-size:46px;line-height:1;letter-spacing:-.005em;text-transform:uppercase;
  text-shadow:0 6px 22px rgba(0,0,0,.35)}}
.s{{margin-top:14px;font-size:24px;font-weight:500;color:#E7ECFF}}
.logo{{left:50%;transform:translateX(-50%);bottom:52px;display:flex;flex-direction:column;align-items:center;gap:8px}}
.logo .i{{height:76px}} .logo .y{{height:44px;filter:brightness(0) invert(1)}}
</style></head><body>
<div class="abs bg"></div><div class="abs ust"></div><div class="abs alt"></div>
<div class="abs baslik">
 <div class="k">ZİYARET</div>
 <div class="b">Kartal Belediyesi’ndeydik</div>
 <div class="s">Çevre, çocuklar ve gençler için ortak projeler</div>
</div>
<div class="abs logo"><img class="i" src="logo-isaret.png"><img class="y" src="logo-yazi.png"></div>
</body></html>"""
src = K/"post.html"; src.write_text(HTML, encoding="utf-8")
png = OUT/"yakacik-final-kartal-belediye-ziyaret-post.png"
subprocess.run([CHROME,"--headless=new","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=1",
  "--window-size=1080,1350","--virtual-time-budget=8000",f"--screenshot={png}",f"file://{src}"],
  check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(png)
