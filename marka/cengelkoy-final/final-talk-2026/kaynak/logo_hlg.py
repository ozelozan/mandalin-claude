"""SDR (sRGB) logo PNG'sini HLG / BT.2020 videoya bindirmek için 16-bit PNG'ye çevirir.
SDR beyaz = HLG %75 sinyal (BT.2408). Kullanım: python3 logo_hlg.py girdi.png cikti.png genislik
"""
import sys
import numpy as np
from PIL import Image

src, dst, width = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert("RGBA")
bbox = im.getbbox()
im = im.crop(bbox)
h = 2 * round(im.height * width / im.width / 2)
im = im.resize((width, h), Image.LANCZOS)
# Açık zeminde okunabilsin diye yumuşak gölge (plaka değil): kenar payı + bulanık alfa
from PIL import ImageFilter
pad = 2 * round(width * 0.06)
canvas = Image.new("RGBA", (width + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
shadow_a = Image.new("L", canvas.size, 0)
shadow_a.paste(im.getchannel("A"), (pad, pad + max(1, width // 120)))
shadow_a = shadow_a.filter(ImageFilter.GaussianBlur(width / 60)).point(lambda v: int(v * 0.6))
canvas.putalpha(shadow_a)
canvas.alpha_composite(im, (pad, pad))
im = canvas
width, h = im.size
a = np.asarray(im).astype(np.float64) / 255.0
rgb, alpha = a[..., :3], a[..., 3:]

lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
M = np.array([[0.6274, 0.3293, 0.0433],
              [0.0691, 0.9195, 0.0114],
              [0.0164, 0.0880, 0.8956]])
lin = np.clip(lin @ M.T, 0, 1)
A, B, C = 0.17883277, 0.28466892, 0.55991073
E = lin * 0.2647  # SDR beyaz -> HLG %75
hlg = np.where(E <= 1 / 12, np.sqrt(3 * E), A * np.log(np.maximum(12 * E - B, 1e-9)) + C)
out = np.concatenate([np.clip(hlg, 0, 1), alpha], axis=-1)
# PIL 16-bit RGBA yazamadığından ffmpeg ile yazılır: ham rgba64le dosyası
raw = (out * 65535 + 0.5).astype("<u2").tobytes()
open(dst + ".rgba64", "wb").write(raw)
print(f"{width}x{h}")
