// YDS Academy Gaziosmanpaşa — Bursluluk Sınavı A5 broşür (ön + arka).
// GOP Fen Bilimleri broşürünün (marka/GOP Fen Bilimleri/bursluluk-2027-ocak/brosur-a5) aynı düzeni; YDS sarı-siyah renkleri.
// Sayfa: A5 148x210 mm + her kenarda 2 mm taşma = 152x214 mm. Güvenli alan: kesimden 6 mm içeri (sayfa kenarından 8 mm).
// Ön yüz görseli önce kaynak/on_a5.py ile girdi/on-a5.png olarak hazırlanır.
// Çalıştırma: NODE_PATH=<playwright-core ve @fontsource/urbanist bulunan node_modules> node kaynak/brosur.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#141414', Y = '#FFCD00', Z = '#FFFFFF';
const QR = fs.readFileSync(path.join(R, 'girdi/karekod.svg'), 'utf8').replace(/<\?xml[^>]*>/, '').replace('width="1024" height="1024"', 'width="100%" height="100%"');
const P = 'yds-a5';

const CSS = `${[500, 600, 700, 800, 900].map(face).join('')}
@page{size:152mm 214mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:152mm;height:214mm;position:relative;overflow:hidden;page-break-after:always}
.pg:last-child{page-break-after:auto}
.ph{background-size:cover;background-position:center;border-radius:2.6mm}
`;

// ---------------- ÖN YÜZ ----------------
const on = `<div class="pg" id="on"><img src="${F('girdi/on-a5.png')}" style="position:absolute;inset:0;width:152mm;height:214mm"></div>`;

// ---------------- ARKA YÜZ ----------------
const ic = {
  yks: '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/>',
  yds: '<path d="M4 4h12l4 4v12H4z"/><path d="M8 12h8M8 16h5"/>',
  genel: '<path d="M4 5h16v10H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
  kids: '<circle cx="12" cy="8" r="3.4"/><path d="M5 20c0-3.9 3.1-6.5 7-6.5s7 2.6 7 6.5"/>',
  yurt: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/>',
  cam: '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.4 2.4 4.6-4.8"/>',
};
const ok = (k, t, s) => `<div style="display:flex;align-items:center;gap:2.4mm"><div style="flex:none;width:8.4mm;height:8.4mm;border-radius:50%;background:${K};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="4.8mm" height="4.8mm" fill="none" stroke="${Y}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${ic[k]}</svg></div><div style="line-height:1.15"><div style="font-weight:800;font-size:3.35mm;color:${K}">${t}</div><div style="font-weight:600;font-size:2.75mm;color:#55524a">${s}</div></div></div>`;
const arka = `<div class="pg" id="arka" style="background:${Z}">
<svg style="position:absolute;right:-30mm;top:-30mm" width="100mm" height="100mm" viewBox="0 0 100 100"><path d="M50 0L100 50L50 100L0 50Z" fill="${Y}" opacity=".16"/></svg>
<svg style="position:absolute;left:-18mm;top:62mm" width="44mm" height="44mm" viewBox="0 0 100 100"><path d="M50 0L100 50L50 100L0 50Z" fill="${Y}" opacity=".12"/></svg>
<div id="ust" style="position:absolute;left:10mm;right:10mm;top:10mm;bottom:62.2mm;display:flex;flex-direction:column;justify-content:space-between">
 <img id="blogo" src="${F('girdi/yds-logo.svg')}" style="width:60mm;align-self:center">
 <div id="bas" style="text-align:center;color:${K}">
  <div style="font-weight:900;font-size:7.6mm;line-height:1.05;letter-spacing:-.01em">Dünyaya açılan yolda</div>
  <div style="display:inline-block;margin-top:1.6mm;background:${K};color:${Z};font-weight:900;font-size:7.6mm;line-height:1;padding:1.5mm 3.4mm 1.9mm;transform:skew(-8deg)"><span style="display:inline-block;transform:skew(8deg)"><span style="color:${Y}">güçlü</span> İngilizce</span></div>
  <div style="margin:3.2mm auto 0;max-width:126mm;font-weight:600;font-size:3.3mm;line-height:1.42;color:#3a3833">Gaziosmanpaşa Meydan’daki kurs merkezimizde YKS Dil, YDS / YÖKDİL, Genel İngilizce ve Kids programlarıyla her seviyeye uygun dil eğitimi sunuyoruz.</div>
 </div>
 <div id="kolaj" style="display:grid;grid-template-columns:79mm 1fr;grid-template-rows:24.7mm 24.7mm;gap:2.6mm;height:52mm">
  <div class="ph" style="grid-row:1/3;background-image:url('${F('girdi/bina.jpg')}');background-size:229.1% auto;background-position:43.4% 43.8%;position:relative">
   <div style="position:absolute;left:2.4mm;top:2.4mm;background:${Y};color:${K};font-weight:900;font-size:2.7mm;letter-spacing:.1em;padding:1.1mm 2.2mm;border-radius:1.4mm">GAZİOSMANPAŞA MEYDAN</div></div>
  <div class="ph" style="background-image:url('${F('girdi/danisma.jpg')}');background-position:50% 52%"></div>
  <div class="ph" style="background-image:url('${F('girdi/ataturk-kosesi.jpg')}');background-position:50% 45%"></div>
 </div>
 <div id="maddeler" style="display:grid;grid-template-columns:repeat(3,1fr);row-gap:3.4mm;column-gap:3mm">
  ${ok('yks', 'YKS Dil', '11-12. sınıf YDT hazırlık')}
  ${ok('yds', 'YDS / YÖKDİL', 'Akademik sınavlar')}
  ${ok('genel', 'Genel İngilizce', 'Seviyene uygun gruplar')}
  ${ok('kids', 'Kids', 'İlköğretimde İngilizce')}
  ${ok('yurt', 'Yurt dışı eğitim', 'Danışmanlık desteği')}
  ${ok('cam', 'Cambridge English', 'Yetkili sınav merkezi')}
 </div>
</div>
<div id="panel" style="position:absolute;left:0;right:0;bottom:0;height:55mm;background:${K};border-top:1.2mm solid ${Y}">
 <div id="pic" style="position:absolute;left:10mm;right:10mm;top:6mm;bottom:8mm;display:flex;align-items:center;gap:6mm">
  <div id="qr" style="flex:none;width:34mm;height:34mm;background:#fff;border-radius:2.4mm;padding:2.6mm">${QR}</div>
  <div style="flex:1;color:${Z};display:flex;flex-direction:column;gap:2mm">
   <div style="font-weight:900;font-size:3mm;letter-spacing:.16em;color:${Y}">ONLINE BAŞVURU</div>
   <div style="font-weight:900;font-size:5.2mm;line-height:1.1">Karekodu okut,<br>sınava hemen başvur!</div>
   <div style="font-weight:600;font-size:2.9mm;line-height:1.35;opacity:.92">16-17 Ocak 2027 · 11. sınıf dil öğrencilerine özel<br>Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5<br>Gaziosmanpaşa Meydan / İstanbul</div>
   <div style="display:flex;align-items:center;gap:3mm;white-space:nowrap"><span style="font-weight:900;font-size:5.4mm;letter-spacing:.03em">0 (535) 103 61 65</span><span style="font-weight:800;font-size:3mm;color:${Y}">%100’e varan burs</span></div>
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
  // ölçüm: sayfa kenarından mm (taşma dahil); güvenli sınır 8 mm
  const m = await pg.evaluate(() => { const mm = 96 / 25.4; const P = document.getElementById('arka').getBoundingClientRect(); const r = {};
    for (const i of ['blogo', 'bas', 'kolaj', 'maddeler', 'qr', 'pic']) { const b = document.getElementById(i).getBoundingClientRect(); r[i] = [(b.left - P.left) / mm, (b.top - P.top) / mm, (P.right - b.right) / mm, (P.bottom - b.bottom) / mm].map(v => +v.toFixed(1)); }
    let mn = 99, en = ''; for (const e of document.getElementById('arka').querySelectorAll('div,span')) { if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue; const b = e.getBoundingClientRect(); const v = Math.min((b.left - P.left) / mm, (P.right - b.right) / mm, (b.top - P.top) / mm, (P.bottom - b.bottom) / mm); if (v < mn) { mn = v; en = e.textContent.trim().slice(0, 30); } }
    r.yazilar = [+mn.toFixed(1), en]; return r; });
  console.log(JSON.stringify(m));
  for (const p of ['on', 'arka']) await (await pg.$('#' + p)).screenshot({ path: path.join(out, `YDS_bursluluk_brosur_A5_${p}_onizleme.png`) });
  await pg.pdf({ path: path.join(out, 'YDS_bursluluk_brosur_A5_baski.pdf'), width: '152mm', height: '214mm', printBackground: true, preferCSSPageSize: true });
  await br.close(); fs.unlinkSync(f);
})();
