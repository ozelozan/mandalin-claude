# ChatGPT ham görselleri (1092x1440) → 1080x1350 zemin: ham görseldeki boş kömür bandın üstü 1190 px'e gelecek
# şekilde ölçeklenir, yanlar kenar sütunu uzatılarak doldurulur; 1190 altı build.js'teki vektör logo bandıyla örtülür.
from PIL import Image
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parent.parent
for k in ['hardal', 'krem', 'komur']:
    im = Image.open(R / f'chatgpt/ham-{k}.png').convert('RGB'); w, h = im.size
    a = np.asarray(im).astype(int)
    # bant üstü: alttan yukarı, satır ortalaması kömüre (koyu, düz) yakın olan son satır
    y = h - 1
    while y > 0 and a[y].mean() < 60 and a[y].std() < 12: y -= 1
    band = y + 1
    s = 1190 / band; nw, nh = round(w * s), round(h * s)
    sm = im.resize((nw, nh), Image.LANCZOS)
    pg = Image.new('RGB', (1080, 1350), (31, 27, 24))
    x0 = (1080 - nw) // 2
    pg.paste(sm, (x0, 0))
    if x0 > 0:
        pg.paste(sm.crop((0, 0, 1, nh)).resize((x0, nh)), (0, 0))
        pg.paste(sm.crop((nw - 1, 0, nw, nh)).resize((1080 - x0 - nw, nh)), (x0 + nw, 0))
    else:
        pg = Image.new('RGB', (1080, 1350), (31, 27, 24)); pg.paste(sm.crop((-x0, 0, -x0 + 1080, nh)), (0, 0))
    pg.save(R / f'chatgpt/zemin-{k}.png'); print(k, 'bant', band, 'ölçek', round(s, 3), 'genişlik', nw)
