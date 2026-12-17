// GOP Fen Bilimleri Premium — sosyal medya seri 1 (Aralık 2026)
// 4 post, 1080x1350. Renk sırası: krem → kömür → hardal → krem (sonra bursluluk: kömür).
// Çalıştırma: NODE_PATH=<playwright-core + @fontsource/urbanist kurulu node_modules> node build.js [isim-parçası]
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');

const OUT = path.resolve(__dirname, '..');
const LOGO = 'file://' + encodeURI(path.join(__dirname, 'GOP-FBP_G-yatay_ters.svg')); // orijinal logo dosyası (v4, ters)
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF', C2 = '#E9DDC8';

const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const CSS = [500, 600, 700, 800, 900].map(face).join('') + `
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;width:1080px;height:1350px;overflow:hidden;position:relative}
.abs{position:absolute}
.main{position:absolute;left:0;right:0;top:0;height:1190px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.kick{display:flex;align-items:center;gap:22px;font-weight:800;font-size:30px;letter-spacing:.22em}
.kick i{display:block;width:60px;height:5px}
.band{position:relative;isolation:isolate;padding:12px 70px;font-weight:900;letter-spacing:.12em;white-space:nowrap}
.band:before{content:"";position:absolute;inset:0;transform:skewX(-14deg);z-index:-1;background:var(--bg)}
.foot{position:absolute;left:0;right:0;bottom:0;height:160px;background:${K};display:flex;align-items:center;justify-content:space-between;padding:0 72px 0 58px}
.foot .r{text-align:right;color:${C}}
.foot .tel{font-weight:900;font-size:50px;letter-spacing:.03em;line-height:1}
.foot .yer{margin-top:12px;font-weight:800;font-size:22px;letter-spacing:.2em;display:flex;align-items:center;justify-content:flex-end;gap:12px}
.foot .yer b{width:20px;height:20px;border-radius:50%;border:5px solid ${H}}
`;

// Alt bant: Ozan'ın Premium Lig postundaki düzen (logo sol, telefon + konum sağ)
const foot = rule => `<div class="foot" ${rule ? `style="border-top:6px solid ${H};height:166px"` : ''}>
<img src="${LOGO}" style="width:430px;display:block">
<div class="r"><div class="tel">0535 103 61 65</div><div class="yer"><b></b>GAZİOSMANPAŞA MEYDAN</div></div></div>`;

const band = (txt, bg, col, fs) => `<div class="band" style="--bg:${bg};color:${col};font-size:${fs}px">${txt}</div>`;

// hedef halkaları (logonun "Hedefin Merkezi" fikri)
const rings = (x, y, r, col, op, sw = 26) => `<svg class="abs" style="left:${x - r}px;top:${y - r}px;opacity:${op}" width="${2 * r}" height="${2 * r}">${[1, .72, .44].map(k => `<circle cx="${r}" cy="${r}" r="${r * k - sw / 2}" fill="none" stroke="${col}" stroke-width="${sw}"/>`).join('')}<circle cx="${r}" cy="${r}" r="${r * .16}" fill="${col}"/></svg>`;

// Premium Lig postundaki ışın motifi (alt köşelerden)
const rays = cols => `<svg class="abs" style="left:0;top:0" width="1080" height="1350" viewBox="0 0 1080 1350">
<path d="M-40 960 L560 1350 L-40 1350Z" fill="${cols[0]}"/><path d="M-40 1060 L470 1350 L-40 1350Z" fill="${cols[1]}"/>
<path d="M1120 960 L520 1350 L1120 1350Z" fill="${cols[0]}"/><path d="M1120 1060 L610 1350 L1120 1350Z" fill="${cols[1]}"/></svg>`;

// çizgi ikonlar
const ic = {
  target: c => `<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="${c}" stroke-width="4"><circle cx="24" cy="24" r="19"/><circle cx="24" cy="24" r="11"/><circle cx="24" cy="24" r="3.5" fill="${c}"/></svg>`,
  cal: c => `<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="${c}" stroke-width="4" stroke-linejoin="round"><rect x="6" y="10" width="36" height="32" rx="4"/><path d="M6 19h36M15 5v9M33 5v9"/><path d="M14 27h5M22 27h5M30 27h5M14 34h5M22 34h5" stroke-linecap="round"/></svg>`,
  chart: c => `<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="${c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 42h36"/><path d="M12 34V24M22 34V16M32 34V20"/><path d="M10 16l10-8 10 6 10-8"/></svg>`,
  user: c => `<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="${c}" stroke-width="4" stroke-linecap="round"><circle cx="24" cy="15" r="8"/><path d="M8 42c2-9 8-13 16-13s14 4 16 13"/></svg>`,
  book: c => `<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="${c}" stroke-width="4" stroke-linejoin="round"><path d="M24 12c-5-4-12-5-18-4v30c6-1 13 0 18 4 5-4 12-5 18-4V8c-6-1-13 0-18 4z"/><path d="M24 12v30"/></svg>`,
  check: c => `<svg width="40" height="40" viewBox="0 0 48 48" style="flex:none"><circle cx="24" cy="24" r="22" fill="${c}"/><path d="M14 25l7 7 13-15" fill="none" stroke="${K}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
};

const posts = {};

// ───────── 1) MAARİF DENEME KULÜBÜ — KREM ─────────
posts['01_maarif-deneme-kulubu_krem'] = `<body style="background:${C}">
${rings(1000, 150, 230, H, .16)}${rings(70, 1040, 170, K, .06, 20)}
<div class="main" style="gap:58px">
 <div class="kick" style="color:${K}"><i style="background:${H}"></i>YENİ MÜFREDATA UYGUN<i style="background:${H}"></i></div>
 <div style="display:flex;flex-direction:column;align-items:center;gap:22px">
  <div style="font-weight:900;font-size:240px;line-height:.86;letter-spacing:-.01em;color:${K}">MAARİF</div>
  ${band('DENEME KULÜBÜ', K, C, 74)}
 </div>
 <div style="display:flex;align-items:center;gap:26px">
  ${['5', '6', '7'].map(n => `<div style="width:172px;height:172px;border-radius:50%;background:${H};display:flex;flex-direction:column;align-items:center;justify-content:center;color:${K}"><div style="font-weight:900;font-size:90px;line-height:.9">${n}.</div><div style="font-weight:800;font-size:23px;letter-spacing:.2em;margin-top:4px">SINIF</div></div>`).join('')}
 </div>
 <div style="display:grid;grid-template-columns:450px 450px;gap:18px">
  ${[['book', 'Maarif Modeli’ne uygun', 'yeni nesil sorular'], ['cal', 'Düzenli', 'deneme takvimi'], ['chart', 'Detaylı', 'analiz karnesi'], ['user', 'Koçluk ve', 'rehberlik desteği']].map(([i, a, b]) => `<div style="display:flex;align-items:center;gap:18px;background:${C2};border-left:8px solid ${H};padding:22px 24px;color:${K}">${ic[i](K)}<div style="font-size:30px;line-height:1.15"><div style="font-weight:800">${a}</div><div style="font-weight:500">${b}</div></div></div>`).join('')}
 </div>
</div>${foot()}</body>`;

// ───────── 2) 5, 6, 7. SINIF KAYITLARIMIZ BAŞLADI — KÖMÜR ─────────
posts['02_5-6-7-sinif-kayit_komur'] = `<body style="background:${K}">
${rings(1010, 1060, 300, H, .10, 30)}${rings(40, 120, 150, C, .05, 18)}
<div class="main" style="gap:58px">
 <div class="kick" style="color:${H}"><i style="background:${H}"></i>OKULA DESTEK · SINAVA HAZIRLIK<i style="background:${H}"></i></div>
 <div style="display:flex;align-items:flex-end;gap:28px;color:${C}">
  <div style="font-weight:900;font-size:272px;line-height:.78;letter-spacing:-.02em;color:${H}">5, 6, 7.</div>
  <div style="font-weight:900;font-size:84px;line-height:.9;letter-spacing:.02em;padding-bottom:4px">SINIF</div>
 </div>
 ${band('KAYITLARIMIZ BAŞLADI', H, K, 62)}
 <div style="display:flex;flex-direction:column;gap:26px;color:${C}">
  ${['Türkiye Yüzyılı Maarif Modeli’ne uygun program', 'Okul sınavlarına düzenli hazırlık', 'Eksik konuları şimdiden tamamlama', 'Kişisel koçluk ve çalışma planı'].map(t => `<div style="display:flex;align-items:center;gap:22px;font-weight:700;font-size:35px">${ic.check(H)}${t}</div>`).join('')}
 </div>
 <div style="border:3px solid ${H};border-radius:60px;padding:16px 48px;font-weight:800;font-size:29px;letter-spacing:.18em;color:${H}">KONTENJANLAR SINIRLI</div>
</div>${foot(true)}</body>`;

// ───────── 3) 1,5 YILLIK KURS KAYITLARIMIZ BAŞLADI — HARDAL ─────────
posts['03_1-5-yillik-kurs_hardal'] = `<body style="background:${H}">
${rays([K, '#3A332C'])}${rings(980, 170, 220, K, .08, 26)}
<div class="main" style="gap:54px;padding-bottom:110px">
 <div style="background:${K};color:${C};font-weight:800;font-size:28px;letter-spacing:.24em;padding:14px 36px;border-radius:50px;display:flex;align-items:center;gap:14px"><b style="width:20px;height:20px;border-radius:50%;border:5px solid ${H}"></b>HEDEF 2028 LGS</div>
 <div style="display:flex;align-items:center;gap:30px;color:${K}">
  <div style="font-weight:900;font-size:350px;line-height:.76;letter-spacing:-.03em">1,5</div>
  <div style="font-weight:900;font-size:126px;line-height:.86;letter-spacing:-.005em">YILLIK<br>KURS</div>
 </div>
 ${band('KAYITLARIMIZ BAŞLADI', K, C, 62)}
 <div style="position:relative;width:900px;height:190px;color:${K}">
  <div class="abs" style="left:150px;right:150px;top:34px;height:6px;background:${K}"></div>
  ${[[150, '7. SINIF', 'Okula destek,', 'eksik tamamlama'], [450, '8. SINIF', 'Yoğun LGS', 'hazırlığı'], [750, 'LGS 2028', 'Hedefe', 'birlikte']].map(([x, t, a, b], i) => `<div class="abs" style="left:${x - 150}px;width:300px;top:0;text-align:center">
   <div style="margin:0 auto;width:74px;height:74px;border-radius:50%;background:${i == 2 ? K : C};border:6px solid ${K};display:flex;align-items:center;justify-content:center">${i == 2 ? `<b style="width:24px;height:24px;border-radius:50%;background:${H}"></b>` : ''}</div>
   <div style="margin-top:14px;font-weight:900;font-size:36px;letter-spacing:.06em">${t}</div>
   <div style="margin-top:4px;font-weight:600;font-size:27px;line-height:1.2">${a}<br>${b}</div></div>`).join('')}
 </div>
</div>${foot()}</body>`;

// ───────── 4) 2028 LGS KAYITLARIMIZ DEVAM EDİYOR — KREM ─────────
posts['04_2028-lgs-kayit_krem'] = `<body style="background:${C}">
${rings(960, 150, 240, H, .18, 28)}${rings(90, 1030, 180, K, .06, 20)}
<div class="main" style="gap:58px">
 <div class="kick" style="color:${K}"><i style="background:${H}"></i>HAZIRLIK BUGÜN BAŞLAR<i style="background:${H}"></i></div>
 <div style="display:flex;flex-direction:column;align-items:center;gap:26px">
  <div style="display:flex;align-items:center;gap:26px;line-height:.78">
   <div style="font-weight:900;font-size:276px;letter-spacing:-.03em;color:${K}">2028</div>
   <div style="font-weight:900;font-size:134px;letter-spacing:.02em;color:${C};background:${H};padding:28px 24px 22px;line-height:.8">LGS</div>
  </div>
  <div class="band" style="--bg:${K};color:${C};font-size:54px;letter-spacing:.07em;padding:12px 60px">KAYITLARIMIZ DEVAM EDİYOR</div>
 </div>
 <div style="display:flex;gap:18px">
  ${[['target', 'Hedef odaklı', 'LGS programı'], ['chart', 'Deneme ve', 'analiz takibi'], ['user', 'Birebir', 'koçluk']].map(([i, a, b]) => `<div style="width:290px;background:${C2};border-top:8px solid ${H};padding:28px 18px;text-align:center;color:${K}"><div style="display:flex;justify-content:center">${ic[i](K)}</div><div style="margin-top:14px;font-size:30px;line-height:1.15"><div style="font-weight:800">${a}</div><div style="font-weight:500">${b}</div></div></div>`).join('')}
 </div>
 <div style="display:flex;align-items:center;gap:16px;font-weight:800;font-size:33px;letter-spacing:.04em;color:${K}">Son sınıfa bırakma, <span style="background:${K};color:${H};padding:6px 18px">yerini şimdi ayırt.</span></div>
</div>${foot()}</body>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  const only = process.argv[2];
  for (const [name, body] of Object.entries(posts)) {
    if (only && !name.includes(only)) continue;
    const f = path.join(__dirname, '_tmp.html');
    fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}</style>${body}</html>`);
    const pg = await br.newPage({ viewport: { width: 1080, height: 1350 } });
    await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
    // denge ölçümü: ana bloklar arası boşluklar, üst/alt pay, kenar taşması
    const m = await pg.evaluate(() => {
      const main = document.querySelector('.main'), kids = [...main.children].map(e => e.getBoundingClientRect());
      const gaps = kids.slice(1).map((r, i) => Math.round(r.top - kids[i].bottom));
      const xs = kids.map(r => [Math.round(r.left), Math.round(1080 - r.right)]);
      return { top: Math.round(kids[0].top), bottom: Math.round(1190 - kids.at(-1).bottom), gaps, xs };
    });
    console.log(name, JSON.stringify(m));
    const fin = /^0[24]/.test(name); // 2 ve 4 tipografik kullanılır, 1 ve 3 yedek
    await pg.screenshot({ path: fin ? path.join(OUT, `GOP_${name}_1080x1350.png`) : path.join(OUT, 'alternatif', 'v1-tipografik', `GOP_${name}_1080x1350.png`) });
    await pg.close(); fs.unlinkSync(f);
  }
  await br.close();
})();
