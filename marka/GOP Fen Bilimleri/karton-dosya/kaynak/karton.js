// GOP Fen Bilimleri — cepli karton dosya (dış yüz baskısı).
// Kalıp: girdi/ornek-sablon.pdf'teki bıçak hattı birebir (mm). Kapaklar 220x310 mm (arka 139-359, ön 359-579),
// arka kapağa bağlı 80 mm cep (kartvizit yuvalı), 18 mm yapıştırma kulağı, 2,5 mm taşma.
// Sayfa = bıçak hattının dış sınırı: 463x395 mm (şablonda x 118.5-581.5, y 52.5-447.5). Tüm ölçüler şablon koordinatında.
// Çıktılar: cikti/GOP_karton_dosya_baski.pdf (bıçaklı), cikti/GOP_karton_dosya_baski_bicaksiz.pdf,
//           cikti/GOP_karton_dosya_bicak.svg, cikti/GOP_karton_dosya_onizleme.png
// Çalıştırma: NODE_PATH=<playwright-core ve @fontsource/urbanist bulunan node_modules> node kaynak/karton.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const OX = 118.5, OY = 52.5, W = 463, HH = 395;

// Bıçak (kesim) hattı — şablondan
const CUT = 'M136.5 283.25V52.5H581.5V367.5H358.5V393.7C358.6 396.46 357.95 399.23 356.63 401.67L356.59 401.74C355.2 404.11 353.24 406.11 350.89 407.54L301.86 441.72C299.03 443.69 295.86 445.15 292.52 446.03C289.12 446.92 285.61 447.4 282.1 447.5H137V366.49L118.5 360.62V289.8Z';
// Net kesim / kırım çizgileri (şablondaki magenta)
const TRIM = 'M139 55H579V365H139Z M359 55V365 M139.5 365V445H282.03C285.35 444.91 288.67 444.44 291.88 443.61C294.94 442.8 297.83 441.46 300.43 439.67L349.53 405.44C351.55 404.23 353.24 402.52 354.43 400.48C355.55 398.42 356.09 396.09 356 393.74V365 M139 285L121 291.55V358.79L139.5 364.66';
const SLIT = 'M182.5 378.03L167.21 393.32 M255.21 418.74L239.92 434.03'; // kartvizit yuvaları (kesim)
const bicak = `<path d="${CUT}" fill="none" stroke="#231F20" stroke-width=".2"/><path d="${SLIT}" fill="none" stroke="#231F20" stroke-width=".2"/><path d="${TRIM}" fill="none" stroke="#EC008C" stroke-width=".1"/>`;

const qr = fs.readFileSync(path.join(R, 'girdi/instagram-karekod.svg'), 'utf8').match(/<path[^>]*\/>/)[0];
// Hedef halkaları (logo konsepti "hedefin merkezi") — ön kapak sağ üst köşe
const halka = [22, 40, 58, 76].map((r, i) => `<circle cx="581.5" cy="52.5" r="${r}" fill="none" stroke="${H}" stroke-width="${i ? .45 : .9}" opacity="${i ? .55 : 1}"/>`).join('');

const zemin = `<svg id="zemin" xmlns="http://www.w3.org/2000/svg" viewBox="${OX} ${OY} ${W} ${HH}" style="position:absolute;left:0;top:0;width:${W}mm;height:${HH}mm">
 <defs><clipPath id="kes"><path d="${CUT}"/></clipPath><clipPath id="on"><rect x="359" y="52.5" width="222.5" height="315"/></clipPath></defs>
 <g clip-path="url(#kes)">
  <rect x="118.5" y="52.5" width="240.5" height="312.5" fill="${K}"/>
  <rect x="359" y="52.5" width="222.5" height="315" fill="${C}"/>
  <rect x="118.5" y="365" width="240.5" height="82.5" fill="${C}"/>
  <g clip-path="url(#on)">${halka}</g>
  <rect x="359" y="311" width="222.5" height="1.3" fill="${H}"/>
  <rect x="359" y="312.3" width="222.5" height="55.2" fill="${K}"/>
  <rect x="139.5" y="365" width="216.5" height="1.3" fill="${H}" opacity="0"/>
 </g>
</svg>`;

const ic = {
  pin: '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
  tel: '<path d="M6.6 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.1 6.1l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/>',
  web: '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.5 3.8 5.3 3.8 8.5s-1.2 6-3.8 8.5c-2.6-2.5-3.8-5.3-3.8-8.5s1.2-6 3.8-8.5z"/>',
  ig: '<rect x="4" y="4" width="16" height="16" rx="4.5"/><circle cx="12" cy="12" r="3.8"/><circle cx="16.9" cy="7.1" r=".6" fill="currentColor"/>'
};
const sat = (k, t, fs = 3.6, w = 600) => `<div class="t" style="display:flex;align-items:center;gap:2.6mm;white-space:nowrap"><svg viewBox="0 0 24 24" width="5mm" height="5mm" style="flex:none;color:${H}" fill="none" stroke="${H}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${ic[k]}</svg><span style="font-weight:${w};font-size:${fs}mm;line-height:1.25">${t}</span></div>`;

// Mutlak konumlu katman: şablon koordinatı (mm) doğrudan kullanılır
const at = (id, x, y, css, html, panel) => `<div id="${id}" data-p="${panel}" style="position:absolute;left:${x}mm;top:${y}mm;${css}">${html}</div>`;

const icerik = `<div style="position:absolute;left:${-OX}mm;top:${-OY}mm;width:700mm;height:500mm">
 ${/* ARKA KAPAK (sol, kömür) */''}
 <img src="${F('girdi/GOP-FBP_G-amblem_mono-beyaz.svg')}" style="position:absolute;left:184mm;top:82mm;width:130mm;opacity:.06">
 ${at('a-logo', 151, 248, 'width:92mm', `<img src="${F('girdi/GOP-FBP_G-yatay_ters.svg')}" style="width:100%;display:block">`, 'arka')}
 ${at('a-cizgi', 151, 286, `width:196mm;height:.5mm;background:${H}`, '', 'arka')}
 ${at('a-bilgi', 151, 293, `color:${C};display:flex;flex-direction:column;gap:2.3mm`,
    sat('pin', 'Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5<br>Gaziosmanpaşa Meydan / İstanbul', 3.4) +
    sat('tel', '0535 103 61 65', 4.6, 800) +
    sat('web', 'gopfenbilimleri.com', 3.8, 700) +
    sat('ig', '@gopfenbilimleripremium', 3.8, 700), 'arka')}
 ${at('a-qr', 309, 291, `width:38mm;display:flex;flex-direction:column;align-items:center;gap:2.2mm`,
    `<div style="width:38mm;height:38mm;background:${C};border-radius:3mm;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 33 33" width="31mm" height="31mm" shape-rendering="crispEdges">${qr}</svg></div>
     <div class="t" style="color:${C};font-weight:800;font-size:2.9mm;letter-spacing:.06em;text-align:center;line-height:1.25;white-space:nowrap">INSTAGRAM'DA<br><span style="color:${H}">TAKİP EDİN</span></div>`, 'arka')}

 ${/* ÖN KAPAK (sağ, krem) */''}
 ${at('o-logo', 411, 115.5, 'width:116mm', `<img src="${F('girdi/GOP-FBP_G-dikey_renkli.svg')}" style="width:100%;display:block">`, 'on')}
 ${at('o-slogan', 389, 225.5, `width:160mm;text-align:center;color:${K}`,
    `<div class="t" style="font-weight:900;font-size:8.6mm;line-height:1.05;letter-spacing:-.01em">Hedefe giden yolda</div>
     <div style="display:inline-block;margin-top:2mm;background:${K};color:${C};font-weight:900;font-size:8.6mm;line-height:1;padding:1.8mm 4mm 2.2mm;transform:skew(-8deg)"><span class="t" style="display:inline-block;transform:skew(8deg)"><span style="color:${H}">premium</span> eğitim</span></div>`, 'on')}
 ${at('o-bant-sol', 373, 323, `color:${C}`,
    `<div class="t" style="font-weight:900;font-size:3.3mm;letter-spacing:.2em;color:${H}">LGS HAZIRLIK</div>
     <div class="t" style="font-weight:800;font-size:6.2mm;line-height:1.15;margin-top:1.2mm;white-space:nowrap">5 | 6 | 7 | 8. Sınıflar</div>
     <div class="t" style="font-weight:600;font-size:3mm;margin-top:1.4mm;opacity:.85;white-space:nowrap">Gaziosmanpaşa Meydan</div>`, 'on')}
 ${at('o-bant-sag', 465, 323, `width:102mm;color:${C};text-align:right`,
    `<div class="t" style="font-weight:900;font-size:6.2mm;letter-spacing:.03em;white-space:nowrap">0535 103 61 65</div>
     <div class="t" style="font-weight:800;font-size:3.9mm;margin-top:1.6mm;color:${H};white-space:nowrap">gopfenbilimleri.com</div>
     <div class="t" style="font-weight:600;font-size:3mm;margin-top:1.4mm;opacity:.85;white-space:nowrap">@gopfenbilimleripremium</div>`, 'on')}

 ${/* CEP (içe katlanır; ters basılır, katlanınca düz okunur) */''}
 ${at('c-logo', 258, 376, `width:80mm;transform:rotate(180deg);display:flex;flex-direction:column;align-items:center;gap:1.6mm`,
    `<img src="${F('girdi/GOP-FBP_G-yatay_renkli.svg')}" style="width:64mm;display:block">
     <div class="t" style="font-weight:700;font-size:2.9mm;color:${K};letter-spacing:.03em;white-space:nowrap">gopfenbilimleri.com &nbsp;·&nbsp; 0535 103 61 65</div>`, 'cep')}
</div>`;

const CSS = `${[600, 700, 800, 900].map(face).join('')}
@page{size:${W}mm ${HH}mm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}mm;height:${HH}mm}
body{font-family:U;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}
#sayfa{position:relative;width:${W}mm;height:${HH}mm;overflow:hidden;background:#fff}`;

const sayfa = bicakli => `<div id="sayfa">${zemin}${icerik}${bicakli ? `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${OX} ${OY} ${W} ${HH}" style="position:absolute;left:0;top:0;width:${W}mm;height:${HH}mm">${bicak}</svg>` : ''}</div>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  const out = path.join(R, 'cikti'); fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 'GOP_karton_dosya_bicak.svg'),
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${OX} ${OY} ${W} ${HH}" width="${W}mm" height="${HH}mm">${bicak}</svg>\n`);
  for (const bicakli of [true, false]) {
    const f = path.join(R, '_tmp.html');
    fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}</style><body>${sayfa(bicakli)}</body></html>`);
    const pg = await br.newPage({ viewport: { width: 1750, height: 1493 }, deviceScaleFactor: 1 });
    await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
    if (bicakli) {
      // Ölçüm: her yazı/öğenin kendi panelinin net kesim/kırım çizgisine en yakın mesafesi (mm)
      const m = await pg.evaluate(({ OX, OY }) => {
        const mm = 96 / 25.4, P = { arka: [139, 55, 359, 365], on: [359, 55, 579, 365], cep: [139.5, 365, 349, 445] };
        const S = document.getElementById('sayfa').getBoundingClientRect(), r = {};
        for (const e of document.querySelectorAll('[data-p]')) {
          const b = e.getBoundingClientRect(), p = P[e.dataset.p];
          const x0 = (b.left - S.left) / mm + OX, y0 = (b.top - S.top) / mm + OY, x1 = (b.right - S.left) / mm + OX, y1 = (b.bottom - S.top) / mm + OY;
          r[e.id] = +Math.min(x0 - p[0], y0 - p[1], p[2] - x1, p[3] - y1).toFixed(1);
        } return r; }, { OX, OY });
      console.log('Çizgiye en yakın mesafe (mm):', JSON.stringify(m));
      await pg.screenshot({ path: path.join(out, 'GOP_karton_dosya_onizleme.png'), clip: { x: 0, y: 0, width: W * 96 / 25.4, height: HH * 96 / 25.4 } });
    }
    await pg.pdf({ path: path.join(out, bicakli ? 'GOP_karton_dosya_baski.pdf' : 'GOP_karton_dosya_baski_bicaksiz.pdf'), width: W + 'mm', height: HH + 'mm', printBackground: true, preferCSSPageSize: true });
    await pg.close(); fs.unlinkSync(f);
  }
  await br.close();
})();
