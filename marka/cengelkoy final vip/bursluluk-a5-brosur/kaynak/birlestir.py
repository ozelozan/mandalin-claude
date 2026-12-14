"""Ön ve arka PDF'leri tek baskı dosyasında birleştirir, sayfa boyutunu tam 154x216 mm yapar (A5 + 3 mm taşma)."""
import sys, fitz
MM = 72 / 25.4
out = fitz.open()
for f in sys.argv[2:]:
    out.insert_pdf(fitz.open(f))
for p in out:
    p.set_mediabox(fitz.Rect(0, 0, 154 * MM, 216 * MM))
    p.set_trimbox(fitz.Rect(3 * MM, 3 * MM, 151 * MM, 213 * MM))
out.save(sys.argv[1], deflate=True)
print(sys.argv[1], [(round(p.rect.width / MM, 2), round(p.rect.height / MM, 2)) for p in out])
