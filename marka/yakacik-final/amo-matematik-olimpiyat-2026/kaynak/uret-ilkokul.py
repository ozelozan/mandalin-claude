# Yakacık Final — AMO İLKOKUL (4. sınıf) başarı postu (1080x1350, 4:5)
# Ortaokul postunun kardeşi: aynı iskelet (AMO kicker, iki satır başlık, madalya kartları, logo)
# Fark: ortaokul = gece/lacivert + koyu cam kart; ilkokul = gündüz/güneşli gökyüzü + beyaz kart + "4. SINIF" rozeti.
# Arka plan: gerçek gündüz bina fotoğrafı (bina-orijinal.jpg), gökyüzü düz renkle yukarı uzatılır.
import subprocess, pathlib

K = pathlib.Path(__file__).resolve().parent
OUT = K.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,400..900;1,100..125,400..900&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

OGRENCILER = [("ELİF NEHİR", "ÇİFTÇİ", "gumus", "GÜMÜŞ MADALYA"),
              ("AHMET ATA", "SOYDAN", "gumus", "GÜMÜŞ MADALYA"),
              ("EMRE", "GÜLTEKİN", "bronz", "BRONZ MADALYA")]


def kartlar():
    h = []
    for ad, soyad, tip, madalya in OGRENCILER:
        h.append(f'<div class="kart {tip}"><img class="md" src="madalya-{tip}.png">'
                 f'<div class="ad d">{ad}<br>{soyad}</div><div class="hap {tip}">{madalya}</div></div>')
    return "".join(h)


HTML = f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{position:relative;font-family:'Public Sans',sans-serif;-webkit-font-smoothing:antialiased;
  background:linear-gradient(180deg,#0A4CB0 0,#0062CC 300px,#006DD6 470px)}}
.abs{{position:absolute}}
.d{{font-family:'Archivo',sans-serif;font-weight:900;font-stretch:104%;text-transform:uppercase;line-height:.95;letter-spacing:-.005em}}
.bg{{left:-150px;top:470px;width:1380px;height:920px;background:url(bina-orijinal.jpg) left top/100% 100% no-repeat;
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 70px)}}
.gunes{{right:-160px;top:-200px;width:620px;height:620px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,236,170,.55),rgba(255,214,120,.18) 40%,rgba(255,214,120,0) 70%)}}
.altgolge{{left:0;right:0;bottom:0;height:400px;background:linear-gradient(180deg,rgba(0,70,170,0) 0,rgba(0,62,160,.75) 120px,#0A3FA0 250px)}}
.ust{{top:88px;left:0;right:0;text-align:center;color:#fff}}
.k{{display:inline-flex;align-items:baseline;gap:18px;font-family:'Archivo';font-weight:800;font-size:24px;letter-spacing:.14em;color:#fff}}
.k span{{font-size:42px;font-weight:900;color:#FFD45A;letter-spacing:.02em;margin-right:2px}}
.k:before,.k:after{{content:"";align-self:center;width:54px;height:2px;background:linear-gradient(90deg,transparent,#FFD45A)}}
.k:after{{transform:scaleX(-1)}}
.b1{{font-size:96px;margin-top:22px;color:#fff;filter:drop-shadow(0 6px 18px rgba(0,30,90,.45))}}
.b2{{font-size:150px;margin-top:4px;background:linear-gradient(100deg,#E8362F 0%,#F0603A 22%,#F2C14E 52%,#FFE9A8 68%,#E9B94A 84%,#C98F22 100%);
  -webkit-background-clip:text;color:transparent;filter:drop-shadow(0 6px 18px rgba(0,30,90,.5))}}
.rozet{{display:inline-block;margin-top:22px;padding:10px 26px 9px;border-radius:40px;background:#E8362F;color:#fff;
  font-family:'Archivo';font-weight:900;font-size:26px;letter-spacing:.08em;box-shadow:0 8px 20px rgba(120,10,10,.35);transform:rotate(-2deg)}}
.s{{margin-top:14px;font-size:30px;font-weight:600;color:#fff;text-shadow:0 2px 10px rgba(0,30,90,.45)}}
.s b{{font-weight:800}}
.kartlar{{left:48px;right:48px;top:910px;display:flex;gap:18px}}
.kart{{flex:1;position:relative;height:246px;border-radius:24px;padding:86px 8px 0;text-align:center;background:#fff;
  box-shadow:0 18px 40px rgba(0,30,90,.35)}}
.kart.gumus{{border-top:8px solid #B9C1CE}}
.kart.bronz{{border-top:8px solid #C98451}}
.md{{position:absolute;left:50%;transform:translateX(-50%);top:-98px;width:100px;filter:drop-shadow(0 10px 14px rgba(0,30,90,.35))}}
.ad{{font-size:31px;color:#14206B;line-height:1.02;white-space:nowrap}}
.hap{{display:inline-block;margin-top:14px;padding:8px 16px 7px;border-radius:40px;font-family:'Archivo';font-weight:800;font-size:16px;letter-spacing:.07em;color:#14206B}}
.hap.gumus{{background:linear-gradient(180deg,#F4F6F9,#D3D8E0 55%,#A9B0BC)}}
.hap.bronz{{background:linear-gradient(180deg,#F6CFAE,#D08A55 55%,#9A5A30);color:#fff}}
.logo{{left:50%;transform:translateX(-50%);top:1180px;display:flex;flex-direction:column;align-items:center;gap:8px}}
.logo .i{{height:80px}} .logo .y{{height:48px;filter:brightness(0) invert(1)}}
</style></head><body>
<div class="abs gunes"></div>
<div class="abs bg"></div>
<div class="abs altgolge"></div>
<div class="abs ust">
 <div class="k"><div><span>A</span>MERİKAN <span>M</span>ATEMATİK <span>O</span>LİMPİYATLARI</div></div>
 <div class="d b1">BİR GURUR DAHA</div>
 <div class="d b2">3 MADALYA</div>
 <div class="rozet">İLKOKUL · 4. SINIF</div>
 <div class="s">Minik matematikçilerimizden <b>gümüş</b> ve <b>bronz</b> madalya</div>
</div>
<div class="abs kartlar">{kartlar()}</div>
<div class="abs logo"><img class="i" src="logo-isaret.png"><img class="y" src="logo-yazi.png"></div>
</body></html>"""

src = K / "post-ilkokul.html"
src.write_text(HTML, encoding="utf-8")
png = OUT / "yakacik-final-amo-ilkokul-post.png"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--window-size=1080,1350", "--virtual-time-budget=8000", f"--screenshot={png}", f"file://{src}"],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(png)
