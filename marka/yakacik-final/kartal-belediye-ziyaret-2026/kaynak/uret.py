# Yakacık Final — Kartal Belediyesi ziyareti kurumsal postu (1080x1350, 4:5)
# Fotoğraf: foto-hazirla.py çıktısı (foto-post.jpg). Logo: orijinal dosyalar, yazı beyazlatılır, plaka yok.
import subprocess, pathlib
K = pathlib.Path(__file__).resolve().parent
OUT = K.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
HTML = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{position:relative;font-family:'Public Sans',sans-serif;-webkit-font-smoothing:antialiased;background:#0B1442}}
.abs{{position:absolute}}
.bg{{left:0;top:0;width:1080px;height:1030px;background:url(foto-post.jpg) center top/cover no-repeat}}
.gecis{{left:0;right:0;top:860px;height:140px;background:linear-gradient(180deg,rgba(11,20,66,0),#0B1442)}}
.bant{{left:0;right:0;top:1000px;bottom:0;background:#0B1442}}
.cizgi{{left:0;right:0;top:999px;height:3px;background:linear-gradient(90deg,transparent,#F2C14E 30%,#F2C14E 70%,transparent);opacity:.8}}
.yazi{{left:0;right:0;top:1040px;text-align:center}}
.d{{font-family:'Archivo';font-stretch:104%;text-transform:uppercase;line-height:1;letter-spacing:.005em}}
.b1{{margin-top:12px;font-size:66px;font-weight:900;color:#F2C14E;letter-spacing:.04em;text-shadow:0 4px 18px rgba(0,0,0,.35)}}
.b2{{font-size:31px;font-weight:600;color:#fff;letter-spacing:.06em}}
.logo{{left:50%;transform:translateX(-50%);bottom:44px;display:flex;flex-direction:column;align-items:center;gap:7px}}
.logo .i{{height:70px}} .logo .y{{height:40px;filter:brightness(0) invert(1)}}
</style></head><body>
<div class="abs bg"></div><div class="abs gecis"></div><div class="abs bant"></div><div class="abs cizgi"></div>
<div class="abs yazi">
 <div class="d b2">Kartal Belediyesi ve Yakacık Final Okulları</div>
 <div class="d b1">İş Birliği</div>
</div>
<div class="abs logo"><img class="i" src="logo-isaret.png"><img class="y" src="logo-yazi.png"></div>
</body></html>"""
src = K/"post.html"; src.write_text(HTML, encoding="utf-8")
png = OUT/"yakacik-final-kartal-belediye-ziyaret-post.png"
subprocess.run([CHROME,"--headless=new","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=1",
  "--window-size=1080,1350","--virtual-time-budget=8000",f"--screenshot={png}",f"file://{src}"],
  check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(png)
