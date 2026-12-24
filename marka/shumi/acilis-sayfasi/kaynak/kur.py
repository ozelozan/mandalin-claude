"""Şablon + PDF'ten çıkan yollar -> site/index.html ve favicon.svg (yazı tipi sayfaya gömülü)
Kullanım: ~/tools/venv-img/bin/python kaynak/kur.py"""
import base64, json, os
K = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(K, '..', 'site')
L = json.load(open(K + '/logo-parcalar.json')); y = [o['d'] for o in L['yollar']]
p = lambda i, c, n: '<path class="%s" style="--n:%d" d="%s"/>' % (c, n, y[i])
svg = ['<svg viewBox="%s" role="img" aria-label="shumi, kendini daha çok sev">' % L['viewBox'],
 # gülüş, m harfinin parçası: maske önce yalnız m'yi, sonra yay boyunca gülüşü açar
 '<defs><mask id="m" maskUnits="userSpaceOnUse" x="170" y="0" width="190" height="130"><path fill="#fff" d="M170 30H262.9V95.2H170Z"/>'
 '<path class="iz" pathLength="1" fill="none" stroke="#fff" stroke-width="46" stroke-linecap="butt" d="M236.5 80A52 52 0 0 0 334.6 44"/></mask></defs>',
 p(0,'h',0), p(1,'h',1), p(2,'h',2),
 '<g class="h" style="--n:3"><g class="gulus" mask="url(#m)"><path d="%s"/></g></g>' % y[5],
 p(4,'h',4), '<path class="nokta" d="%s"/>' % y[3]]
svg += [p(i,'t',i-6) for i in range(6, 23)] + ['</svg>']
# favicon: logonun kendi "s" harfi, etiketteki turuncu zeminde
x0,y0,x1,y1 = L['yollar'][0]['kutu']; b = 84
open(S+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"><rect width="%d" height="%d" rx="16" fill="#F05324"/><path fill="#fff" transform="translate(%.2f %.2f)" d="%s"/></svg>' % (b,b,b,b,(b-x1-x0)/2,(b-y1-y0)/2,y[0]))
from fontTools import subset
o = subset.Options()
o.flavor = 'woff'; ad = 'yazi.woff'
f = subset.load_font('/Volumes/Mini_MAN/dosyalar/02-Fontlar/open-sans/OpenSans-Semibold.ttf', o)
s = subset.Subsetter(o); s.populate(unicodes=list(range(32,127))+[ord(c) for c in 'çÇğĞıİöÖşŞüÜâîû’‘“”–…·©']); s.subset(f)
subset.save_font(f, K+'/'+ad, o)
yazi = base64.b64encode(open(K+'/'+ad,'rb').read()).decode()
open(S+'/index.html','w').write(open(K+'/sablon.html').read().replace('<!--LOGO-->', ''.join(svg)).replace('<!--YAZI-->', yazi))
