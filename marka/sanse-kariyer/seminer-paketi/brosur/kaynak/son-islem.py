"""Kesim/taşma kutularını yazar, denetler; önizleme PNG'lerini ve ekran PDF'ini (kesilmiş) çıkarır."""
import sys, fitz
ham, son, hazir = sys.argv[1:]
MM = 72 / 25.4
d = fitz.open(ham)
print("sayfa:", len(d), [tuple(round(v / MM, 1) for v in (p.rect.width, p.rect.height)) for p in d])
for p in d:
    H = p.mediabox.height  # Chromium tam punta yuvarlar: 304x217 basıp tam 303x216'ya kırp
    p.set_mediabox(fitz.Rect(0, H - 216 * MM, 303 * MM, H))
    r = p.rect
    p.set_bleedbox(r)
    p.set_trimbox(fitz.Rect(3 * MM, 3 * MM, 300 * MM, 213 * MM))
print("ölçü:", [round(v / MM, 2) for v in (d[0].rect.width, d[0].rect.height)], "kesim:", [round(v / MM, 2) for v in d[0].trimbox])
d.save(son, garbage=4, deflate=True)
d = fitz.open(son)
print("fontlar:", sorted({(f[2], f[3]) for p in d for f in p.get_fonts()}))
kesim = fitz.Rect(3 * MM, 3 * MM, 300 * MM, 213 * MM)
for ad, p in zip(("dis", "ic"), d):
    p.get_pixmap(dpi=170, clip=kesim).save(f"{hazir}/{ad}.png")
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            x0, y0, x1, y1 = (v / MM - 3 for v in l["bbox"])
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t and (x0 < 8 or x1 > 289 or y1 > 204 or y0 < 7): print("kenara yakın:", ad, t[:40], [round(v, 1) for v in (x0, y0, x1, y1)])
            if t and x0 < 153.4 and x1 > 143.6: print("kat payında:", ad, t[:40], round(x0, 1), round(x1, 1))
