# "TEBRİKLER İKRA!" — düz (eğik değil), okunaklı Montserrat 900, düz altın; şeffaf PNG (1092x170) -> baslik.png
import subprocess, pathlib
K = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
html = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@900&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0}html,body{width:1092px;height:170px;background:transparent;overflow:hidden}
.b{width:1092px;height:170px;display:flex;align-items:center;justify-content:center;
font-family:'Montserrat';font-weight:900;font-size:98px;letter-spacing:.01em;line-height:1;
color:#F4C34A;text-shadow:0 4px 14px rgba(30,0,10,.45)}</style></head>
<body><div class="b">TEBRİKLER İKRA!</div></body></html>"""
src = K / "baslik.html"; src.write_text(html, encoding="utf-8")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--default-background-color=00000000", "--window-size=1092,170", "--virtual-time-budget=6000",
                f"--screenshot={K/'baslik.png'}", f"file://{src}"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
