# LGS kupalarını Instagram afişinden (DZurKiIjGLx) kesip krem zemini şeffaf yapar.
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src = Image.open('kaynak/instagram/ig-lgs-3yil.jpg').convert('RGB')
boxes = {'kupa-2024': (120, 690, 580, 1125), 'kupa-2025': (180, 1105, 540, 1435), 'kupa-2026': (120, 1430, 580, 1840)}
for name, b in boxes.items():
    im = src.crop(b); a = np.asarray(im).astype(float) / 255
    mx, mn = a.max(2), a.min(2); sat = (mx - mn) / np.maximum(mx, 1e-3)
    cand = (mx > 0.70) & (sat < 0.32)
    lab, n = ndimage.label(cand)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    # kulpların içindeki kapalı krem boşluklar
    for i in range(1, n + 1):
        m = lab == i
        xc = np.nonzero(m)[1].mean() / m.shape[1]
        if i not in edge and m.sum() > 600 and sat[m].mean() < 0.16 and abs(xc - 0.5) > 0.2:
            bg |= m
    bg = ndimage.binary_opening(bg, iterations=1)
    fg = ~bg
    flab, fn = ndimage.label(fg)
    H, W = fg.shape
    for i in range(1, fn + 1):
        m = flab == i; ys, xs = np.nonzero(m)
        border = ys.min() == 0 or xs.min() == 0 or ys.max() == H - 1 or xs.max() == W - 1
        if m.sum() < 120 or (border and m.sum() < 6000):
            fg[m] = False
    alpha = fg.astype(np.uint8) * 255
    al = Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert('RGBA'); out.putalpha(al)
    out = out.crop(out.getbbox())
    out.save(f'uretim/hf/assets/{name}.png'); print(name, out.size)
