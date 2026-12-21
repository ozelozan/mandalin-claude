# Kerem Alp postunun tüm yazıları — düz (eğik/bombeli değil) Montserrat, şeffaf 1092x1440 katman -> yazilar.png
# Yerleşim İkra postunun aynası: yazı sütunu solda-ortada (x≈500), öğrenci sağdaki kürsüde.
import subprocess, pathlib
K = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SUTUN = 508          # alt yazı bloğunun yatay ortası (solda şah-vezir, sağda öğrenci)
html = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1092px;height:1440px;background:transparent;overflow:hidden;font-family:'Montserrat'}}
.a{{position:absolute;left:0;width:1092px;text-align:center;white-space:nowrap}}
.c{{position:absolute;width:700px;margin-left:-350px;left:{SUTUN}px;text-align:center;white-space:nowrap}}
.ust{{top:44px;display:flex;justify-content:center;align-items:center;gap:22px;
  font-weight:700;font-size:25px;letter-spacing:.1em;color:#F3EAD3}}
.ust i{{display:block;width:70px;height:3px;background:#E9B649;border-radius:2px}}
.bas{{top:100px;font-weight:900;font-size:74px;line-height:1;color:#F4C34A;letter-spacing:.005em;
  text-shadow:0 4px 14px rgba(0,20,10,.45)}}
.yay{{position:absolute;left:{546-280}px;top:196px}}
.s1{{top:268px;font-weight:800;font-size:46px;color:#fff}}
.s2{{top:328px;font-weight:900;font-size:57px;line-height:1.08;color:#fff;text-shadow:0 3px 10px rgba(0,20,10,.4)}}
.plaka{{position:absolute;top:486px;left:{SUTUN-185}px;width:370px;height:132px;
  background:linear-gradient(180deg,#F7CC57,#E9AE38);
  clip-path:polygon(7% 0,93% 0,100% 50%,93% 100%,7% 100%,0 50%);
  display:flex;flex-direction:column;justify-content:center;align-items:center;
  font-weight:900;font-size:50px;line-height:1.02;color:#0E3A25;letter-spacing:.01em}}
.kat{{top:644px;display:flex;justify-content:center;align-items:center;gap:16px;
  font-weight:700;font-size:26px;color:#fff}}
.kat i{{display:block;width:34px;height:3px;background:#E9B649;border-radius:2px}}
</style></head><body>
<div class="a ust"><i></i>2026-2027 İSTANBUL KÜÇÜKLER İL BİRİNCİLİĞİ FİNALİ<i></i></div>
<div class="a bas">TEBRİKLER KEREM ALP!</div>
<svg class="yay" width="560" height="44" viewBox="0 0 560 44"><defs><linearGradient id="g" x1="0" x2="1">
<stop offset="0" stop-color="#E9B649" stop-opacity="0"/><stop offset=".5" stop-color="#FFD86E"/><stop offset="1" stop-color="#E9B649" stop-opacity="0"/></linearGradient></defs>
<path d="M6 40 Q280 -6 554 40 Q280 6 6 40Z" fill="url(#g)"/></svg>
<div class="c s1">Satrançta</div>
<div class="c s2">İSTANBUL<br>ÜÇÜNCÜLÜĞÜ</div>
<div class="plaka"><span>KEREM ALP</span><span>BİLGİN</span></div>
<div class="c kat"><i></i>12 Yaş Genel Kategorisi<i></i></div>
</body></html>"""
src = K / "yazilar.html"; src.write_text(html, encoding="utf-8")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--default-background-color=00000000", "--window-size=1092,1440", "--virtual-time-budget=6000",
                f"--screenshot={K/'yazilar.png'}", f"file://{src}"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
src.unlink()
