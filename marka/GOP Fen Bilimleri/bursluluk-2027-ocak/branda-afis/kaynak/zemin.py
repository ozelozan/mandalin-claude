# ChatGPT sahnesi (chatgpt/sahne-ham.png, 1536x1024) -> Real-ESRGAN 4x -> branda ve afiş zeminleri (JPEG).
# Önce: realesrgan-ncnn-vulkan -i chatgpt/sahne-ham.png -o <x4.png> -n realesrgan-x4plus -s 4
# Çalıştırma: python kaynak/zemin.py <x4.png>
import sys, numpy as np
from PIL import Image
from pathlib import Path
R = Path(__file__).resolve().parent.parent
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
h, w, _ = im.shape
KO = im[200:3800, 4600:6100].mean((0, 1))  # sahnenin kendi boş zemin rengi; ek yeri görünmez
print('zemin rengi', KO.round(1))
rng = np.random.default_rng(1)
# sağ boş alan düz kömüre yumuşak geçer, böylece ek yeri görünmez
x = np.clip((np.arange(w) - 3500) / 1300, 0, 1); a = (x * x * (3 - 2 * x))[None, :, None]
im = im * (1 - a) + KO * a
def kur(ad, Wcm, Hcm, gen, x0, y0, alt=None):
    """gen: sahnenin genişliği (cm); x0,y0: sol üst köşesi (cm). alt: (y1,y2) cm arasında kömüre geçiş"""
    p = w / gen; W, H = round(Wcm * p), round(Hcm * p)
    pg = np.tile(KO, (H, W, 1)).astype(np.float32)
    X, Y = round(x0 * p), round(y0 * p)
    sx, sy = max(0, -X), max(0, -Y); dx, dy = max(0, X), max(0, Y)
    cw, ch = min(w - sx, W - dx), min(h - sy, H - dy)
    part = im[sy:sy + ch, sx:sx + cw].copy()
    if dy: # üst kenar yumuşatma
        n = round(4 * p); t = np.clip(np.arange(ch) / n, 0, 1)[:, None, None]; part = part * t + KO * (1 - t)
    pg[dy:dy + ch, dx:dx + cw] = part
    if alt:
        yy = np.arange(H) / p; t = np.clip((yy - alt[0]) / (alt[1] - alt[0]), 0, 1)[:, None, None]; pg = pg * (1 - t) + KO * t
    pg += rng.random(pg.shape[:2], dtype=np.float32)[..., None]  # hafif titreşim: bantlaşma ve basamak olmaz
    Image.fromarray(pg.clip(0, 255).astype(np.uint8)).save(R / f'girdi/zemin-{ad}.jpg', quality=93, subsampling=0, dpi=(p * 2.54, p * 2.54))
    print(ad, W, H, 'dpi', round(p * 2.54))
kur('branda', 160, 90, 120, 0, 1.5)
kur('afis', 70.4, 90.4, 74, -3.6, 15.6, (53.5, 59))
