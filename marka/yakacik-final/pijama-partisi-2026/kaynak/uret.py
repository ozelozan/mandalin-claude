# Yakacık Final — 21 Aralık "Pijama Partisi" hikâyesi (1080x1920)
# Konsept: 21 Aralık yılın en uzun gecesi -> pijamalarla en uzun geceye hazırız.
# Üç sınıfın hepsi görünür: foto-3 (halka), foto-5 (minikler), foto-4 (toplu poz).
# Fotoğraflar okulun gönderdiği orijinaller (foto-N.jpg), logo orijinal dosya: amblem kendi renginde, yazı beyaz, plaka yok.
import subprocess, pathlib, random
K = pathlib.Path(__file__).resolve().parent
OUT = K.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'

random.seed(21)
yildiz = ""
for _ in range(70):
    x, y = random.randint(0, 1080), random.randint(0, 1920)
    s = random.choice([2, 2, 3, 3, 4])
    o = random.uniform(.25, .8)
    yildiz += f'<i style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o:.2f}"></i>'

def star(x, y, s, c="#F6C64F", r=0):
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({r}deg)" viewBox="0 0 24 24">'
            f'<path fill="{c}" d="M12 1.5l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.6 5.6 21.1 7 14l-5.3-5 7.2-.9z"/></svg>')

HTML = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{position:relative;font-family:'Montserrat',sans-serif;-webkit-font-smoothing:antialiased;
 background:radial-gradient(1200px 900px at 80% 0%,#4A2A86 0%,rgba(74,42,134,0) 60%),
            radial-gradient(1000px 900px at 0% 100%,#2B1E6E 0%,rgba(43,30,110,0) 60%),
            linear-gradient(180deg,#12184A 0%,#1E1A5C 55%,#15123F 100%)}}
.abs{{position:absolute}}
.yz i{{position:absolute;background:#fff;border-radius:50%}}
.ay{{left:880px;top:60px;width:120px;height:120px;border-radius:50%;
 box-shadow:-28px 16px 0 0 #F6D36B;filter:drop-shadow(0 0 28px rgba(246,211,107,.55))}}
.ust{{left:0;right:0;top:205px;text-align:center}}
.kicker{{display:inline-block;font-weight:700;font-size:28px;letter-spacing:.16em;color:#F6D36B;text-transform:uppercase}}
.baslik{{font-family:'Baloo 2';font-weight:800;font-size:132px;line-height:.92;color:#fff;margin-top:14px;
 text-shadow:0 6px 0 #E0559B,0 14px 30px rgba(0,0,0,.35)}}
.alt{{font-weight:600;font-size:33px;line-height:1.3;color:#E9E4FF;margin-top:22px}}
.alt b{{color:#FF9ACB;font-weight:800}}
.pol{{background:#FFFDF7;padding:16px 16px 0;box-shadow:0 22px 44px rgba(0,0,0,.45)}}
.pol img{{display:block;object-fit:cover}}
.pol .not{{font-family:'Baloo 2';font-weight:700;color:#3A2E7A;text-align:center}}
.bant{{width:150px;height:44px;background:rgba(255,154,203,.85);left:50%;top:-20px;transform:translateX(-50%) rotate(-4deg)}}
.logo{{left:50%;transform:translateX(-50%);top:1662px;display:flex;flex-direction:column;align-items:center;gap:8px}}
.logo .i{{height:92px}} .logo .y{{height:52px;filter:brightness(0) invert(1)}}
</style></head><body>
<div class="abs yz" style="inset:0">{yildiz}</div>
<div class="abs ay"></div>
{star(90,240,44,r=-12)}{star(175,420,26,"#FF9ACB",10)}{star(940,330,34,r=18)}{star(48,1210,30,"#FF9ACB")}{star(1000,1225,36,r=-8)}

<div class="abs ust">
 <div class="kicker">21 Aralık · Yılın En Uzun Gecesi</div>
 <div class="baslik">Pijama<br>Partisi</div>
 <div class="alt">En uzun geceye <b>pijamalarımız</b> ve<br><b>oyuncak dostlarımızla</b> hazırız!</div>
</div>

<div class="abs pol" style="left:110px;top:650px;transform:rotate(-2deg)">
 <div class="abs bant"></div>
 <img src="foto-3.jpg" style="width:828px;height:480px;object-position:50% 45%">
 <div class="not" style="font-size:34px;height:62px;line-height:62px">Oyuncak dostlarımızla bir aradayız</div>
</div>

<div class="abs pol" style="left:46px;top:1276px;transform:rotate(-3deg)">
 <img src="foto-5.jpg" style="width:300px;height:252px;object-position:50% 64%">
 <div class="not" style="font-size:28px;height:50px;line-height:50px">Minikler sahnede</div>
</div>
<div class="abs pol" style="left:410px;top:1270px;transform:rotate(2.5deg)">
 <img src="foto-4.jpg" style="width:580px;height:252px;object-position:50% 100%">
 <div class="not" style="font-size:28px;height:50px;line-height:50px">Pijamalar hazır, sınıf hazır!</div>
</div>

<div class="abs logo"><img class="i" src="logo-isaret.png"><img class="y" src="logo-yazi.png"></div>
</body></html>"""
src = K / "hikaye.html"
src.write_text(HTML, encoding="utf-8")
png = OUT / "yakacik-final-pijama-partisi-hikaye.png"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--window-size=1080,1920", "--virtual-time-budget=4000", f"--screenshot={png}", src.as_uri()],
               check=True, capture_output=True)
print(png)
