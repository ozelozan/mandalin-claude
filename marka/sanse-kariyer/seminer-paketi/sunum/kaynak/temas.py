# Pexels aday görsellerinden numaralı temas sayfası (seçim için)
import sys, io, urllib.request
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]; ids = sys.argv[2:]
W, H = 420, 280; cols = 5
rows = (len(ids)+cols-1)//cols
sheet = Image.new("RGB", (cols*W, rows*(H+24)), "white")
d = ImageDraw.Draw(sheet)
for i, pid in enumerate(ids):
    url = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&w=500"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=20).read())).convert("RGB")
        im.thumbnail((W-6, H-6))
    except Exception as e:
        im = Image.new("RGB", (W-6, H-6), "gray")
    x, y = (i % cols)*W, (i//cols)*(H+24)
    sheet.paste(im, (x+3, y+3))
    d.text((x+6, y+H+4), f"{i+1}: {pid}", fill="black")
sheet.save(out, quality=80)
