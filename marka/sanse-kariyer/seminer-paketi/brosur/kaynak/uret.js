// SANSE seminer broşürü: A4 açık (297x210) -> A5, 3 mm taşma. 1. sayfa dış yüz, 2. sayfa iç yüz.
// Kullanım: npm install && node uret.js   -> ../cikti/*.pdf, _hazir/*.png
const fs = require("fs"), path = require("path"), os = require("os");
const { execFileSync } = require("child_process");
const d3 = require("d3-geo"), topo = require("topojson-client");
const world = require("world-atlas/countries-50m.json");
const ORTAK = path.join(__dirname, "../../ortak"), HAZIR = path.join(__dirname, "_hazir"), CIKTI = path.join(__dirname, "../cikti");
fs.mkdirSync(HAZIR, { recursive: true }); fs.mkdirSync(CIKTI, { recursive: true });
const PY = path.join(os.homedir(), "tools/venv-img/bin/python");
const CHROMIUM = path.join(os.homedir(), "tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium");
const QR_ADRES = "https://sansekariyer.com/tr/"; // GEÇİCİ: onaylı ön görüşme formu bağlantısı gelince değişecek

const R = { mavi: "#0556A3", lac: "#0E2D5C", yesil: "#AAD03E", yesilK: "#5E7F12", murekkep: "#1E2A3B", acik: "#F4F7FB", tint: "#E9F1FA", cizgi: "#D3DEEC", kara: "#D9E6F4", ag: "#E6EEF7", tr: "#C9E08A" };
const U = JSON.parse(fs.readFileSync(path.join(ORTAK, "kaynak/universiteler.json"), "utf8"));
const uni = no => U.liste.find(u => u.no === no);
const BAYRAK = { Almanya: "de", "İtalya": "it", Hollanda: "nl", "Birleşik Krallık": "gb", ABD: "us", Kanada: "ca", Finlandiya: "fi", "İsveç": "se", Japonya: "jp", Avustralya: "au", Avusturya: "at", Fransa: "fr", "İspanya": "es", "İsviçre": "ch", Singapur: "sg", "Güney Kore": "kr" };
const b64 = (f, m) => `data:${m};base64,` + fs.readFileSync(f).toString("base64");
const bayrak = u => `<img class="bayrak" src="${b64(path.join(__dirname, `node_modules/flag-icons/flags/4x3/${BAYRAK[u.ulke]}.svg`), "image/svg+xml")}">`;

// ---------- harita (tüm ölçüler mm, vektör) ----------
const ulkeler = topo.feature(world, world.objects.countries), kara = topo.feature(world, world.objects.land);
const sinir = topo.mesh(world, world.objects.countries, (a, b) => a !== b);
const turkiye = ulkeler.features.find(f => f.id === "792");
const ag = d3.geoGraticule().step([15, 15])();
let sayac = 0;
function zemin(p, [x, y, w, h], kalem, o = {}) {
  const id = "k" + ++sayac;
  p.clipExtent(null);
  const yol = d3.geoPath(p).digits(3);
  return `<clipPath id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.r || 0}"/></clipPath><g clip-path="url(#${id})">
  ${o.fon ? `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${o.fon}"/>` : ""}
  ${o.agsiz ? "" : `<path d="${yol(ag)}" fill="none" stroke="${R.ag}" stroke-width="${kalem}"/>`}
  <path d="${yol(kara)}" fill="${o.kara || R.kara}"/><path d="${yol(turkiye)}" fill="${R.tr}"/>
  <path d="${yol(sinir)}" fill="none" stroke="#fff" stroke-width="${kalem}" stroke-linejoin="round"/></g>`;
}
const pin = (no, x, y, r = 2.7) => {
  const v = uni(no).video;
  return `<circle cx="${x}" cy="${y}" r="${r}" fill="${v ? R.mavi : "#fff"}" stroke="${v ? "#fff" : R.yesilK}" stroke-width="${v ? 0.35 : 0.6}"/>
  <text x="${x}" y="${y + r * 0.37}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="${r * 1.04}" fill="${v ? "#fff" : R.lac}">${no}</text>`;
};
const istanbul = (p, s, yon = 1) => {
  const [x, y] = p([U.istanbul.lon, U.istanbul.lat]);
  return `<circle cx="${x}" cy="${y}" r="${s * 0.28}" fill="${R.yesilK}"/><text x="${x + yon * s * 0.5}" y="${y + s * 0.95}" text-anchor="${yon > 0 ? "start" : "end"}" font-family="Open Sans" font-weight="700" font-size="${s}" fill="${R.yesilK}">İstanbul</text>`;
};
const svg = ic => `<svg class="tam" viewBox="-3 -3 303 216">${ic}</svg>`;

function icHarita() {
  const p = d3.geoEqualEarth().rotate([14, 0]).fitExtent([[-3, 30.5], [300, 151]], { type: "MultiPoint", coordinates: [[-14, 83.8], [-14, -56]] });
  const kutu = [-3, 30, 303, 121.5];
  let s = zemin(p, kutu, 0.18);
  // Avrupa yakın planı: Pasifik'in boş köşesi
  const [ax, ay, aw, ah] = [10, 87, 80, 62];
  const a = d3.geoAzimuthalEqualArea().rotate([-10, -49]);
  const cer = [[-7, 61.3], [30.5, 61.3], [30.5, 39.6], [-7, 39.6]];
  a.fitExtent([[ax + 1.5, ay + 1.5], [ax + aw - 1.5, ay + ah - 1.5]], { type: "MultiPoint", coordinates: U.liste.filter(u => u.bolge === "avrupa").map(u => [u.lon, u.lat]).concat(cer) });
  const c = cer.map(p), fx = c.map(q => q[0]), fy = c.map(q => q[1]);
  const [x0, x1, y0, y1] = [Math.min(...fx) - 1.2, Math.max(...fx) + 1.2, Math.min(...fy) - 1.2, Math.max(...fy) + 1.2];
  s += `<path d="M${x0} ${y1}L${ax + aw} ${ay + ah - 3}M${x0} ${y0}L${ax + aw - 3} ${ay}" stroke="${R.mavi}" stroke-width=".3" stroke-dasharray=".1 1" stroke-linecap="round"/>
  <rect x="${x0}" y="${y0}" width="${x1 - x0}" height="${y1 - y0}" rx="1.2" fill="none" stroke="${R.mavi}" stroke-width=".4" stroke-dasharray="1.4 .9"/>`;
  s += zemin(a, [ax, ay, aw, ah], 0.22, { r: 2.5, fon: "#fff", agsiz: true });
  s += `<rect x="${ax}" y="${ay}" width="${aw}" height="${ah}" rx="2.5" fill="none" stroke="${R.mavi}" stroke-width=".4"/>
  <text x="${ax + 3}" y="${ay + 5.6}" font-family="Montserrat" font-weight="700" font-size="3.1" letter-spacing=".4" fill="${R.mavi}">AVRUPA</text>`;
  const rapor = {};
  for (const u of U.liste) {
    const [x, y] = p([u.lon, u.lat]);
    if (u.bolge === "avrupa") {
      s += `<circle cx="${x}" cy="${y}" r=".62" fill="${u.video ? R.mavi : "#fff"}" stroke="${u.video ? "#fff" : R.yesilK}" stroke-width="${u.video ? 0.12 : 0.3}"/>`;
      const [X, Y] = a([u.lon, u.lat]); s += pin(u.no, X, Y); rapor[u.no] = [X, Y];
    } else {
      // Toronto ve Cambridge yakın: işaret kenara, ince kılavuz çizgiyle
      const [dx, dy] = { "05": [6, 3.5], "06": [-4.5, -3] }[u.no] || [0, 0];
      if (dx) s += `<path d="M${x} ${y}l${dx} ${dy}" stroke="${R.lac}" stroke-width=".25"/><circle cx="${x}" cy="${y}" r=".5" fill="${R.lac}"/>`;
      s += pin(u.no, x + dx, y + dy); rapor[u.no] = [x + dx, y + dy];
    }
  }
  s += istanbul(p, 2.9) + istanbul(a, 3.1, -1);
  // denetim: kat payı ve işaret çakışması
  const L = Object.entries(rapor);
  for (const [n, [x, y]] of L) if (Math.abs(x - 148.5) < 7.7) console.log("KAT PAYI İHLALİ", n, x);
  L.forEach(([n, q], i) => L.slice(i + 1).forEach(([m, t]) => { const d = Math.hypot(q[0] - t[0], q[1] - t[1]); if (d < 5.6) console.log("çakışma", n, m, d.toFixed(2)); }));
  return svg(s);
}
function kapakHarita(x, y, w, h) {
  const p = d3.geoEqualEarth().rotate([-12, 0]).fitExtent([[x, y], [x + w, y + h]], { type: "MultiPoint", coordinates: [[-150, 0], [172, 0], [0, 74], [0, -52]] });
  let s = zemin(p, [x - 4, y - 1, w + 6, h + 2], 0.12, { agsiz: true, kara: "#C3D7EC" });
  for (const no of ["06", "02", "09", "10"]) { const [a, b] = p([uni(no).lon, uni(no).lat]); s += pin(no, a, b, 2.5); }
  return svg(s);
}

// ---------- metin ----------
const dizin = u => `<div class="diz"><i class="no ${u.video ? "v" : ""}">${u.no}</i><div><b>${bayrak(u)}${u.kisa || u.sehir}</b><span>${u.uni}</span></div></div>`;
const ADIM = [["Kendini tanı", "Neyi severek yapıyorsun? Görüşmeler ve kariyer envanterleriyle güçlü yönlerini keşfedelim."],
  ["Meslekleri keşfet", "Merak ettiğin mesleklerin çalışma ortamlarını ve gerektirdiği becerileri karşılaştıralım."],
  ["Bölümünü belirle", "Dersleri, projeleri ve staj imkânlarını inceleyelim. Ardından ülke ve üniversite seçeneklerine bakalım."],
  ["Hazırlığını planla", "Dil, sınav, burs ve başvuru takvimini oluşturalım. Kabul sonrası adımları birlikte takip edelim."]];
const SATIR = ["Keyif aldığım bir uğraş", "Merak ettiğim meslek", "Araştırmak istediğim bölüm", "Seçtiğim ülke veya şehir", "Aklımdaki ilk soru", "Bu hafta atacağım adım", "Ne zaman?"];
const logo = b64(path.join(ORTAK, "sanse-logo.png"), "image/png"), logoB = b64(path.join(ORTAK, "sanse-logo-beyaz.png"), "image/png");
execFileSync(PY, ["-c", `
import segno,sys
from PIL import Image,ImageOps
segno.make(sys.argv[1],error='m').save(sys.argv[2],border=0,dark='#0E2D5C',light=None,xmldecl=False,svgns=True,omitsize=True)
im=ImageOps.exif_transpose(Image.open(sys.argv[3])).convert('RGB')
ImageOps.fit(im,(827,661),Image.LANCZOS,centering=(.5,.3)).save(sys.argv[4],quality=93,dpi=(300,300))`,
  QR_ADRES, path.join(HAZIR, "qr.svg"), path.join(__dirname, "../../sunum/gorseller/s01-kampus-yuruyus.jpg"), path.join(HAZIR, "kapak.jpg")]);
execFileSync(PY, [path.join(__dirname, "font.py"), ORTAK, HAZIR]);
const font = (ad, f, w) => `@font-face{font-family:"${ad}";font-weight:${w};src:url(${b64(path.join(HAZIR, `${f}-${w}.ttf`), "font/ttf")})}`;
const kutu = (x, y, w, ic, sinif = "", h) => `<div class="k ${sinif}" style="left:${x + 3}mm;top:${y + 3}mm;width:${w}mm;${h ? `height:${h}mm;` : ""}">${ic}</div>`;
const F = 148.5; // kat çizgisi

const dis = `<section>
${kutu(-3, 160, F + 3, "", "lacZ", 53)}
${kutu(12, 13, 124.5, "Kendi yol haritam", "h1")}
${kutu(12, 26.5, 124.5, "Bugün aklında kalanları yaz. Karar veremediğin bir konu varsa onu da ilk görüşmemizde birlikte konuşabiliriz.")}
${SATIR.map((m, i) => kutu(12, 43 + i * 15.6, 124.5, `<b>${m}</b>`, "satir", 13)).join("")}
${kutu(12, 168, 80, "İlk sorunu birlikte konuşalım.", "h2 bey")}
${kutu(12, 176, 76, "Ücretsiz ön görüşme için QR kodu okut. Dilersen ailenle birlikte katılabilirsin.", "bey")}
${kutu(98.5, 166, 38, `<img src="${b64(path.join(HAZIR, "qr.svg"), "image/svg+xml")}">`, "qr", 38)}
${kutu(12, 189.5, 84, "<b>Melisa Polat</b><br>Yurt Dışı Eğitim Danışmanı & Uzman Psikolojik Danışman<br>SANSE Global Education & Career  •  sansekariyer.com/tr/", "imza bey")}

${kutu(F, -3, F + 3, "", "lacZ", 56)}
${kutu(230, -3, 70, `<img src="${b64(path.join(HAZIR, "kapak.jpg"), "image/jpeg")}">`, "foto", 56)}
${kutu(F + 12, 9, 20, `<img src="${logoB}">`)}
${kutu(F + 12, 31.5, 70, "Mesleğimi nasıl seçmeliyim?", "soru")}
${kutu(F + 12, 57.5, 124.5, "Bir mesleğin sana uygun olup olmadığını anlamak için önce o işi yapan birinin gününü hayal et. O günün hangi kısmında sen de yer almak isterdin?")}
${kutu(F + 12, 76.5, 124.5, "SANSE’de ne yapıyoruz?", "h2")}
${kutu(F + 12, 83.3, 124.5, "Seni, ilgi alanlarını ve nasıl bir hayat istediğini dinliyoruz. Türkiye’de ve yurt dışında sana uygun bölümleri araştırıyor, üniversiteye hazırlık sürecini seninle birlikte planlıyoruz.")}
${kutu(F + 12, 102.5, 124.5, "Kariyer yol haritan", "h2")}
${ADIM.map(([a, b], i) => kutu(F + 12 + (i % 2) * 66.5, 110.5 + (i >> 1) * 24, 64 - (i % 2) * 4, `<b class="ad"><i>0${i + 1}</i>${a}</b>${b}`, "adim")).join("")}
${kutu(F, 160, F + 3, "", "tint", 53)}
${kutu(F + 12, 165, 56, "Dünya senin elinde!", "h2")}
${kutu(F + 12, 171.8, 54, "Sen nerede okumak isterdin?<br>Broşürü aç, haritada kendi seçimini işaretle.")}
${kapakHarita(F + 68, 163, 70, 27)}
${["06", "02", "10", "09"].map((n, i) => kutu(F + 12 + (i % 2) * 69, 190.6 + (i >> 1) * 7, 62, `<i class="no v">${n}</i><b>${uni(n).sehir}</b><span>${uni(n).uni}</span>`, "mini")).join("")}
</section>`;

const L = U.liste, sut = [L.slice(0, 4), L.slice(4, 8), L.slice(8, 12), L.slice(12)];
const X = [12, 78, F + 9, F + 75];
const ic = `<section>${icHarita()}
${kutu(12, 11, 128, "Sen nerede okumak isterdin?", "h1")}
${kutu(12, 23.5, 128, `<i class="nk v"></i>Videoda göreceğin kampüsler<i class="nk" style="margin-left:5mm"></i>Keşfedebileceğin diğer üniversiteler`, "lej")}
${kutu(F + 9, 11.5, 127.5, "Haritada merak ettiğin bir yeri işaretle. İstersen kendi şehrini ekle. Videoyu izlerken ilgini çeken ikinci bir yer olursa onu da daire içine al.")}
${sut.map((s, i) => kutu(X[i], 155.5, 63, s.map(dizin).join(""))).join("")}
${kutu(12, 195.5, 128, "Buradaki üniversiteler sana fikir vermek için seçildi. Senin seçeneğin haritada işaretli olmayan bir yerde de olabilir.", "dip")}
${kutu(F + 9, 195.5, 127.5, "<b>Seçtiğin yerde seni en çok ne heyecanlandırdı?</b><br>İlk sorunu arka kapağa yaz.", "dip")}
</section>`;

const css = `${font("Montserrat", "Montserrat", 700)}${font("Open Sans", "OpenSans", 400)}${font("Open Sans", "OpenSans", 700)}
@page{size:304mm 217mm;margin:0}*{box-sizing:border-box;margin:0;-webkit-print-color-adjust:exact}
body{font:10.5pt/1.36 "Open Sans";color:${R.murekkep}}i{font-style:normal}
section{position:relative;width:303mm;height:216mm;overflow:hidden;break-after:page;background:#fff}section:last-child{break-after:auto}
.tam{position:absolute;left:0;top:0;width:303mm;height:216mm}.k{position:absolute}.k>img{width:100%;display:block}
.h1{font:700 21pt/1.15 Montserrat;color:${R.lac}}.h2{font:700 13.5pt/1.2 Montserrat;color:${R.mavi}}.bey{color:#fff}
.soru{font:700 19.5pt/1.12 Montserrat;color:#fff}.lacZ{background:${R.lac}}.tint{background:${R.tint}}
.foto>img{height:100%;object-fit:cover}.satir{border-bottom:.35mm dotted #7C8CA3}.satir b{color:${R.lac};font-size:10.5pt}
.qr{background:#fff;border-radius:2.5mm;padding:4mm}.imza{font-size:8.3pt;line-height:1.35}.imza b{font-size:10.5pt}
.adim{font-size:10pt;line-height:1.3}.ad{display:flex;align-items:center;gap:2mm;font:700 11pt/1 Montserrat;color:${R.lac};margin-bottom:1mm}
.ad i{background:${R.yesil};border-radius:9mm;padding:1.2mm 2mm;font-size:9.5pt}
.no{flex:none;display:inline-flex;align-items:center;justify-content:center;width:5.6mm;height:5.6mm;border-radius:9mm;font:700 8pt/1 Montserrat;border:.55mm solid ${R.yesilK};color:${R.lac};background:#fff}
.no.v{background:${R.mavi};border-color:${R.mavi};color:#fff}
.mini{display:flex;align-items:center;gap:1.3mm;font-size:9.8pt;white-space:nowrap}.mini b{color:${R.lac}}
.diz{display:flex;gap:2.2mm;height:9.4mm;font-size:10pt;line-height:4.25mm;white-space:nowrap}.diz b{display:flex;align-items:center;gap:1.6mm;color:${R.lac};font-size:10.5pt}.diz .no{margin-top:1.2mm}
.bayrak{width:4.4mm;height:3.3mm;outline:.1mm solid #B9C5D6;order:2}
.lej{display:flex;align-items:center;font-size:10pt;white-space:nowrap}.nk{width:3.6mm;height:3.6mm;border-radius:9mm;border:.55mm solid ${R.yesilK};margin-right:1.8mm}.nk.v{background:${R.mavi};border-color:${R.mavi}}
.dip{font-size:10pt;line-height:1.3}.dip b{color:${R.mavi}}`;
const html = path.join(HAZIR, "brosur.html"), ham = path.join(HAZIR, "ham.pdf"), son = path.join(CIKTI, "sanse-seminer-brosur-taslak-v1.pdf");
fs.writeFileSync(html, `<!doctype html><html lang="tr"><meta charset="utf-8"><title>SANSE seminer broşürü</title><style>${css}</style><body>${dis}${ic}</body></html>`);
execFileSync(CHROMIUM, ["--headless", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=5000", `--print-to-pdf=${ham}`, "file://" + html], { stdio: "ignore" });
console.log(execFileSync(PY, [path.join(__dirname, "son-islem.py"), ham, son, HAZIR]).toString());
