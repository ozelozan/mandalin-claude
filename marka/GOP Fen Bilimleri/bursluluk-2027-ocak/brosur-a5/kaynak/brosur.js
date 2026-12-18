// GOP Fen Bilimleri — Tanışma ve Bursluluk Sınavı A5 broşür (ön + arka).
// Sayfa: A5 148x210 mm + her kenarda 2 mm taşma = 152x214 mm. Güvenli alan: kesimden 6 mm içeri (sayfa kenarından 8 mm).
// Çıktı: cikti/GOP_bursluluk_brosur_A5_baski.pdf (2 sayfa, vektör yazı) + önizleme PNG'leri (300 dpi).
// Çalıştırma: NODE_PATH=<playwright-core ve @fontsource/urbanist bulunan node_modules> node kaynak/brosur.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const QR = fs.readFileSync(path.join(R, 'girdi/karekod.svg'), 'utf8').replace('<svg ', '<svg width="100%" height="100%" ');
const S = 'girdi/sube/';

const CSS = `${[500, 600, 700, 800, 900].map(face).join('')}
@page{size:152mm 214mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:152mm;height:214mm;position:relative;overflow:hidden;page-break-after:always}
.pg:last-child{page-break-after:auto}
.ph{background-size:cover;background-position:center;border-radius:2.6mm}
`;

// ---------------- ÖN YÜZ ----------------
// ChatGPT görseli 1024x1536 → 152 mm genişlik = 228 mm yükseklik; üstten 8,9 mm kırpılır.
const arrow = (x1, y1, cx, cy, x2, y2) => { const a = Math.atan2(y2 - cy, x2 - cx), L = 2.6, W = 0.5; const q = g => [x2 - L * Math.cos(a + g), y2 - L * Math.sin(a + g)]; const [ax, ay] = q(W), [bx, by] = q(-W);
  return `<path d="M${x1} ${y1}Q${cx} ${cy} ${x2 - 0.9 * Math.cos(a)} ${y2 - 0.9 * Math.sin(a)}" fill="none" stroke="${H}" stroke-width=".62" stroke-linecap="round"/><path d="M${x2} ${y2}L${ax} ${ay}L${bx} ${by}Z" fill="${H}"/>`; };
const lab = (x, y, a, b) => `<div class="lab" style="position:absolute;left:${x}mm;top:${y}mm;font-weight:900;font-size:3.1mm;line-height:1.2;letter-spacing:.1em;color:${C};white-space:nowrap;text-shadow:0 .2mm 1.2mm #000,0 0 .6mm #000">${a}<br>${b}</div>`;
const on = `<div class="pg" id="on" style="background:#17120f">
<img src="${F('chatgpt/on-ham.png')}" style="position:absolute;left:0;top:-8.9mm;width:152mm;height:228mm">
<img id="logo" src="${F('girdi/GOP-FBP_G-yatay_ters.svg')}" style="position:absolute;left:36mm;top:9mm;width:80mm">
<svg style="position:absolute;inset:0" width="152mm" height="214mm" viewBox="0 0 152 214">${arrow(15, 49.5, 14, 56, 21.5, 61)}${arrow(27, 133.6, 35, 131, 40.5, 126)}</svg>
${lab(9, 40.5, 'BLUETOOTH', 'KULAKLIK')}${lab(9, 133.5, 'KARAOKE', 'MÜZİK SİSTEMİ')}
<div id="alt" style="position:absolute;left:8mm;right:8mm;top:183mm;bottom:8mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2.6mm;color:${C};text-align:center">
 <div style="display:flex;align-items:center;gap:4mm;white-space:nowrap">
  <div style="font-weight:900;font-size:7.4mm;letter-spacing:.04em">0535 103 61 65</div>
  <i style="width:.6mm;height:6.4mm;background:${H}"></i>
  <div style="font-weight:800;font-size:4.2mm;letter-spacing:.06em">gopfenbilimleri.com</div>
 </div>
 <div style="display:flex;align-items:center;gap:1.8mm;font-weight:700;font-size:3.2mm;letter-spacing:.03em;white-space:nowrap"><b style="width:2.6mm;height:2.6mm;border-radius:50%;border:.7mm solid ${H}"></b>Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5 · Gaziosmanpaşa Meydan / İstanbul</div>
</div>
</div>`;

// ---------------- ARKA YÜZ ----------------
const ic = {
  sinif: '<circle cx="9" cy="8" r="3"/><circle cx="16" cy="9" r="2.4"/><path d="M3.5 19c0-3.2 2.5-5.5 5.5-5.5s5.5 2.3 5.5 5.5M14.5 14.2c3 .1 5.5 1.9 5.5 4.8"/>',
  deneme: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  rehber: '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
  etut: '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
  kaynak: '<path d="M3 5h6a3 3 0 0 1 3 3v12a2.5 2.5 0 0 0-2.5-2.5H3zM21 5h-6a3 3 0 0 0-3 3v12a2.5 2.5 0 0 1 2.5-2.5H21z"/>',
  kutup: '<path d="M4 20V9l8-5 8 5v11M9 20v-6h6v6M2 20h20"/>',
};
const ok = (k, t, s) => `<div style="display:flex;align-items:center;gap:2.4mm"><div style="flex:none;width:8.4mm;height:8.4mm;border-radius:50%;background:${K};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="4.8mm" height="4.8mm" fill="none" stroke="${H}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${ic[k]}</svg></div><div style="line-height:1.15"><div style="font-weight:800;font-size:3.35mm;color:${K}">${t}</div><div style="font-weight:600;font-size:2.75mm;color:#5b5047">${s}</div></div></div>`;
const arka = `<div class="pg" id="arka" style="background:${C}">
<svg style="position:absolute;right:-26mm;top:-26mm;opacity:.07" width="96mm" height="96mm" viewBox="0 0 100 100" fill="none" stroke="${K}" stroke-width="6"><circle cx="50" cy="50" r="44"/><circle cx="50" cy="50" r="28"/><circle cx="50" cy="50" r="12" fill="${K}"/></svg>
<div id="ust" style="position:absolute;left:10mm;right:10mm;top:10mm;bottom:62.2mm;display:flex;flex-direction:column;justify-content:space-between">
 <img id="blogo" src="${F('girdi/GOP-FBP_G-yatay_renkli.svg')}" style="width:62mm;align-self:center">
 <div id="bas" style="text-align:center;color:${K}">
  <div style="font-weight:900;font-size:7.6mm;line-height:1.05;letter-spacing:-.01em">Hedefe giden yolda</div>
  <div style="display:inline-block;margin-top:1.6mm;background:${K};color:${C};font-weight:900;font-size:7.6mm;line-height:1;padding:1.5mm 3.4mm 1.9mm;transform:skew(-8deg)"><span style="display:inline-block;transform:skew(8deg)"><span style="color:${H}">premium</span> eğitim</span></div>
  <div style="margin:3.2mm auto 0;max-width:126mm;font-weight:600;font-size:3.3mm;line-height:1.42;color:#3d342d">Gaziosmanpaşa Meydan’daki kurs merkezimizde 5’ten 8. sınıfa kadar LGS odaklı programlar, düzenli denemeler ve birebir rehberlik sunuyoruz; tüm kaynaklar dahil.</div>
 </div>
 <div id="kolaj" style="display:grid;grid-template-columns:79mm 1fr;grid-template-rows:24.7mm 24.7mm;gap:2.6mm;height:52mm">
  <div class="ph" style="grid-row:1/3;background-image:url('${F(S + 'PHOTO-2026-12-17-13-15-24 2.jpg')}');background-size:128% auto;background-position:22% 44%;position:relative">
   <div style="position:absolute;left:2.4mm;bottom:2.4mm;background:${H};color:${K};font-weight:900;font-size:2.7mm;letter-spacing:.1em;padding:1.1mm 2.2mm;border-radius:1.4mm">GAZİOSMANPAŞA MEYDAN</div></div>
  <div class="ph" style="background-image:url('${F(S + 'PHOTO-2026-12-17-13-14-46.jpg')}');background-position:50% 52%"></div>
  <div class="ph" style="background-image:url('${F(S + 'PHOTO-2026-12-17-13-14-47.jpg')}');background-position:50% 45%"></div>
 </div>
 <div id="maddeler" style="display:grid;grid-template-columns:repeat(3,1fr);row-gap:3.4mm;column-gap:3mm">
  ${ok('sinif', 'Küçük sınıflar', 'Her öğrenciye yakın takip')}
  ${ok('deneme', 'Deneme ve analiz', 'Konu bazlı eksik analizi')}
  ${ok('rehber', 'Rehberlik, koçluk', 'Kişiye özel çalışma planı')}
  ${ok('etut', 'Etüt, soru çözümü', 'Birebir soru saatleri')}
  ${ok('kaynak', 'Kaynaklar dahil', 'Ekstra masraf yok')}
  ${ok('kutup', 'Kütüphane', 've konferans salonu')}
 </div>
</div>
<div id="panel" style="position:absolute;left:0;right:0;bottom:0;height:55mm;background:${K};border-top:1.2mm solid ${H}">
 <div id="pic" style="position:absolute;left:10mm;right:10mm;top:6mm;bottom:8mm;display:flex;align-items:center;gap:6mm">
  <div id="qr" style="flex:none;width:34mm;height:34mm;background:#fff;border-radius:2.4mm;padding:2.6mm">${QR}</div>
  <div style="flex:1;color:${C};display:flex;flex-direction:column;gap:2mm">
   <div style="font-weight:900;font-size:3mm;letter-spacing:.16em;color:${H}">ONLINE BAŞVURU</div>
   <div style="font-weight:900;font-size:5.2mm;line-height:1.1">Karekodu okut,<br>sınava hemen başvur!</div>
   <div style="font-weight:600;font-size:2.9mm;line-height:1.35;opacity:.92">16-17 Ocak 2027 · Sınav ücretsizdir<br>Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5<br>Gaziosmanpaşa / İstanbul</div>
   <div style="display:flex;align-items:center;gap:3mm;white-space:nowrap"><span style="font-weight:900;font-size:5.4mm;letter-spacing:.03em">0535 103 61 65</span><span style="font-weight:800;font-size:3mm;color:${H}">gopfenbilimleri.com</span></div>
  </div>
 </div>
</div>
</div>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  const out = path.join(R, 'cikti'); fs.mkdirSync(out, { recursive: true });
  const f = path.join(R, '_tmp.html');
  fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}</style><body>${on}${arka}</body></html>`);
  const pg = await br.newPage({ viewport: { width: 575, height: 809 }, deviceScaleFactor: 3.125 });
  await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
  // ölçüm: sayfa kenarından mm cinsinden (taşma dahil); güvenli sınır 8 mm
  const m = await pg.evaluate(() => { const mm = 96 / 25.4; const r = {};
    for (const p of ['on', 'arka']) { const P = document.getElementById(p).getBoundingClientRect();
      const ids = p === 'on' ? ['logo', 'alt'] : ['blogo', 'bas', 'kolaj', 'maddeler', 'qr', 'pic'];
      r[p] = Object.fromEntries(ids.map(i => { const b = document.getElementById(i).getBoundingClientRect(); return [i, [(b.left - P.left) / mm, (b.top - P.top) / mm, (P.right - b.right) / mm, (P.bottom - b.bottom) / mm].map(v => +v.toFixed(1))]; }));
      r[p].yazilar = (() => { let mn = 99, en = ""; for (const e of document.getElementById(p).querySelectorAll('div,span')) { if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue; const b = e.getBoundingClientRect(); const v = Math.min((b.left - P.left) / mm, (P.right - b.right) / mm, (b.top - P.top) / mm, (P.bottom - b.bottom) / mm); if (v < mn) { mn = v; en = e.textContent.trim().slice(0, 30); } } return [+mn.toFixed(1), en]; })();
    } return r; });
  console.log(JSON.stringify(m));
  for (const p of ['on', 'arka']) await (await pg.$('#' + p)).screenshot({ path: path.join(out, `GOP_bursluluk_brosur_A5_${p}_onizleme.png`) });
  await pg.pdf({ path: path.join(out, 'GOP_bursluluk_brosur_A5_baski.pdf'), width: '152mm', height: '214mm', printBackground: true, preferCSSPageSize: true });
  await br.close(); fs.unlinkSync(f);
})();
