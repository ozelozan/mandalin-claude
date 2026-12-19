// GOP seri 1 — ChatGPT sürümü (v2). Zemin: chatgpt/NN-zemin.png (ai_zemin.py).
// Küçük yazılar, logo ve telefon burada vektör yazı olarak eklenir (net, birebir kurumsal renk).
// Çalıştırma: NODE_PATH=<playwright-core + @fontsource/urbanist> node build-ai.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const OUT = path.resolve(__dirname, '..'), AI = path.join(OUT, 'chatgpt');
const LOGO = 'file://' + encodeURI(path.join(__dirname, 'GOP-FBP_G-yatay_ters.svg'));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const CSS = [700, 800, 900].map(face).join('') + `
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;width:1080px;height:1350px;overflow:hidden;position:relative;-webkit-font-smoothing:antialiased}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px}
.row{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px}
.chip{height:62px;padding:0 26px;border-radius:31px;display:flex;align-items:center;gap:12px;font-weight:800;font-size:28px;letter-spacing:.02em;white-space:nowrap}
.chip b{width:14px;height:14px;border-radius:50%;flex:none}
.foot{position:absolute;left:0;right:0;bottom:0;height:160px;background:${K};display:flex;align-items:center;justify-content:space-between;padding:0 72px 0 58px}
.foot .r{text-align:right;color:${C}}
.foot .tel{font-weight:900;font-size:50px;letter-spacing:.03em;line-height:1}
.foot .yer{margin-top:12px;font-weight:800;font-size:22px;letter-spacing:.2em;display:flex;align-items:center;justify-content:flex-end;gap:12px}
.foot .yer b{width:20px;height:20px;border-radius:50%;border:5px solid ${H}}
.arr{font-weight:900;font-size:34px}
`;
const foot = rule => `<div class="foot" ${rule ? `style="border-top:5px solid ${H};height:165px"` : ''}>
<img src="${LOGO}" style="width:430px;display:block">
<div class="r"><div class="tel">0535 103 61 65</div><div class="yer"><b></b>GAZİOSMANPAŞA MEYDAN</div></div></div>`;
// koyu hap: kömür zemin, krem yazı, hardal nokta (krem/hardal zeminler için)
const dark = t => `<div class="chip" style="background:${K};color:${C};box-shadow:0 6px 18px rgba(31,27,24,.25)"><b style="background:${H}"></b>${t}</div>`;
// hardal hap: kömür zemin üstünde (koyu post)
const mus = t => `<div class="chip" style="background:${H};color:${K}"><b style="background:${K}"></b>${t}</div>`;
const step = (a, b) => `<div class="chip" style="background:${K};color:${C};gap:10px;box-shadow:0 6px 18px rgba(31,27,24,.25)"><span style="color:${H};font-weight:900">${a}</span>${b}</div>`;

const posts = {
  // v4 (18 Ara): Maarif Model örneğinden uyarlama. "YENİ MÜFREDATA UYGUN" ve "TOPLAM 40 DENEME" ChatGPT görselinde.
  // Biz ekliyoruz: hardal "HER HAFTA UYGULANACAKTIR" hapı (997), 4 madde (1065), veli notu (1139). 40 bandı altı 979, boşluklar 18 px.
  '01_maarif-deneme-kulubu_krem': { y: 1065, pre: `<div class="row" style="top:997px"><div class="chip" style="height:50px;padding:0 30px;background:${H};color:${K};font-size:25px;font-weight:900;letter-spacing:.08em;box-shadow:0 6px 18px rgba(31,27,24,.18)">HER HAFTA UYGULANACAKTIR</div></div>
<div class="row" style="top:1139px;height:34px;color:${K};font-size:27px;font-weight:600;gap:12px"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="${K}" stroke-width="2.4" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><span><b style="font-weight:900">2028 LGS</b>’ye erkenden hazırlanmak isteyen veliler için</span></div>`, row: ['Seçkin Yayınlar', 'Yeni nesil sorular', 'Analiz karnesi', 'Koçluk'].map(dark).join('').replace(/class="chip" style="/g, 'class="chip" style="height:56px;padding:0 20px;font-size:26px;gap:10px;') },
  '02_5-6-7-sinif-kayit_komur': { y: 1093, rule: 1, row: ['Okula destek', 'Okul sınavlarına hazırlık', 'Kişisel koçluk'].map(mus).join('') },
  '03_1-5-yillik-kurs_krem': { y: 1089, row: [step('7. SINIF', 'Okula destek'), `<span class="arr" style="color:${K}">›</span>`, step('8. SINIF', 'Yoğun LGS'), `<span class="arr" style="color:${K}">›</span>`, step('HEDEF', 'LGS 2028')].join('').replace(/class="chip" style="/g, 'class="chip" style="padding:0 20px;') },
  '04_2028-lgs-kayit_krem': { y: 1097, row: ['Hedef odaklı program', 'Deneme ve analiz', 'Birebir koçluk'].map(dark).join('') },
  '04h_2028-lgs-kayit_hardal': { zemin: '04h', out: 'GOP_04_2028-lgs-kayit_HARDAL-secenek_1080x1350.png', y: 1097, row: ['Hedef odaklı program', 'Deneme ve analiz', 'Birebir koçluk'].map(dark).join('') },
};

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  for (const [name, p] of Object.entries(posts)) {
    const bg = 'file://' + encodeURI(path.join(AI, (p.zemin || name.slice(0, 2)) + '-zemin.png'));
    const f = path.join(__dirname, '_tmp.html');
    fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}</style><body><img class="bg" src="${bg}">${p.pre || ''}<div class="row" id="row" style="top:${p.y}px">${p.row}</div>${foot(p.rule)}</body></html>`);
    const pg = await br.newPage({ viewport: { width: 1080, height: 1350 } });
    await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
    const r = await pg.evaluate(() => { const b = [...document.querySelectorAll('#row > *')].map(e => e.getBoundingClientRect()); return [Math.round(Math.min(...b.map(x => x.left))), Math.round(1080 - Math.max(...b.map(x => x.right))), Math.round(b[0].bottom)]; });
    console.log(name, 'kenar sol/sağ', r[0], r[1], 'şerit alt', r[2], '→ banda', 1190 - r[2]);
    const fin = /^0[13]/.test(name); // 1 ve 3 görselli kullanılır, 2 ve 4 yedek
    await pg.screenshot({ path: p.out ? path.join(OUT, p.out) : fin ? path.join(OUT, `GOP_${name}_1080x1350.png`) : path.join(OUT, 'alternatif', `GOP_v2-ChatGPT_${name}_1080x1350.png`) });
    await pg.close(); fs.unlinkSync(f);
  }
  await br.close();
})();
