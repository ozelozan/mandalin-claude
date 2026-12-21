// GOP Fen Bilimleri — küp blok: dış kutu (80x80x80 mm) + bloknot sayfası (79x79 mm).
// Kalıp: girdi/kup-blok-sablon.ai (Otorite örneği) bıçak ve kırım çizgileri birebir; artboard 356x336 mm, koordinatlar mm.
// Yüzler (soldan): 1 yan (logo kartı) · 2 ön (logo + iletişim) · 3 yan (Instagram karekodu) · 4 arka (çekme oyuğu) · yapıştırma kulağı.
// 2. yüzün üstü: A kapak ön yarısı (kömür kart, logo) · B kapak arka yarısı (örnekteki gibi ters logo) · dil.
// Sayfa: 85x85 mm (79x79 net + 3 mm taşma), üstte kömür bant (logo + slogan, telefon, web).
// Çıktılar: cikti/GOP_kup_blok_kutu_baski.pdf (bıçaklı), _bicaksiz.pdf, GOP_kup_blok_kutu_bicak.svg,
//           cikti/GOP_kup_blok_sayfa_baski.pdf, önizleme PNG'leri.
// Çalıştırma: NODE_PATH=<playwright-core ve @fontsource/urbanist bulunan node_modules> node kaynak/kup.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const W = 356, HH = 336;

// Bıçak hattı (şablondan, mm)
const CUT = `M331.71 256.47L343.88 245.01V185.39L331.8 176.21H319.45C314.51 175.95 314.16 182.3 314.16 182.3L309.31 233.28C309.22 238.22 303.93 238.13 303.93 238.13H280.56C274.29 238.74 274.21 232.31 274.21 232.31L269.53 181.42C269.18 176.57 263.97 176.39 263.97 176.39H249.69V70.4H174.19V176.39H172.08L171.9 96.31L170.4 22.67C171.02 16.49 165.37 16.41 165.37 16.41H97.29C93.32 17.38 93.23 21.96 93.23 21.96L91.82 96.22L92 176.21H89.7V70.73H14.21V176.39H11.91V256.29L12.84 257.4V296.95L51.87 297.04C59.23 296.34 56.23 289.32 56.23 289.32L50.94 279.45L91.91 256.21L92.97 257.18V312.39L113.34 312.3V296.6H150.47V312.21L170.75 312.3V257.53L171.94 256.43L212.82 279.31L206.87 290.51C205.46 295.94 211.28 296.91 211.28 296.91H250.75L250.92 257.62L251.8 256.43L273.94 296.42V305.77C274.12 312.03 280.64 312.34 280.64 312.34H303.22C308.82 312.39 309.79 306.39 309.79 306.39V296.47L331.71 256.47Z`;
// Kırım çizgileri (şablondaki yeşil)
const KIRIM = 'M331.97 176.28V256.69 M12.18 256.52H331.97 M251.89 256.52V176.56 M171.99 256.52V176.67 M91.73 256.34V176.38 M14.04 96.53H89.79 M174.29 96.27H249.78 M14.36 176.26H249.78 M91.91 96.35H171.91 M92.11 136.48H171.81';
const bicak = `<path d="${CUT}" fill="none" stroke="#EC008C" stroke-width=".25"/><path d="${KIRIM}" fill="none" stroke="#00A651" stroke-width=".25"/>`;

const qr = fs.readFileSync(path.join(R, 'girdi/instagram-karekod.svg'), 'utf8').match(/<path[^>]*\/>/)[0];
// Yüz sınırları (net): [x0,y0,x1,y1]
const Y = { 1: [11.9, 176.3, 91.8, 256.5], 2: [91.8, 176.3, 172, 256.5], 3: [172, 176.3, 251.9, 256.5], 4: [251.9, 176.3, 332, 256.5], A: [91.9, 136.5, 171.9, 176.3], B: [91.9, 96.4, 171.9, 136.5] };
const kart = (k, r = 6) => { const [x0, y0, x1, y1] = Y[k]; return `<rect x="${x0 + 3}" y="${y0 + 3}" width="${x1 - x0 - 6}" height="${y1 - y0 - 6}" rx="${r}" fill="${K}"/>`; };
const halka = (cx, cy, rs) => rs.map((r, i) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${H}" stroke-width="${i ? .35 : .7}" opacity="${i ? .55 : 1}"/>`).join('');

const zemin = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${HH}" style="position:absolute;left:0;top:0;width:${W}mm;height:${HH}mm">
 <defs><clipPath id="y2"><rect x="${Y[2][0]}" y="${Y[2][1]}" width="80.2" height="80.2"/></clipPath>
  <clipPath id="k3"><rect x="${Y[3][0] + 3}" y="${Y[3][1] + 3}" width="73.9" height="74.2" rx="6"/></clipPath></defs>
 <path d="${CUT}" fill="${C}" stroke="${C}" stroke-width="6" stroke-linejoin="round"/>
 ${kart(1)}${kart(3)}${kart('A', 5)}
 <g clip-path="url(#y2)">${halka(Y[2][2], Y[2][1], [10, 18, 26])}</g>
 <g clip-path="url(#k3)">${halka(Y[3][2] - 3, Y[3][1] + 3, [9, 16, 23])}</g>
</svg>`;

const at = (id, x, y, css, html, p) => `<div id="${id}" data-p="${p}" style="position:absolute;left:${x}mm;top:${y}mm;${css}">${html}</div>`;
const img = (f, w, css = '') => `<img src="${F('girdi/' + f)}" style="width:${w}mm;display:block;${css}">`;
const cx = (k, w) => (Y[k][0] + Y[k][2]) / 2 - w / 2;
const ig = `<svg viewBox="0 0 24 24" width="3.4mm" height="3.4mm" fill="none" stroke="${H}" stroke-width="2" stroke-linecap="round"><rect x="4" y="4" width="16" height="16" rx="4.5"/><circle cx="12" cy="12" r="3.8"/></svg>`;

const icerik = `
 ${/* 1. yüz: kömür kart, silik G + ters dikey logo + slogan */''}
 <div style="position:absolute;left:${Y[1][0] + 3}mm;top:${Y[1][1] + 3}mm;width:73.9mm;height:74.2mm;border-radius:6mm;overflow:hidden"><img src="${F('girdi/GOP-FBP_G-amblem_mono-beyaz.svg')}" style="position:absolute;left:23mm;top:16mm;width:62mm;opacity:.06"></div>
 ${at('y1-logo', cx(1, 46), 193, 'width:46mm', img('GOP-FBP_G-dikey_ters.svg', 46), 1)}
 ${at('y1-slogan', cx(1, 60), 238, `width:60mm;text-align:center;color:${C};font-weight:800;font-size:3.1mm;line-height:1.2;white-space:nowrap`, `Hedefe giden yolda <span style="color:${H}">premium</span> eğitim`, 1)}

 ${/* 2. yüz (ön): krem, renkli dikey logo + iletişim */''}
 ${at('y2-logo', cx(2, 48), 188, 'width:48mm', img('GOP-FBP_G-dikey_renkli.svg', 48), 2)}
 ${at('y2-alt', cx(2, 64), 234, `width:64mm;text-align:center;color:${K}`,
    `<div style="width:14mm;height:.45mm;background:${H};margin:0 auto 1.8mm"></div>
     <div style="font-weight:900;font-size:3.9mm;letter-spacing:.03em;white-space:nowrap">0535 103 61 65</div>
     <div style="font-weight:700;font-size:2.8mm;margin-top:.6mm;white-space:nowrap">gopfenbilimleri.com</div>`, 2)}

 ${/* 3. yüz: kömür kart, Instagram karekodu */''}
 ${at('y3-qr', cx(3, 40), 186.5, `width:40mm;display:flex;flex-direction:column;align-items:center;gap:2mm`,
    `<div style="font-weight:900;font-size:2.7mm;letter-spacing:.14em;color:${H};white-space:nowrap">BİZİ TAKİP EDİN</div>
     <div style="width:36mm;height:36mm;background:${C};border-radius:2.6mm;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 33 33" width="30mm" height="30mm" shape-rendering="crispEdges">${qr}</svg></div>
     <div style="display:flex;align-items:center;gap:1.2mm;color:${C};font-weight:800;font-size:2.9mm;white-space:nowrap">${ig}@gopfenbilimleripremium</div>`, 3)}

 ${/* 4. yüz (arka, çekme oyuğu): oyuğun altında web + telefon */''}
 ${at('y4-alt', cx(4, 70), 243.6, `width:70mm;text-align:center;color:${K};font-weight:700;font-size:2.7mm;white-space:nowrap`,
    `gopfenbilimleri.com &nbsp;<span style="color:${H}">●</span>&nbsp; 0535 103 61 65`, 4)}

 ${/* A: kapak ön yarısı — kömür kart, ters yatay logo */''}
 ${at('a-logo', cx('A', 56), 145.8, 'width:56mm', img('GOP-FBP_G-yatay_ters.svg', 56), 'A')}
 ${/* B: kapak arka yarısı — örnekteki gibi ters basılır */''}
 ${at('b-logo', cx('B', 54), 107.3, 'width:54mm;transform:rotate(180deg)', img('GOP-FBP_G-yatay_renkli.svg', 54), 'B')}
`;

// Bloknot sayfası (85x85, 3 mm taşma; net 79x79)
const sayfaIc = `<div id="sy" style="position:relative;width:85mm;height:85mm;background:#fff;overflow:hidden">
 <div style="position:absolute;left:0;top:0;width:85mm;height:20.6mm;background:${K}"></div>
 <div style="position:absolute;left:0;top:20.6mm;width:85mm;height:.6mm;background:${H}"></div>
 <img id="s-logo" data-s="1" src="${F('girdi/GOP-FBP_G-yatay_ters.svg')}" style="position:absolute;left:6.6mm;top:7.7mm;width:28mm">
 <div id="s-sag" data-s="1" style="position:absolute;right:8mm;top:6.25mm;text-align:right;line-height:1.15;white-space:nowrap">
  <div style="font-weight:800;font-size:2.25mm;color:${C}">Hedefe giden yolda</div>
  <div style="font-weight:900;font-size:2.25mm;color:${H}">premium eğitim</div>
  <div style="font-weight:900;font-size:2.7mm;color:${C};margin-top:.55mm;letter-spacing:.02em">0535 103 61 65</div>
  <div style="font-weight:700;font-size:2mm;color:${H}">gopfenbilimleri.com</div></div>
</div>`;

const CSS = `${[600, 700, 800, 900].map(face).join('')}*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}`;
const html = (css, body) => `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}${css}</style><body>${body}</body></html>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  const out = path.join(R, 'cikti'); fs.mkdirSync(out, { recursive: true });
  const f = path.join(R, '_tmp.html');
  fs.writeFileSync(path.join(out, 'GOP_kup_blok_kutu_bicak.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${HH}" width="${W}mm" height="${HH}mm">${bicak}</svg>\n`);
  const kutuCss = `@page{size:${W}mm ${HH}mm;margin:0}html,body{width:${W}mm;height:${HH}mm}#k{position:relative;width:${W}mm;height:${HH}mm;overflow:hidden;background:#fff}`;
  for (const bicakli of [true, false]) {
    fs.writeFileSync(f, html(kutuCss, `<div id="k">${zemin}${icerik}${bicakli ? `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${HH}" style="position:absolute;left:0;top:0;width:${W}mm;height:${HH}mm">${bicak}</svg>` : ''}</div>`));
    const pg = await br.newPage({ viewport: { width: 1346, height: 1270 } });
    await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
    if (bicakli) {
      const m = await pg.evaluate(Y => { const mm = 96 / 25.4, r = {};
        for (const e of document.querySelectorAll('[data-p]')) { const b = e.getBoundingClientRect(), p = Y[e.dataset.p];
          r[e.id] = +Math.min(b.left / mm - p[0], b.top / mm - p[1], p[2] - b.right / mm, p[3] - b.bottom / mm).toFixed(1); }
        return r; }, Y);
      console.log('Kutu — yüz çizgisine en yakın mesafe (mm):', JSON.stringify(m));
      await pg.screenshot({ path: path.join(out, 'GOP_kup_blok_kutu_onizleme.png'), clip: { x: 0, y: 0, width: W * 96 / 25.4, height: HH * 96 / 25.4 } });
    }
    await pg.pdf({ path: path.join(out, bicakli ? 'GOP_kup_blok_kutu_baski.pdf' : 'GOP_kup_blok_kutu_baski_bicaksiz.pdf'), width: W + 'mm', height: HH + 'mm', printBackground: true, preferCSSPageSize: true });
    await pg.close();
  }
  // Sayfa
  fs.writeFileSync(f, html('@page{size:85mm 85mm;margin:0}html,body{width:85mm;height:85mm}', sayfaIc));
  const pg = await br.newPage({ viewport: { width: 322, height: 322 }, deviceScaleFactor: 3.75 });
  await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(600);
  const s = await pg.evaluate(() => { const mm = 96 / 25.4, r = {};
    for (const e of document.querySelectorAll('[data-s]')) { const b = e.getBoundingClientRect();
      r[e.id] = { sol: +(b.left / mm - 3).toFixed(1), sag: +(82 - b.right / mm).toFixed(1), ust: +(b.top / mm - 3).toFixed(1), bant_alt: +(20.6 - b.bottom / mm).toFixed(1) }; }
    return r; });
  console.log('Sayfa — net kesimden mesafe (mm):', JSON.stringify(s));
  await (await pg.$('#sy')).screenshot({ path: path.join(out, 'GOP_kup_blok_sayfa_onizleme.png') });
  await pg.pdf({ path: path.join(out, 'GOP_kup_blok_sayfa_baski.pdf'), width: '85mm', height: '85mm', printBackground: true, preferCSSPageSize: true });
  await br.close(); fs.unlinkSync(f);
})();
