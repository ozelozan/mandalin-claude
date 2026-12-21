// GOP Fen Bilimleri — Bursluluk ödül postu (1080x1350): "Tanışma ve Bursluluk Sınavına katılan herkese hediye".
// Zemin: chatgpt/zemin-<renk>.png (kaynak/zemin.py). Alt logo bandı seri 1 postlarıyla aynı, vektör.
// Çalıştırma: NODE_PATH=<playwright-core + @fontsource/urbanist> node kaynak/build.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright-core');
const R = path.resolve(__dirname, '..');
const F = p => 'file://' + encodeURI(path.join(R, p));
const FD = path.dirname(require.resolve('@fontsource/urbanist/package.json')) + '/files';
const K = '#1F1B18', H = '#E3A41A', C = '#F4ECDF';
const face = w => `@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-ext-${w}-normal.woff);unicode-range:U+0100-02AF,U+1E00-1EFF}@font-face{font-family:U;font-weight:${w};src:url(file://${FD}/urbanist-latin-${w}-normal.woff)}`;
const CSS = [800, 900].map(face).join('') + `
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:U;width:1080px;height:1350px;overflow:hidden;position:relative;-webkit-font-smoothing:antialiased}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px}
.foot{position:absolute;left:0;right:0;bottom:0;height:160px;background:${K};display:flex;align-items:center;justify-content:space-between;padding:0 72px 0 58px}
.foot .r{text-align:right;color:${C}}
.foot .tel{font-weight:900;font-size:50px;letter-spacing:.03em;line-height:1}
.foot .yer{margin-top:12px;font-weight:800;font-size:22px;letter-spacing:.2em;display:flex;align-items:center;justify-content:flex-end;gap:12px}
.foot .yer b{width:20px;height:20px;border-radius:50%;border:5px solid ${H}}
`;
const foot = rule => `<div class="foot" ${rule ? `style="border-top:5px solid ${H};height:165px"` : ''}>
<img src="${F('girdi/GOP-FBP_G-yatay_ters.svg')}" style="width:430px;display:block">
<div class="r"><div class="tel">0535 103 61 65</div><div class="yer"><b></b>GAZİOSMANPAŞA MEYDAN</div></div></div>`;

(async () => {
  const exe = require('child_process').execSync('ls -d ' + process.env.HOME + '/tools/chromium/browsers/chromium-1148/chrome-mac/*.app/Contents/MacOS/*').toString().trim().split('\n')[0];
  const br = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files'] });
  for (const k of ['hardal', 'krem', 'komur']) {
    const f = path.join(R, '_tmp.html');
    fs.writeFileSync(f, `<!doctype html><html lang="tr"><meta charset="utf-8"><style>${CSS}</style><body><img class="bg" src="${F(`chatgpt/zemin-${k}.png`)}">${foot(k === 'komur')}</body></html>`);
    const pg = await br.newPage({ viewport: { width: 1080, height: 1350 } });
    await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
    await pg.screenshot({ path: path.join(R, `GOP_bursluluk_odul_${k}_1080x1350.png`) });
    await pg.close(); fs.unlinkSync(f);
  }
  await br.close();
})();
