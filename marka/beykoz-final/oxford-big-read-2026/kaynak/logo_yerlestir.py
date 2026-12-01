"""ChatGPT görselini 1080x1440'ye oturtur, Beykoz Final yatay logosunu alt ortaya koyar.

Kullanım: python3 logo_yerlestir.py <chatgpt.png> <cikti.png> [logo_genislik_orani=0.50] [alt_bosluk_px=60]
"""
import sys
from pathlib import Path
from PIL import Image

KAYNAK = Path(__file__).resolve().parent
W, H = 1080, 1440  # Instagram 3:4 dikey

src = Image.open(sys.argv[1]).convert("RGB")
out_path = sys.argv[2]
oran = float(sys.argv[3]) if len(sys.argv) > 3 else 0.50
alt = int(sys.argv[4]) if len(sys.argv) > 4 else 60

# hedef orana kırp (ortadan) ve ölçekle
sw, sh = src.size
hedef = W / H
if sw / sh > hedef:
    nw = int(sh * hedef); src = src.crop(((sw - nw) // 2, 0, (sw - nw) // 2 + nw, sh))
elif sw / sh < hedef:
    nh = int(sw / hedef); src = src.crop((0, (sh - nh) // 2, sw, (sh - nh) // 2 + nh))
img = src.resize((W, H), Image.LANCZOS)

logo = Image.open(KAYNAK / "logo-yatay.png").convert("RGBA")
logo = logo.crop(logo.getbbox())
lw = int(W * oran)
lh = round(logo.height * lw / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS)
img.paste(logo, ((W - lw) // 2, H - alt - lh), logo)
img.save(out_path, quality=95)
print(out_path, "logo", lw, "x", lh)
