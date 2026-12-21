"""Sunum için görselleri hazırlar.
Girdi: istek JSON (uret.js yazar) -> her öğe: kaynak, hedef, w/h (inç), r (köşe yarıçapı, inç), odak [x,y]
Ayrıca: logo varyantları, ikonlar (SVG -> PNG), QR kod.
Kullanım: python gorsel.py istekler.json
"""
import json, sys, os, io
from PIL import Image, ImageDraw, ImageOps
import fitz  # PyMuPDF: SVG -> PNG
import segno

DPI = 200
KOK = os.path.dirname(os.path.abspath(__file__))


def kirp(kaynak, hedef, w, h, r=0.0, odak=(0.5, 0.5), dpi=DPI, gri=False):
    im = Image.open(kaynak)
    im = ImageOps.exif_transpose(im).convert("RGB")
    W, H = round(w * dpi), round(h * dpi)
    oran = W / H
    iw, ih = im.size
    if iw / ih > oran:  # geniş: yanlardan kırp
        cw, ch = round(ih * oran), ih
    else:
        cw, ch = iw, round(iw / oran)
    ox = min(max(round(odak[0] * iw - cw / 2), 0), iw - cw)
    oy = min(max(round(odak[1] * ih - ch / 2), 0), ih - ch)
    im = im.crop((ox, oy, ox + cw, oy + ch)).resize((W, H), Image.LANCZOS)
    if gri:
        im = ImageOps.grayscale(im).convert("RGB")
    if r and r > 0:
        m = Image.new("L", (W * 3, H * 3), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 3 - 1, H * 3 - 1), radius=round(r * dpi * 3), fill=255)
        m = m.resize((W, H), Image.LANCZOS)
        im = im.convert("RGBA")
        im.putalpha(m)
        im.save(hedef, optimize=True)
    else:
        im.save(hedef, quality=88, optimize=True)


def logo_beyaz(kaynak, hedef):
    """Koyu zemin için: yazı (SANSE + alt satır) beyaz, amblem kendi rengi."""
    im = Image.open(kaynak).convert("RGBA")
    px = im.load()
    W, H = im.size
    sinir = int(H * 0.57)  # amblem üstte, yazı altta
    for y in range(sinir, H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a:
                px[x, y] = (255, 255, 255, a)
    im.save(hedef)


def svg_png(svg_metin, hedef, boy):
    doc = fitz.open(stream=svg_metin.encode("utf-8"), filetype="svg")
    s = boy / doc[0].rect.width
    pix = doc[0].get_pixmap(matrix=fitz.Matrix(s, s), alpha=True)
    pix.save(hedef)


def qr(veri, hedef, koyu="#0E2D5C"):
    q = segno.make(veri, error="m")
    q.save(hedef, scale=24, border=2, dark=koyu, light="#FFFFFF")


if __name__ == "__main__":
    istek = json.load(open(sys.argv[1]))
    for g in istek.get("kirpma", []):
        if os.path.exists(g["hedef"]) and os.path.getmtime(g["hedef"]) > os.path.getmtime(g["kaynak"]) and not istek.get("zorla"):
            continue
        kirp(g["kaynak"], g["hedef"], g["w"], g["h"], g.get("r", 0), tuple(g.get("odak", [0.5, 0.5])), gri=g.get("gri", False))
    for ik in istek.get("ikon", []):
        svg_png(ik["svg"], ik["hedef"], ik.get("boy", 256))
    if "logo" in istek:
        logo_beyaz(istek["logo"]["kaynak"], istek["logo"]["beyaz"])
    for q in istek.get("qr", []):
        qr(q["veri"], q["hedef"], q.get("koyu", "#0E2D5C"))
    print("görseller hazır:", len(istek.get("kirpma", [])), "kırpma,", len(istek.get("ikon", [])), "ikon")
