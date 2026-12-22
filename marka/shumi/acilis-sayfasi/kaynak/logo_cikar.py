"""PDF 1. sayfadaki logoyu birebir vektör olarak çıkarır (yeniden çizim yok).
Kullanım: python3 -I logo_cikar.py <pdf> <cikti.svg> <parcalar.json>"""
import re, zlib, sys, json
d = open(sys.argv[1], 'rb').read()
def akis(n):
    m = re.search(rb'(?<!\d)%d 0 obj.*?stream\r?\n' % n, d, re.S)
    return zlib.decompressobj().decompress(d[m.end():]).decode('latin1')
ic = '\n'.join(akis(n) for n in (12, 13, 14, 15, 16, 17, 18, 19)) if len(sys.argv) < 5 else akis(int(sys.argv[4]))
H = 841.89
f = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
yollar, st, ox, oy, cx, cy = [], [], 0, 0, 0, 0
yol = []
for t in ic.split():
    if re.fullmatch(r'[-+]?\d*\.?\d+', t): st.append(float(t)); continue
    P = lambda i: (ox + st[i], H - oy - st[i+1])
    if t == 'cm': ox, oy = st[-2], st[-1]
    elif t in 'ml' and len(t) == 1:
        cx, cy = P(0); yol.append((t.upper(), [(cx, cy)]))
    elif t == 'c': a = [P(0), P(2), P(4)]; yol.append(('C', a)); cx, cy = a[-1]
    elif t == 'v': a = [(cx, cy), P(0), P(2)]; yol.append(('C', a)); cx, cy = a[-1]
    elif t == 'y': a = [P(0), P(2), P(2)]; yol.append(('C', a)); cx, cy = a[-1]
    elif t == 'h': yol.append(('Z', []))
    elif t in ('f', 'f*'): yollar.append(yol); yol = []
    elif t in ('n', 'W'): yol = []
    st = []
nok = [p for y in yollar for k, a in y for p in a]
x0, y0 = min(p[0] for p in nok), min(p[1] for p in nok)
x1, y1 = max(p[0] for p in nok), max(p[1] for p in nok)
out = []
for y in yollar:
    s = ''.join(k + ' '.join(f(px-x0)+' '+f(py-y0) for px, py in a) for k, a in y)
    ps = [p for k, a in y for p in a]
    out.append(dict(d=s, kutu=[round(v, 2) for v in (min(p[0] for p in ps)-x0, min(p[1] for p in ps)-y0, max(p[0] for p in ps)-x0, max(p[1] for p in ps)-y0)]))
vb = '0 0 %s %s' % (f(x1-x0), f(y1-y0))
json.dump(dict(viewBox=vb, yollar=out), open(sys.argv[3], 'w'), indent=1)
open(sys.argv[2], 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" fill="#F05324"><title>shumi</title>%s</svg>\n' % (vb, ''.join('<path d="%s"/>' % o['d'] for o in out)))
print(vb); [print(i, o['kutu'], len(o['d'])) for i, o in enumerate(out)]
