// GOP Fen Bilimleri bursluluk — 160x90 cm branda + 70x90 cm karekodlu afiş (gerçek ölçü PDF, yazılar vektör).
// Branda: 160x90 cm net, yazılar kenardan en az 7 cm içeride. Afiş: 70x90 cm + her kenarda 2 mm taşma (70,4x90,4).
// Çalıştırma: NODE_PATH=<playwright-core + @fontsource/urbanist> node kaynak/build.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const QR = fs.readFileSync(path.join(R, 'girdi/karekod-afis.svg'), 'utf8').replace(/<svg [^>]*?width="(\d+)" height="(\d+)"/, (m, a, b) => m.includes('viewBox') ? m : m + ` viewBox="0 0 ${a} ${b}"`).replace(/ width="\d+" height="\d+"/, ' width="100%" height="100%"');
const css = (w, h) => `${[700, 800, 900].map(face).join('')}
@page{size:${w + .2}cm ${h + .2}cm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;-webkit-print-color-adjust:exact;print-color-adjust:exact;color:${C}}
#pg{width:${w + .2}cm;height:${h + .2}cm;position:relative;overflow:hidden;background:#140B09}
#bg{position:absolute;left:0;top:0;width:${w}cm;height:${h}cm}
.t{font-weight:900;white-space:nowrap;line-height:.72}  /* .72 = Urbanist büyük harf yüksekliği: kutu = harf */
.kut{background:${H};color:${K};display:flex;align-items:center;justify-content:center}
.band{position:absolute;left:0;right:0;bottom:0;background:${H};color:${K}}`;
const takvim = s => `<svg width="${s}cm" height="${s}cm" viewBox="0 0 24 24" fill="none" stroke="${H}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><rect x="2" y="4" width="20" height="18" rx="3"/><path d="M7 1.5v5M17 1.5v5M2 9.5h20"/><path d="M7 14h.01M12 14h.01M17 14h.01M7 18h.01M12 18h.01M17 18h.01" stroke-width="2.6"/></svg>`;
const hediye = s => `<svg width="${s}cm" height="${s}cm" viewBox="0 0 24 24" fill="none" stroke="${H}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><rect x="2" y="7.5" width="20" height="4.5" rx="1"/><path d="M4 12v9.5h16V12M12 7.5v14M12 7.5C10 2 5 1.5 5 4.8c0 2 3 2.7 7 2.7zM12 7.5C14 2 19 1.5 19 4.8c0 2-3 2.7-7 2.7z"/></svg>`;
const pin = s => `<svg width="${s}cm" height="${s}cm" viewBox="0 0 24 24" style="flex:none"><path d="M12 1.5a8 8 0 0 0-8 8c0 5.6 8 13 8 13s8-7.4 8-13a8 8 0 0 0-8-8z" fill="${K}"/><circle cx="12" cy="9.5" r="3.1" fill="${H}"/></svg>`;
const tel = s => `<svg width="${s}cm" height="${s}cm" viewBox="0 0 24 24" style="flex:none"><path fill="${K}" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>`;
// data-w: yazı bu genişliğe (cm) tam oturacak şekilde ölçeklenir
const fit = (w, txt, st = '') => `<div class="t" data-w="${w}" style="${st}">${txt}</div>`;
const cizgi = (W, k) => `<div class="b" style="display:flex;align-items:center;gap:${W * .025}cm"><i style="flex:1;height:${W * .006}cm;background:${H}"></i>${fit(W * k, '5, 6, 7. SINIFLARA ÖZEL')}<i style="flex:1;height:${W * .006}cm;background:${H}"></i></div>`;
const kol = (x, y, W, h, ic) => `<div class="blok" style="position:absolute;left:${x}cm;top:${y}cm;width:${W}cm;height:${h}cm;display:flex;flex-direction:column;justify-content:space-between">${ic}</div>`;
const iletisim = (o) => `<div class="band" style="height:${o.h}cm"><div id="ilet" style="position:absolute;left:${o.x}cm;right:${o.x + .2}cm;top:0;bottom:${o.alt + .2}cm;display:flex;align-items:center;justify-content:space-between">
<div style="display:flex;align-items:center;gap:${o.g}cm">${pin(o.i)}${fit(o.w1, 'GAZİOSMANPAŞA<br>MEYDAN', 'line-height:1.02')}</div><i style="width:${o.i * .05}cm;height:${o.i * 1.25}cm;background:${K}"></i><div style="display:flex;align-items:center;gap:${o.g}cm">${tel(o.i)}${fit(o.w2, '0535 103 61 65')}</div></div></div>`;
const LOGO = (w) => `<img class="b" id="logo" src="${F('girdi/GOP-FBP_G-yatay_ters.svg')}" style="width:${w}cm;margin:${-w * .0275}cm auto;display:block">`;

const W1 = 73, W2 = 31.5;
const J = {
  branda: { w: 160, h: 90, cut: 0, html: `<img id="bg" src="${F('girdi/zemin-branda.jpg')}">
${kol(79, 7, W1, 58.8, `${LOGO(38)}${cizgi(W1, .6)}
<div class="b" style="margin-bottom:.9cm">${fit(W1, 'TANIŞMA VE')}</div>
<div class="b kut" style="padding:1.9cm 0">${fit(W1 * .94, 'BURSLULUK SINAVI')}</div>
<div class="b" style="display:flex;align-items:center;justify-content:space-between">${takvim(8.4)}${fit(W1 - 11.4, `16-17 <span style="color:${H}">OCAK</span> 2027`)}</div>
<div class="b" style="display:flex;align-items:center;justify-content:space-between">${hediye(8.4)}<div style="display:flex;flex-direction:column;gap:1.7cm">${fit(W1 - 11.4, 'SINAVA KATILAN HERKESE HEDİYE', `color:${H}`)}${fit(W1 - 11.4, 'BLUETOOTH KULAKLIK veya KARAOKE MÜZİK SİSTEMİ', `font-weight:800`)}</div></div>`)}
${iletisim({ h: 21, x: 8, alt: 2.4, i: 9.5, g: 1.6, w1: 48, w2: 66 })}` },
  afis: { w: 70.4, h: 90.4, cut: .2, html: `<img id="bg" src="${F('girdi/zemin-afis.jpg')}">
<div style="position:absolute;left:0;width:70.4cm;top:4.6cm">${LOGO(39)}</div>
${kol(34, 19.4, W2, 35.4, `${cizgi(W2, .76)}
<div class="b" style="margin-bottom:.5cm">${fit(W2, 'TANIŞMA VE')}</div>
<div class="b kut" style="padding:1.1cm 0">${fit(W2 * .93, 'BURSLULUK')}</div>
<div class="b" style="display:flex;align-items:center;justify-content:space-between">${fit(W2 * .44, 'SINAVI')}<div style="display:flex;align-items:center;gap:.8cm">${takvim(4.6)}<div>${fit(W2 * .33, '16-17')}${fit(W2 * .33, 'OCAK', `color:${H};margin-top:1cm`)}</div></div></div>
<div class="b" style="border:.22cm solid ${H};border-radius:1.1cm;padding:1.2cm 1cm;display:flex;align-items:center;justify-content:space-between">${hediye(5.6)}<div style="display:flex;flex-direction:column;gap:.85cm">${fit(22, 'SINAVA KATILAN HERKESE', `color:${H}`)}${fit(22, 'BLUETOOTH KULAKLIK veya', 'font-weight:800')}${fit(22, 'KARAOKE MÜZİK SİSTEMİ HEDİYE', 'font-weight:800')}</div></div>`)}
<div id="qrs" style="position:absolute;left:5.2cm;width:60cm;top:59.4cm;height:14.4cm;display:flex;align-items:center;justify-content:space-between"><div id="qr" style="flex:none;width:14.4cm;height:14.4cm;background:#fff;border-radius:1cm;padding:1.4cm">${QR}</div>
<div style="display:flex;flex-direction:column;gap:1.9cm">${fit(43, 'SINAVA HEMEN BAŞVUR', `color:${H}`)}${fit(43, 'Karekodu telefonunla okut,<br>online formu doldur.', `font-weight:800;line-height:1.15`)}</div></div>
${iletisim({ h: 13.2, x: 5.2, alt: .8, i: 4.6, g: .7, w1: 20, w2: 26.4 })}` },
};

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  await Promise.all(Object.entries(J).map(async ([k, j]) => {
    const f = path.join(R, `_tmp-${k}.html`);
    fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${css(j.w, j.h)}</style><body><div id="pg">${j.html}</div></body></html>`);
    const pg = await br.newPage({ viewport: { width: 1000, height: 1000 } });
    await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready);
    const m = await pg.evaluate(({ cut }) => { const cm = 96 / 2.54; const out = { font: {} };
      for (const e of document.querySelectorAll('[data-w]')) { e.style.width = 'max-content'; e.style.fontSize = '100px'; const w = e.getBoundingClientRect().width; const s = 100 * e.dataset.w * cm / w; e.style.fontSize = s + 'px'; out.font[e.textContent.slice(0, 22)] = +(s / cm).toFixed(1); }
      const P = document.getElementById('pg').getBoundingClientRect(); let mn = 1e9, who;
      for (const e of [...document.querySelectorAll('[data-w]'), ...document.querySelectorAll('#qr,#logo')]) { const b = e.getBoundingClientRect(); const v = Math.min(b.left - P.left, P.right - b.right, b.top - P.top, P.bottom - b.bottom) / cm - cut; if (v < mn) { mn = v; who = e.textContent.slice(0, 20) || e.id; } }
      out.enYakinYazi = [+mn.toFixed(1), who];
      const bs = [...document.querySelectorAll('.blok .b')].map(e => e.getBoundingClientRect()); out.bosluk = bs.slice(1).map((b, i) => +((b.top - bs[i].bottom) / cm).toFixed(1)); return out; }, { cut: j.cut });
    console.log(k, JSON.stringify(m));
    await pg.pdf({ path: path.join(R, `cikti/_${k}.pdf`), width: j.w + .2 + 'cm', height: j.h + .2 + 'cm', printBackground: true, preferCSSPageSize: true });
    await pg.close(); fs.unlinkSync(f);
  }));
  await br.close();
})();
