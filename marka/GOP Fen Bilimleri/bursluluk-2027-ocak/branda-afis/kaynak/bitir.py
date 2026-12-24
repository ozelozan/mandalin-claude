# PDF'lere kesim/taşma kutularını yazar, önizleme PNG üretir, ölçü-font-karekod kontrolü yapar.
import fitz, cv2
from pathlib import Path
C = Path(__file__).resolve().parent.parent / 'cikti'
cm = 72 / 2.54
for k, ad, w, h, t in [('branda', 'GOP_bursluluk_branda_160x90cm', 160, 90, 0), ('afis', 'GOP_bursluluk_afis_70x90cm', 70, 90, .2)]:
    s = C / f'_{k}.pdf'; d = fitz.open(s); assert len(d) == 1, len(d); p = d[0]
    W, H = (w + 2 * t) * cm, (h + 2 * t) * cm
    n = fitz.open(); q = n.new_page(width=W, height=H); q.show_pdf_page(fitz.Rect(0, 0, W, H), d, 0, clip=fitz.Rect(0, 0, W, H))
    if t: q.set_trimbox(fitz.Rect(t * cm, t * cm, W - t * cm, H - t * cm)); q.set_bleedbox(q.rect)
    n.save(C / f'{ad}_baski.pdf', deflate=True, garbage=3); s.unlink()
    n = fitz.open(C / f'{ad}_baski.pdf'); q = n[0]
    z = 2000 / max(W, H); q.get_pixmap(matrix=fitz.Matrix(z, z)).save(C / f'{ad}_onizleme.png')
    print(ad, [round(v / cm, 2) for v in q.rect], 'font', {f[3] for f in q.get_fonts()}, 'görsel', [i[2:4] for i in q.get_images()])
    if k == 'afis': print('karekod:', cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(C / f'{ad}_onizleme.png')))[0])
