// GOP Fen Bilimleri — Maarif Deneme Kulübü A5 broşür ÖN yüzü (152x214 mm, 2 mm taşma).
// Instagram postunun (sosyal-medya-seri-1-aralik-2026, GOP_01) A5 uyarlaması: zemin girdi/maarif-zemin-a5.png,
// hap, maddeler, veli notu ve logo bandı vektör. Ölçüler postun 1080 px → 152 mm ölçeği (1 px = 0,1407 mm).
// Çıktı: cikti/_on.pdf (brosur.py arka yüzle birleştirir). Çalıştırma: NODE_PATH=<node_modules> node kaynak/on.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const G = 4.4;                       // bloklar arası eşit boşluk (mm)
const Y0 = 143.8;                    // "TOPLAM 40 DENEME" bandının altı (mm)
const BAND = 181;                    // logo bandının üstü (mm)
const y1 = Y0 + G, y2 = y1 + 7.0 + G, y3 = y2 + 7.9 + G;

const CSS = `${[600, 700, 800, 900].map(face).join('')}
@page{size:152mm 214mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}
#on{width:152mm;height:214mm;position:relative;overflow:hidden}
.row{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:1.97mm}
.chip{height:7.9mm;padding:0 2.8mm;border-radius:3.95mm;display:flex;align-items:center;gap:1.4mm;font-weight:800;font-size:3.66mm;letter-spacing:.02em;white-space:nowrap;background:${K};color:${C};box-shadow:0 .8mm 2.5mm rgba(31,27,24,.22)}
.chip b{width:1.97mm;height:1.97mm;border-radius:50%;flex:none;background:${H}}
`;
const ADRES = bg => `<div class="adres" style="display:flex;align-items:center;justify-content:center;gap:1.6mm;white-space:nowrap;color:${C};font-size:2.95mm;font-weight:600;letter-spacing:.02em${bg ? `;background:${bg};height:100%` : ''}"><b style="flex:none;width:2.5mm;height:2.5mm;border-radius:50%;border:.65mm solid ${H}"></b>Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5 · Gaziosmanpaşa / İstanbul<i style="flex:none;width:.45mm;height:3.4mm;background:${H};margin:0 1.4mm"></i><span style="font-weight:800">gopfenbilimleri.com</span></div>`;
const chip = t => `<div class="chip"><b></b>${t}</div>`;
const html = `<div id="on">
<img src="${F('girdi/maarif-zemin-a5.png')}" style="position:absolute;inset:0;width:152mm;height:214mm">
<div class="row" id="hap" style="top:${y1}mm"><div style="height:7mm;padding:0 4.2mm;border-radius:3.5mm;background:${H};color:${K};font-size:3.52mm;font-weight:900;letter-spacing:.08em;display:flex;align-items:center;box-shadow:0 .8mm 2.5mm rgba(31,27,24,.16)">HER HAFTA UYGULANACAKTIR</div></div>
<div class="row" id="madde" style="top:${y2}mm">${['Seçkin Yayınlar', 'Yeni nesil sorular', 'Analiz karnesi', 'Koçluk'].map(chip).join('')}</div>
<div class="row" id="not" style="top:${y3}mm;height:4.8mm;color:${K};font-size:3.8mm;font-weight:600;gap:1.7mm"><svg width="4.2mm" height="4.2mm" viewBox="0 0 24 24" fill="none" stroke="${K}" stroke-width="2.4" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><span><b style="font-weight:900">2028 LGS</b>’ye erkenden hazırlanmak isteyen veliler için</span></div>
<div id="bant" style="position:absolute;left:0;right:0;top:${BAND}mm;bottom:0;background:${K};padding:0 10mm 6.7mm">
 <div style="height:19mm;display:flex;align-items:center;justify-content:space-between">
 <img id="logo" src="${F('girdi/GOP-FBP_G-yatay_ters.svg')}" style="width:52mm;display:block">
 <div id="tel" style="text-align:right;color:${C}"><div style="font-weight:900;font-size:6.6mm;letter-spacing:.03em;line-height:1">0535 103 61 65</div>
  <div style="margin-top:1.7mm;font-weight:800;font-size:2.9mm;letter-spacing:.2em;display:flex;align-items:center;justify-content:flex-end;gap:1.7mm"><b style="width:2.8mm;height:2.8mm;border-radius:50%;border:.7mm solid ${H}"></b>GAZİOSMANPAŞA MEYDAN</div></div>
 </div>
 <div style="height:.3mm;background:${H};opacity:.55"></div>
 <div id="adres" style="height:7mm">${ADRES()}</div>
</div></div>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  const f = path.join(R, '_tmp.html'); fs.mkdirSync(path.join(R, 'cikti'), { recursive: true });
  fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}</style><body>${html}</body></html>`);
  const pg = await br.newPage({ viewport: { width: 575, height: 809 } });
  await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(600);
  const m = await pg.evaluate(() => { const mm = 96 / 25.4, P = document.getElementById('on').getBoundingClientRect(), r = {};
    for (const i of ['hap', 'madde', 'not', 'logo', 'tel', 'adres']) { const el = document.getElementById(i); const kids = i === 'madde' || i === 'hap' || i === 'not' ? [...el.children] : i === 'adres' ? [...el.firstElementChild.children] : [el];
      const L = Math.min(...kids.map(k => k.getBoundingClientRect().left)), Rr = Math.max(...kids.map(k => k.getBoundingClientRect().right)), b = el.getBoundingClientRect();
      r[i] = [(L - P.left) / mm, (b.top - P.top) / mm, (P.right - Rr) / mm, (P.bottom - b.bottom) / mm].map(v => +v.toFixed(1)); } return r; });
  console.log(JSON.stringify(m));
  await pg.pdf({ path: path.join(R, 'cikti/_on.pdf'), width: '152mm', height: '214mm', printBackground: true, preferCSSPageSize: true });
  // arka yüz için adres şeridi (152 x 8 mm, Premium Lig bandının koyu rengi)
  fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}@page{size:152mm 8mm}html,body{height:8mm}</style><body><div style="height:8mm;padding:0 10mm;background:rgb(33,26,22)"><div style="height:.3mm;background:${H};opacity:.55"></div><div style="height:7.7mm">${ADRES()}</div></div></body></html>`);
  await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
  await pg.pdf({ path: path.join(R, 'cikti/_adres.pdf'), width: '152mm', height: '8mm', printBackground: true, preferCSSPageSize: true });
  await br.close(); fs.unlinkSync(f);
})();
