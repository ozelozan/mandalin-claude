# Yakacık Final — Amerikan Matematik Olimpiyatları başarı postu (1080x1350, 4:5)
# Arka plan: gerçek bina fotoğrafından ChatGPT ile "mavi saat" sürümü (amo-bina-gece-v1.png)
# Madalyalar: ChatGPT şeffaf PNG (madalya-altin.png / madalya-gumus.png)
# Logo: orijinal dosyalar, yazı beyazlatılır, plaka yok.
import subprocess, pathlib

K = pathlib.Path(__file__).resolve().parent
OUT = K.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,400..900;1,100..125,400..900&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

# Podyum sırası: gümüş - altın (ortada, yüksek) - bronz
OGRENCILER = [("POYRAZ", "TOPÇU", "gumus", "GÜMÜŞ MADALYA"),
              ("ALİ ASIM", "CEBECİ", "altin", "ALTIN MADALYA"),
              ("HELİN ZEYNEP", "ÖNER", "bronz", "BRONZ MADALYA")]


def kartlar():
    h = []
    for ad, soyad, tip, madalya in OGRENCILER:
        h.append(f'<div class="kart {tip}"><img class="md" src="madalya-{tip}.png">'
                 f'<div class="ad d">{ad}<br>{soyad}</div><div class="hap {tip}">{madalya}</div></div>')
    return "".join(h)


HTML = f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{position:relative;font-family:'Public Sans',sans-serif;-webkit-font-smoothing:antialiased;background:#0B1442}}
.abs{{position:absolute}}
.d{{font-family:'Archivo',sans-serif;font-weight:900;font-stretch:104%;text-transform:uppercase;line-height:.95;letter-spacing:-.005em}}
.bg{{left:0;top:-105px;width:1080px;height:1350px;background:url(amo-bina-gece-v1.png) center top/cover no-repeat}}
.ustgolge{{left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(8,14,52,.55),rgba(8,14,52,0))}}
.altgolge{{left:0;right:0;bottom:0;height:520px;background:linear-gradient(180deg,rgba(9,16,58,0) 0,rgba(9,16,58,.82) 150px,#09103A 300px)}}
.ust{{top:88px;left:0;right:0;text-align:center;color:#fff}}
.k{{display:inline-flex;align-items:baseline;gap:18px;font-family:'Archivo';font-weight:800;font-size:24px;letter-spacing:.14em;color:#E7ECFF}}
.k span{{font-size:42px;font-weight:900;color:#F2C14E;letter-spacing:.02em;margin-right:2px}}
.k:before,.k:after{{content:"";align-self:center;width:54px;height:2px;background:linear-gradient(90deg,transparent,#F2C14E)}}
.k:after{{transform:scaleX(-1)}}
.b1{{font-size:108px;margin-top:22px;background:linear-gradient(100deg,#FFFFFF 0%,#FFFFFF 38%,#DCE4FF 55%,#FFFFFF 72%,#C9D5FF 100%);
  -webkit-background-clip:text;color:transparent;filter:drop-shadow(0 8px 26px rgba(0,0,0,.45))}}
.b2{{font-size:150px;margin-top:4px;background:linear-gradient(100deg,#E8362F 0%,#F0603A 22%,#F2C14E 52%,#FFE9A8 68%,#E9B94A 84%,#C98F22 100%);
  -webkit-background-clip:text;color:transparent;filter:drop-shadow(0 8px 24px rgba(0,0,0,.45))}}
.s{{margin-top:22px;font-size:30px;font-weight:600;letter-spacing:.01em;color:#E7ECFF}}
.s b{{font-weight:800;color:#fff}}
.kartlar{{left:48px;right:48px;top:880px;height:266px;display:flex;gap:18px;align-items:flex-end}}
.kart{{flex:1;position:relative;height:238px;border-radius:22px;padding:86px 8px 0;text-align:center;
  background:linear-gradient(160deg,rgba(255,255,255,.13),rgba(255,255,255,.04));backdrop-filter:blur(10px);
  box-shadow:0 18px 40px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.18)}}
.kart.altin{{border:2px solid rgba(242,193,78,.85)}}
.kart.gumus{{border:2px solid rgba(214,220,230,.8)}}
.kart.bronz{{border:2px solid rgba(214,140,84,.85)}}
.kart.altin{{height:266px;padding-top:98px;background:linear-gradient(160deg,rgba(242,193,78,.20),rgba(255,255,255,.05))}}
.md{{position:absolute;left:50%;transform:translateX(-50%);top:-92px;width:100px;filter:drop-shadow(0 12px 18px rgba(0,0,0,.45))}}
.ad{{font-size:31px;color:#fff;line-height:1.02;white-space:nowrap}}
.kart.altin .md{{width:112px;top:-104px}} .kart.altin .ad{{font-size:35px}}
.hap{{display:inline-block;margin-top:16px;padding:8px 16px 7px;border-radius:40px;font-family:'Archivo';font-weight:800;font-size:16px;letter-spacing:.07em;color:#131C51}}
.hap.bronz{{background:linear-gradient(180deg,#F6CFAE,#D08A55 55%,#9A5A30)}}
.hap.altin{{background:linear-gradient(180deg,#FFE7A3,#E9B94A 55%,#C8902A)}}
.hap.gumus{{background:linear-gradient(180deg,#FFFFFF,#D3D8E0 55%,#9AA2B0)}}
.logo{{left:50%;transform:translateX(-50%);top:1170px;display:flex;flex-direction:column;align-items:center;gap:8px}}
.logo .i{{height:84px}} .logo .y{{height:50px;filter:brightness(0) invert(1)}}
</style></head><body>
<div class="abs bg"></div>
<div class="abs ustgolge"></div>
<div class="abs altgolge"></div>
<div class="abs ust">
 <div class="k"><div><span>A</span>MERİKAN <span>M</span>ATEMATİK <span>O</span>LİMPİYATLARI</div></div>
 <div class="d b1">BÜYÜK GURUR</div>
 <div class="d b2">3 MADALYA</div>
 <div class="s">Ortaokul öğrencilerimizden <b>altın</b>, <b>gümüş</b> ve <b>bronz</b> madalya</div>
</div>
<div class="abs kartlar">{kartlar()}</div>
<div class="abs logo"><img class="i" src="logo-isaret.png"><img class="y" src="logo-yazi.png"></div>
</body></html>"""

src = K / "post.html"
src.write_text(HTML, encoding="utf-8")
png = OUT / "yakacik-final-amo-madalya-post.png"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--window-size=1080,1350", "--virtual-time-budget=8000", f"--screenshot={png}", f"file://{src}"],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(png)
