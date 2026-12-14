# Halime Zeynep Odabaş — 2026 Salon Türkiye Okçuluk Şampiyonası & Kış Ligi 2.liği
# Post (1080x1350) + hikâye (1080x1920). Bora yüzme "C" formatı: lacivert zemin, altın başlık,
# beyaz çerçeveli fotoğraf, altın isim plakası, logo alt ortada. Okçuluk için hedef halkası motifi.
# Fotoğraf: yandaki kızlar ChatGPT ile silindi, öğrencinin kendisi orijinal pikselleriyle geri basıldı (birlestir.py).
import subprocess, pathlib

K = pathlib.Path(__file__).resolve().parent
OUT = K.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,400..900;1,100..125,400..900&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

ORTAK = """
*{margin:0;padding:0;box-sizing:border-box}
body{position:relative;overflow:hidden;font-family:'Public Sans',sans-serif;-webkit-font-smoothing:antialiased;
  background:radial-gradient(ellipse 820px 760px at 50% 42%,#22398F 0%,#16236B 50%,#0D1449 100%)}
.d{font-family:'Archivo',sans-serif;font-style:italic;font-weight:900;font-stretch:108%;text-transform:uppercase;line-height:.95;letter-spacing:-.01em}
.abs{position:absolute}
.isin{inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.03) 0 2px,transparent 2px 70px)}
.hedef{pointer-events:none}
.ust{left:60px;right:60px;text-align:center;color:#fff}
.ust .k{font-weight:700;letter-spacing:.16em;font-size:24px}
.ust .k:before,.ust .k:after{content:"";display:inline-block;width:40px;height:3px;background:#E0403A;vertical-align:middle;margin:0 16px 5px}
.ust .b{margin-top:16px;white-space:nowrap;color:#F2C14E;text-shadow:0 6px 24px rgba(0,0,0,.35)}
.ust .s{font-family:'Archivo';font-weight:800;font-style:italic;font-size:32px;margin-top:12px;letter-spacing:.01em}
.cerceve{left:50%;transform:translateX(-50%);background:#fff;padding:14px;box-shadow:0 22px 50px rgba(0,0,0,.45)}
.cerceve img{display:block;object-fit:cover}
.plaka{left:50%;transform:translateX(-50%);padding:16px 44px 15px;text-align:center;white-space:nowrap;
  background:linear-gradient(180deg,#FBE3A0 0%,#E9B94A 45%,#C8902A 100%);border-radius:10px;
  box-shadow:0 14px 34px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.6)}
.plaka .ad{font-size:44px;color:#131C51;font-stretch:100%;word-spacing:.14em}
.plaka .alt{font-size:20px;font-weight:700;color:#131C51;margin-top:7px}
.etk{left:60px;right:60px;text-align:center;color:#fff;font-size:23px;font-weight:600;line-height:1.35}
.etk b{color:#F2C14E;font-weight:800}
.derece{left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;padding:12px 26px 12px 14px;
  border-radius:14px;background:rgba(255,255,255,.07);border:1.5px solid rgba(242,193,78,.75);white-space:nowrap}
.rozet{flex:none;width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-family:'Archivo';font-weight:900;font-style:italic;font-size:34px;color:#131C51;
  background:radial-gradient(circle at 35% 30%,#fff,#C9CED6 45%,#8D95A3);box-shadow:0 0 0 3px rgba(255,255,255,.25)}
.derece .t1{font-family:'Archivo';font-weight:800;font-size:20px;color:#fff;letter-spacing:.02em}
.derece .t2{font-weight:800;font-size:24px;color:#F2C14E;margin-top:2px}
.logo{left:50%;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:7px}
.logo .i{height:60px} .logo .y{height:34px;filter:brightness(0) invert(1)}
"""


def hedef(cx, cy, r):
    """Okçuluk hedefi: ince halkalar + ok."""
    halkalar = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r*k/5:.0f}"/>' for k in range(1, 6))
    return f'''<svg class="abs hedef" style="inset:0" width="100%" height="100%">
<g fill="none" stroke="rgba(242,193,78,.10)" stroke-width="3">{halkalar}</g>
<circle cx="{cx}" cy="{cy}" r="{r/5:.0f}" fill="rgba(242,193,78,.06)"/></svg>'''


def sayfa(w, h, y):
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{ORTAK}
html,body{{width:{w}px;height:{h}px}}
.ust{{top:{y['ust']}px}} .ust .b{{font-size:{y['bas']}px}}
.cerceve{{top:{y['foto']}px}} .cerceve img{{width:{y['fw']}px;height:{y['fh']}px;object-position:50% 50%}}
.plaka{{top:{y['plaka']}px}} .etk{{top:{y['etk']}px}} .derece{{top:{y['der']}px}} .logo{{top:{y['logo']}px}}
</style></head><body>
<div class="abs isin"></div>
{hedef(w/2, y['hedef'], y['hr'])}
<div class="abs ust"><div class="k">YAKACIK FİNAL OKULLARI'NDAN</div>
<div class="d b">TEBRİKLER HALİME!</div>
<div class="s">Okçulukta TÜRKİYE İKİNCİLİĞİ</div></div>
<div class="abs cerceve"><img src="halime-foto-kirp.png"></div>
<div class="abs plaka"><div class="d ad">HALİME ZEYNEP ODABAŞ</div>
<div class="alt">Yakacık Final Okulları Öğrencimiz</div></div>
<div class="abs etk">2026 Salon Türkiye Okçuluk Şampiyonası<br><b>&amp; Kış Ligi Yarışması</b></div>
<div class="abs derece"><div class="rozet">2</div><div><div class="t1">SALON OKÇULUK</div><div class="t2">Türkiye 2.si</div></div></div>
<div class="abs logo"><img class="i" src="logo-isaret.png"><img class="y" src="logo-yazi.png"></div>
</body></html>"""


POST = dict(ust=58, bas=76, foto=262, fw=480, fh=616, plaka=874, etk=996, der=1076, logo=1196, hedef=580, hr=520)
HIKAYE = dict(ust=230, bas=76, foto=440, fw=620, fh=795, plaka=1240, etk=1372, der=1462, logo=1620, hedef=840, hr=600)

for ad, (w, h, y) in {"post": (1080, 1350, POST), "hikaye": (1080, 1920, HIKAYE)}.items():
    src = K / f"{ad}.html"
    src.write_text(sayfa(w, h, y), encoding="utf-8")
    png = OUT / f"halime-okculuk-{ad}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", "--virtual-time-budget=8000", f"--screenshot={png}", f"file://{src}"],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(png)
