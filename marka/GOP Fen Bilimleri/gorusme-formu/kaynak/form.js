// GOP Fen Bilimleri — görüşme formu, A4, vektör PDF. Beyaz zemin: ofis yazıcısında kenarsız baskı gerekmez.
// Çalıştırma: NODE_PATH=<playwright-core + @fontsource/urbanist> node kaynak/form.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';

const alan = (ad, w = 27) => `<div class="alan"><span style="width:${w}mm">${ad}</span><i></i></div>`;
const bos = '<div class="alan"><i></i></div>';
const kutu = t => `<span class="sec"><b></b>${t}</span>`;
const bolum = (ad, ic, cls = '') => `<section class="${cls}"><h2>${ad}</h2>${ic}</section>`;

const ayricalik = [
  'Haftalık ders saati ve programı', 'Birebir etüt ve soru çözümü', 'Deneme kulübü (60 adet)',
  'Koçluk ve düzenli takip', 'Sınıf düzenleri, akıllı tahtalar', 'Ara ve yıl sonu kampı',
  'Alanında uzman, tecrübeli öğretmenler', 'Yıl boyunca yapılan etkinlikler', 'Kurumsal yayınlar',
  'Kurum gezisi (sınıflar ve ofisler)', 'Kütüphane gezisi (seminer salonu, kantin, kütüphane)',
  'Bölgenin en eski kurumu, en tecrübeli ekibi (2016’dan beri)'
];

const html = `<!doctype html><html lang="tr"><meta charset="utf-8"><title>Görüşme Formu | Gaziosmanpaşa Fen Bilimleri Premium</title><style>
${[500, 600, 700, 800, 900].map(face).join('')}
@page{size:210mm 297mm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
html{background:#fff}
body{font-family:U;color:${K};width:210mm;height:297mm;padding:13mm 15mm 11mm;display:flex;flex-direction:column;justify-content:space-between;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{display:flex;justify-content:space-between;align-items:center;border-bottom:.7mm solid ${H};padding-bottom:5mm}
header img{width:76mm;display:block;margin:-2mm 0 -2mm -2mm}
h1{font-weight:900;font-size:8mm;line-height:1;text-align:right;letter-spacing:-.01em}
.tarih{display:flex;align-items:flex-end;justify-content:flex-end;gap:2mm;margin-top:5mm;font-weight:700;font-size:3.5mm;line-height:1}
.tarih i{width:38mm;border-bottom:.25mm solid #8d857c}
h2{background:${K};color:#fff;font-weight:800;font-size:3.7mm;line-height:1;letter-spacing:.05em;padding:2.1mm 3mm 2.1mm 4.2mm;border-left:1.6mm solid ${H}}
.iki{display:grid;grid-template-columns:1fr 1fr;column-gap:8mm}
.alan{height:9mm;display:flex;align-items:flex-end;gap:2mm}
.alan span{flex:none;font-weight:700;font-size:3.6mm;line-height:1;white-space:nowrap}
.alan i{flex:1;border-bottom:.25mm solid #8d857c}
.sec{display:inline-flex!important;align-items:center;gap:2mm;font-weight:600;font-size:3.6mm;line-height:1.15}
.sec b{flex:none;width:4mm;height:4mm;border:.35mm solid ${K};border-radius:.7mm;background:#fff}
.cins{gap:2mm}.cins .sec{margin-right:6mm;width:auto!important;font-weight:600}
.ulas{display:flex;flex-direction:column}
.ulas .sec{flex:1;border-bottom:.25mm solid #d9d1c6;gap:3mm;font-size:3.8mm;font-weight:700}
.ulas .sec b{width:5mm;height:5mm}
.ayr{background:${C}}
.ayr .liste{display:grid;grid-template-columns:auto auto;justify-content:space-between;grid-template-rows:repeat(6,auto);grid-auto-flow:column;row-gap:2.6mm;padding:4mm 5mm}
footer{border-top:.7mm solid ${H};padding-top:3mm;display:flex;justify-content:space-between;font-weight:700;font-size:3.1mm;line-height:1.2}
</style><body>
<header><img src="file://${encodeURI(path.join(R, 'girdi/GOP-FBP_G-yatay_renkli.svg'))}"><div><h1>GÖRÜŞME FORMU</h1><div class="tarih">Tarih<i></i></div></div></header>
${bolum('ÖĞRENCİ BİLGİLERİ', `<div class="iki"><div>${alan('Adı Soyadı')}<div class="alan cins"><span style="width:27mm">Cinsiyeti</span>${kutu('Kız')}${kutu('Erkek')}</div>${alan('Okulu')}${alan('Sınıfı - Alanı')}</div><div>${alan('Başarı Durumu', 32)}${alan('Dershane Geçmişi', 32)}${alan('Nerede Oturuyor', 32)}${bos}</div></div>`)}
<div class="iki">${['ANNE', 'BABA'].map(v => bolum(v + ' - VELİ BİLGİLERİ', alan('Adı Soyadı', 20) + alan('Mesleği', 20) + alan('Telefon', 20))).join('')}</div>
<div class="iki">${bolum('BİZE NASIL ULAŞTINIZ?', ['Arkadaş tavsiyesi', 'Sosyal medya', 'Arama ile geldim', 'Kendim görüşmek istedim'].map(kutu).join(''), 'ulas')}
${bolum('GÖRÜŞME BİLGİLERİ', alan('Görüşmeyi yapan', 31) + alan('Verilen fiyat', 31) + alan('Velinin beklentisi', 31) + bos + alan('Sonuç', 31) + bos)}</div>
${bolum('AYRICALIKLARIMIZ', `<div class="liste">${ayricalik.map(kutu).join('')}</div>`, 'ayr')}
<footer><span>Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5 Gaziosmanpaşa</span><span>0535 103 61 65</span><span>gopfenbilimleri.com</span><span>@gopfenbilimleripremium</span></footer>
</body></html>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  const tmp = path.join(R, '_tmp.html'); fs.writeFileSync(tmp, html);
  const pg = await br.newPage({ viewport: { width: 794, height: 1123 } });
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
  console.log('Bloklar arası boşluk (mm):', await pg.evaluate(() => { const e = [...document.body.children].map(x => x.getBoundingClientRect()); return e.slice(1).map((b, i) => +((b.top - e[i].bottom) / 96 * 25.4).toFixed(2)); }));
  await pg.pdf({ path: path.join(R, 'cikti/GOP_gorusme_formu_A4.pdf'), preferCSSPageSize: true, printBackground: true });
  await br.close(); fs.unlinkSync(tmp);
})();
