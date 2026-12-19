# Maarif ChatGPT zemini (1080x1350) → A5 oranı (1080x1521): üstte 6 mm krem (ilk satır uzatılır), görselin 0-990 px'i, altı krem.
from PIL import Image
from pathlib import Path
R = Path(__file__).resolve().parent.parent
z = Image.open(R / 'girdi/maarif-zemin.png').convert('RGB'); W = 1080; H = round(214 / 152 * W); T = round(6 / 152 * W)
pg = Image.new('RGB', (W, H), z.getpixel((540, 1000)))
pg.paste(z.crop((0, 0, W, 1)).resize((W, T)), (0, 0)); pg.paste(z.crop((0, 0, W, 990)), (0, T))
pg.paste(z.crop((0, 989, W, 990)).resize((W, H - T - 990)), (0, T + 990))
pg.save(R / 'girdi/maarif-zemin-a5.png'); print('40 bandı alt mm', round((T + 979) * 152 / W, 1))
