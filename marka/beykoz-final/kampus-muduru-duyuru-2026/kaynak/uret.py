"""Beykoz Final — Kampüs Müdürü duyuru postu (1080x1350, Instagram 4:5).
Arka plan: ChatGPT (kaynak/arka-plan.png). Portre: girdi/portre-dekupe.png.
Logo: kurum_logolar/beykoz logo dikey.png — yazı beyaza çevrilir, amblem kendi renginde,
yazı genişliği görselin ~%24'ü, alt boşluk %3,6, plakasız.

Kullanım (iş klasöründen): python3 kaynak/uret.py [surum]
"""
import base64, io, pathlib, subprocess, sys
import numpy as np
from PIL import Image

KOK = pathlib.Path(__file__).resolve().parent.parent
SURUM = sys.argv[1] if len(sys.argv) > 1 else "v1"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1080, 1350


def b64(img: Image.Image, fmt="PNG") -> str:
    buf = io.BytesIO()
    img.save(buf, fmt, quality=92) if fmt == "JPEG" else img.save(buf, fmt)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


# --- Logo: amblem / yazı ayrımı (saydam satır boşluğundan), yazı beyaz ---
logo = Image.open(KOK / "kaynak/logo-dikey.png").convert("RGBA")
a = np.asarray(logo).copy()
rows = np.where(a[..., 3].max(1) > 10)[0]
bos = [r for r in range(rows[0], rows[-1]) if a[r, :, 3].max() <= 10]
kes = bos[len(bos) // 2]                       # amblem ile yazı arasındaki boşluk
yazi = a[kes:].copy()
yazi[..., :3] = 255                            # yazıyı beyaza çevir (alfa korunur)
a[kes:] = yazi
logo_beyaz = Image.fromarray(a)
LOGO_W = round(W * 0.238)                      # yazı genişliği ≈ logo genişliği
logo_beyaz = logo_beyaz.resize((LOGO_W, round(logo.height * LOGO_W / logo.width)), Image.LANCZOS)
LOGO_H = logo_beyaz.height
LOGO_ALT = round(H * 0.036)

# --- Arka plan ve portre ---
bg = Image.open(KOK / "kaynak/arka-plan.png").convert("RGB")
bw, bh = bg.size
s = max(W / bw, H / bh)
bg = bg.resize((round(bw * s), round(bh * s)), Image.LANCZOS)
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))

portre = Image.open(KOK / "girdi/portre-dekupe.png").convert("RGBA")
K_W, K_H = 590, 720                            # kemer çerçeve
K_L, K_T = (W - K_W) // 2, 78
P_W = 700                                      # portre omuzlar kemeri doldursun
P_H = round(portre.height * P_W / portre.width)
portre = portre.resize((P_W, P_H), Image.LANCZOS)
P_IC_TOP = 18

HTML = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Montserrat:wght@500;600;700&display=swap&subset=latin-ext" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#141a5e}}
body{{position:relative;font-family:'Montserrat',sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.bg{{position:absolute;inset:0;background:url({b64(bg, "JPEG")}) center/cover}}
.kemer{{position:absolute;left:{K_L}px;top:{K_T}px;width:{K_W}px;height:{K_H}px;
  border-radius:{K_W//2}px {K_W//2}px 18px 18px;overflow:hidden;
  background:radial-gradient(ellipse 70% 60% at 50% 38%,#3a43a8 0,#222a80 45%,#151b60 100%);
  box-shadow:0 30px 70px rgba(4,6,35,.55)}}
.cerceve{{position:absolute;left:{K_L-16}px;top:{K_T-16}px;width:{K_W+32}px;height:{K_H+32}px;
  border:2px solid rgba(255,255,255,.75);border-radius:{K_W//2+16}px {K_W//2+16}px 26px 26px}}
.cerceve:after{{content:'';position:absolute;left:50%;bottom:-2px;width:120px;height:4px;margin-left:-60px;background:#e2231a}}
.portre{{position:absolute;left:{(K_W - P_W)//2}px;top:{P_IC_TOP}px;width:{P_W}px;height:{P_H}px;
  background:url({b64(portre)}) center/contain no-repeat}}
.blok{{position:absolute;left:0;right:0;text-align:center}}
.kicker{{font-weight:700;font-size:21px;letter-spacing:.34em;color:#fff;opacity:.92}}
.kicker span{{color:#ff3b30}}
.ad{{font-family:'Playfair Display',serif;font-weight:600;font-size:76px;line-height:1.05;letter-spacing:.005em;
  text-shadow:0 6px 26px rgba(0,0,0,.35)}}
.cizgi{{display:flex;align-items:center;justify-content:center;gap:22px}}
.cizgi i{{display:block;width:74px;height:2px;background:#e2231a}}
.unvan{{font-weight:600;font-size:27px;letter-spacing:.20em;text-transform:uppercase}}
.logo{{position:absolute;left:{(W - LOGO_W) // 2}px;bottom:{LOGO_ALT}px;width:{LOGO_W}px;height:{LOGO_H}px;
  background:url({b64(logo_beyaz)}) center/contain no-repeat}}
</style></head><body>
<div class="bg"></div>
<div class="cerceve"></div>
<div class="kemer"><div class="portre"></div></div>
<div class="blok" id="metin" style="top:{{TOP}}px">
  <div class="kicker">AİLEMİZE <span>HOŞ</span> GELDİNİZ</div>
  <div class="ad" style="margin-top:18px">Damla Güven Kenarlı</div>
  <div class="cizgi" style="margin-top:24px"><i></i><div class="unvan">Kampüs Müdürü</div><i></i></div>
</div>
<div class="logo"></div>
</body></html>"""

# Metin bloğu yüksekliği ≈ 21 + 18 + 80 + 20 + 33 = ~172 px. Portre görünür alt sınırı (maske %88 civarı)
# ile logo üstü arasında eşit boşlukla ortala.
LOGO_UST = H - LOGO_ALT - LOGO_H
GORUNUR_ALT = K_T + K_H + 16                 # çerçeve çizgisinin altı
BLOK_H = 172
bosluk = (LOGO_UST - GORUNUR_ALT - BLOK_H) / 2
TOP = round(GORUNUR_ALT + bosluk) + 2          # optik düzeltme (ölçümle eşitlendi)
html = HTML.replace("{TOP}", str(TOP))

src = KOK / "kaynak/_post.html"
src.write_text(html, encoding="utf-8")
png = KOK / f"cikti/beykoz-final-kampus-muduru-{SURUM}.png"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                f"--window-size={W},{H}", "--virtual-time-budget=8000", f"--screenshot={png}", f"file://{src}"],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
Image.open(png).convert("RGB").save(png.with_suffix(".jpg"), quality=95)
png.unlink()
src.unlink()
print(png.with_suffix(".jpg"), "metin top:", TOP, "logo ust:", LOGO_UST, "bosluk:", round(bosluk))
