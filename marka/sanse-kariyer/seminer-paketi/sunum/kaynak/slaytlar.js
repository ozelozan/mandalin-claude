// SANSE "Dünya senin elinde!" okul semineri — 24 slayt.
// Ekran metinleri Word dosyasındaki numaralı başlık + koyu metinle birebir; Melisa'nın anlatımı sunucu notlarında.
const path = require("path");
const fs = require("fs");
const { svg: ikonSvg } = require("./ikonlar");

const KOK = path.join(__dirname, "..");
const ORTAK = path.join(KOK, "..", "ortak");
const HAZIR = path.join(__dirname, "_hazir");
const GORSEL = path.join(KOK, "gorseller");
fs.mkdirSync(HAZIR, { recursive: true });

const W = 13.333, H = 7.5, M = 0.6;
const R = {
  mavi: "0556A3", lac: "0E2D5C", yesil: "AAD03E", yesilK: "5E7F12", murekkep: "1E2A3B", gri: "5F6B7A",
  acik: "F4F7FB", tint: "E9F1FA", yesilT: "F2F8E3", beyaz: "FFFFFF", cizgi: "D3DEEC", lacA: "1C467F",
};
const istek = { kirpma: [], ikon: [], qr: [] };
const QR_ADRES = "https://sansekariyer.com/tr/"; // GEÇİCİ: SANSE görüşme formu bağlantısını onaylayınca değişecek

// ---------- yardımcılar ----------
const yazi = (x, y, w, h, p, o = {}) => ({ tur: "yazi", x, y, w, h, p, f: "G", s: 22, c: R.murekkep, ...o });
const kutu = (x, y, w, h, o = {}) => ({ tur: "kutu", x, y, w, h, ...o });
const elips = (x, y, w, h, o = {}) => ({ tur: "elips", x, y, w, h, ...o });
const cizgi = (x1, y1, x2, y2, o = {}) => ({ tur: "cizgi", x1, y1, x2, y2, renk: R.cizgi, ...o });

function foto(ad, x, y, w, h, o = {}) {
  const r = o.r === undefined ? 0.18 : o.r;
  const odak = o.odak || [0.5, 0.5];
  const hedef = path.join(HAZIR, `${ad}-${w}x${h}-${r}-${odak.join("_")}${o.gri ? "-g" : ""}.${r ? "png" : "jpg"}`);
  istek.kirpma.push({ kaynak: path.join(GORSEL, ad + ".jpg"), hedef, w, h, r, odak, gri: !!o.gri });
  return { tur: "resim", x, y, w, h, dosya: hedef, alt: o.alt || ad, ad: o.ad || "foto-" + ad, tik: o.tik };
}
function ikon(ad, renk, x, y, boy, o = {}) {
  const hedef = path.join(HAZIR, `ikon-${ad}-${renk}.png`);
  if (!istek.ikon.find(i => i.hedef === hedef)) istek.ikon.push({ svg: ikonSvg(ad, "#" + renk, o.k || 2), hedef, boy: 192 });
  return { tur: "resim", x, y, w: boy, h: boy, dosya: hedef, alt: ad, ad: "ikon-" + ad, tik: o.tik };
}
// Daire içinde ikon
function ikonDaire(ad, x, y, d, o = {}) {
  const zemin = o.zemin || R.tint, renk = o.renk || R.mavi;
  return [elips(x, y, d, d, { dolgu: zemin, tik: o.tik, ad: "daire-" + ad }), ikon(ad, renk, x + d * 0.24, y + d * 0.24, d * 0.52, { tik: o.tik })];
}
const LOGO = path.join(ORTAK, "sanse-logo.png");           // 1230x1076
const LOGO_B = path.join(HAZIR, "sanse-logo-beyaz.png");    // koyu zemin: yazı beyaz, amblem renkli
istek.logo = { kaynak: LOGO, beyaz: LOGO_B };
const LOGO_ORAN = 1076 / 1230;
const logo = (x, y, w, beyaz) => ({ tur: "resim", x, y, w, h: +(w * LOGO_ORAN).toFixed(3), dosya: beyaz ? LOGO_B : LOGO, ad: "logo", alt: "SANSE Global Education & Career" });
const logoKose = (yer = "sag-ust") => {
  const w = 0.78;
  if (yer === "sag-ust") return logo(W - M - w, 0.38, w);
  if (yer === "sag-alt") return logo(W - M - w, H - 0.38 - w * LOGO_ORAN, w);
  if (yer === "sol-alt") return logo(M, H - 0.38 - w * LOGO_ORAN, w);
};
// Bölüm etiketi: yeşil nokta + büyük harf
const etiket = (metin, x = M, y = 0.48, renk = R.mavi) => [
  elips(x, y + 0.055, 0.13, 0.13, { dolgu: R.yesil, ad: "etiket-nokta" }),
  yazi(x + 0.24, y, 7, 0.26, metin.toLocaleUpperCase("tr"), { f: "B", s: 11, b: true, c: renk, cs: 2, ad: "bolum-etiketi" }),
];
const baslik = (metin, x = M, y = 0.88, w = W - 2 * M, h = 0.75, o = {}) => yazi(x, y, w, h, metin, { f: "B", s: 34, b: true, c: R.lac, ls: 0.95, ad: "baslik", ...o });
// Süre çipi
const sure = (x, y, metin, o = {}) => [
  kutu(x, y, 0.5 + metin.length * 0.1, 0.42, { dolgu: R.yesilT, r: 0.21, tik: o.tik, ad: "sure-zemin" }),
  ikon("saat", R.yesilK, x + 0.12, y + 0.08, 0.26, { tik: o.tik }),
  yazi(x + 0.44, y, metin.length * 0.1 + 0.1, 0.42, metin, { s: 13, b: true, c: R.yesilK, va: "o", tik: o.tik, ad: "sure-yazi" }),
];
// Çip (metin genişliğine göre)
const cipGenislik = (m, s) => +(m.length * s * 0.0078 + 0.55).toFixed(2);
const cip = (x, y, m, o = {}) => {
  const s = o.s || 18, w = o.w || cipGenislik(m, s), h = o.h || 0.58;
  return [kutu(x, y, w, h, { dolgu: o.dolgu || R.tint, r: h / 2, tik: o.tik, ad: "cip" }),
    yazi(x, y, w, h, m, { s, b: !!o.b, c: o.c || R.lac, al: "m", va: "o", tik: o.tik, ad: "cip-yazi" })];
};
// Numaralı nokta (harita pini)
function pin(no, x, y, video, d = 0.34, o = {}) {
  return [
    elips(x - d / 2, y - d / 2, d, d, { dolgu: video ? R.mavi : R.beyaz, cizgi: video ? R.beyaz : R.yesilK, cizgiK: video ? 1.5 : 2.25, golge: true, tik: o.tik, ad: `pin-${no}` }),
    yazi(x - d / 2, y - d / 2, d, d, no, { f: "B", s: o.s || 10.5, b: true, c: video ? R.beyaz : R.lac, al: "m", va: "o", tik: o.tik, ad: `pin-no-${no}` }),
  ];
}
const U = JSON.parse(fs.readFileSync(path.join(ORTAK, "kaynak", "universiteler.json"), "utf8"));
const KON = JSON.parse(fs.readFileSync(path.join(ORTAK, "harita", "konumlar.json"), "utf8"));
const uni = no => U.liste.find(u => u.no === no);

// Dünya haritası + pinler. avrupaPin: Avrupa'daki noktaları numarasız küçük nokta yap.
function dunyaHaritasi(x, y, w, o = {}) {
  const k = KON.dunya, s = w / k.w, h = +(k.h * s).toFixed(3);
  const koyu = !!o.koyu;
  const ogeler = [{ tur: "resim", x, y, w, h, dosya: path.join(ORTAK, "harita", `dunya-zemin${koyu ? "-koyu" : ""}.png`), ad: "harita-dunya", alt: "Dünya haritası" }];
  const P = no => [x + k.noktalar[no][0] * s, y + k.noktalar[no][1] * s];
  // Avrupa çerçevesi
  if (o.avrupaCerceve) {
    const [x0, y0, x1, y1] = k.avrupaCercevesi.map(v => v * s);
    ogeler.push(kutu(x + x0 - 0.06, y + y0 - 0.06, x1 - x0 + 0.12, y1 - y0 + 0.12, { cizgi: koyu ? R.yesil : R.mavi, cizgiK: 1.5, kesik: true, r: 0.1, ad: "avrupa-cercevesi" }));
    ogeler.cerceve = [x + x0 - 0.06, y + y0 - 0.06, x + x1 + 0.06, y + y1 + 0.06];
  }
  for (const u of U.liste) {
    const [px, py] = P(u.no);
    if (u.bolge === "avrupa" && !o.avrupaNumarali) {
      const d = 0.1;
      ogeler.push(elips(px - d / 2, py - d / 2, d, d, { dolgu: u.video ? (koyu ? R.yesil : R.mavi) : R.beyaz, cizgi: u.video ? undefined : R.yesilK, cizgiK: 1.25, ad: `nokta-${u.no}` }));
    } else if (!(o.buyuk || []).includes(u.no)) {
      const ky = (o.kaydir || { "05": [0.3, 0.2] })[u.no];
      if (ky) {
        ogeler.push(cizgi(px, py, px + ky[0], py + ky[1], { renk: koyu ? R.yesil : R.gri, k: 0.75 }));
        ogeler.push(elips(px - 0.035, py - 0.035, 0.07, 0.07, { dolgu: koyu ? R.yesil : R.lac, ad: `gercek-${u.no}` }));
        ogeler.push(...pin(u.no, px + ky[0], py + ky[1], u.video, o.pinBoy || 0.34));
      } else ogeler.push(...pin(u.no, px, py, u.video, o.pinBoy || 0.34));
    }
  }
  // İstanbul
  const [ix, iy] = [x + k.istanbul[0] * s, y + k.istanbul[1] * s];
  ogeler.push(elips(ix - 0.13, iy - 0.13, 0.26, 0.26, { dolgu: R.yesil, saydam: 0.55, ad: "istanbul-hale" }));
  ogeler.push(elips(ix - 0.065, iy - 0.065, 0.13, 0.13, { dolgu: R.yesil, cizgi: R.beyaz, cizgiK: 1.25, ad: "istanbul" }));
  if (o.istanbulYazi !== false) ogeler.push(yazi(ix + 0.12, iy + 0.02, 1.1, 0.28, "İstanbul", { s: 10.5, b: true, c: koyu ? R.yesil : R.yesilK, ad: "istanbul-yazi" }));
  // Büyütülmüş pinler (slayt 18)
  for (const no of o.buyuk || []) {
    const [px, py] = P(no), u = uni(no);
    ogeler.push(...pin(no, px, py, u.video, 0.5, { s: 14, tik: o.buyukTik ? o.buyukTik[no] : undefined }));
    const sol = o.buyukSol && o.buyukSol.includes(no);
    ogeler.push(yazi(sol ? px - 2.0 : px + 0.32, py - 0.2, 1.75, 0.4, u.kisa || u.sehir, { s: 15, b: true, c: R.lac, al: sol ? "g" : "s", va: "o", tik: o.buyukTik ? o.buyukTik[no] : undefined, ad: `sehir-${no}` }));
  }
  return { ogeler, h, cerceve: ogeler.cerceve };
}
function avrupaHaritasi(x, y, w, o = {}) {
  const k = KON.avrupa, s = w / k.w, h = +(k.h * s).toFixed(3);
  const ogeler = [
    kutu(x - 0.12, y - 0.12, w + 0.24, h + 0.24 + (o.baslikH || 0), { dolgu: R.beyaz, r: 0.16, golge: true, ad: "avrupa-kart" }),
    { tur: "resim", x, y, w, h, dosya: path.join(ORTAK, "harita", "avrupa-zemin.png"), ad: "harita-avrupa", alt: "Avrupa detay haritası" },
  ];
  const kaydir = o.kaydir || {};
  for (const u of U.liste.filter(u => u.bolge === "avrupa")) {
    let px = x + k.noktalar[u.no][0] * s, py = y + k.noktalar[u.no][1] * s;
    if (kaydir[u.no]) {
      const [dx, dy] = kaydir[u.no];
      ogeler.push(cizgi(px, py, px + dx, py + dy, { renk: R.gri, k: 0.75 }));
      ogeler.push(elips(px - 0.035, py - 0.035, 0.07, 0.07, { dolgu: R.lac, ad: `gercek-${u.no}` }));
      px += dx; py += dy;
    }
    ogeler.push(...pin(u.no, px, py, u.video, o.pinBoy || 0.3, { s: 9.5 }));
  }
  const [ix, iy] = [x + k.istanbul[0] * s, y + k.istanbul[1] * s];
  ogeler.push(elips(ix - 0.065, iy - 0.065, 0.13, 0.13, { dolgu: R.yesil, cizgi: R.beyaz, cizgiK: 1.25, ad: "istanbul" }));
  ogeler.push(yazi(ix - 1.25, iy + 0.06, 1.15, 0.26, "İstanbul", { s: 9.5, b: true, c: R.yesilK, al: "g", ad: "istanbul-yazi" }));
  if (o.baslik) ogeler.push(yazi(x, y + h + 0.02, w, o.baslikH - 0.05, o.baslik, { s: 10.5, b: true, c: R.gri, cs: 1.5, va: "o", ad: "avrupa-baslik" }));
  return { ogeler, h };
}

// ---------- slaytlar ----------
const S = [];
const ekle = (bolum, ogeler, not, o = {}) => S.push({ bolum, ogeler: ogeler.flat(Infinity), not, ...o });

// 01 Kapak
ekle("01–03 Açılış ve tanışma", [
  foto("s01-kampus-yuruyus", 6.15, 0, W - 6.15, H, { r: 0, odak: [0.55, 0.5], alt: "Kampüse doğru yürüyen öğrenciler" }),
  logo(M, 0.55, 1.45),
  yazi(M, 2.42, 5.2, 0.3, "OKUL SEMİNERİ", { f: "B", s: 12, b: true, c: R.mavi, cs: 3 }),
  yazi(M, 2.8, 5.4, 1.75, [[{ m: "Dünya senin\n", c: R.lac }, { m: "elinde!", c: R.mavi }]], { f: "B", s: 50, b: true, ls: 0.9, ad: "baslik" }),
  yazi(M, 4.62, 5.1, 0.85, "Meslek seçiminden uluslararası kariyer fırsatlarına", { s: 20, c: R.murekkep, ls: 1.0 }),
  yazi(M, 5.62, 5.3, 0.34, "Melisa Polat", { f: "B", s: 16, b: true, c: R.lac }),
  yazi(M, 5.96, 5.3, 0.62, "Yurt Dışı Eğitim Danışmanı & Uzman Psikolojik Danışman", { s: 13, c: R.gri, ls: 1.0 }),
  kutu(M, 6.72, 3.3, 0.42, { dolgu: R.tint, r: 0.21, ad: "okul-tarih-zemin" }),
  yazi(M, 6.72, 3.3, 0.42, "Okul adı  •  Tarih", { s: 13, c: R.mavi, b: true, al: "m", va: "o", ad: "okul-tarih" }),
], `MELİSA: “Aranızda hangi mesleği yapmak istediğini bilenler var mı? Peki, iki üç seçenek arasında kalanlar? Bugün her iki gruba da bir sorum var.”
Sahne: Birkaç el kalkmasını bekle.
(Okul adı ve tarih, alttaki etikette her okul için güncellenir.)`);

// 02 Salı sabahı
ekle("01–03 Açılış ve tanışma", [
  foto("s02-sabah-sehir", 7.0, 0, W - 7.0, H, { r: 0, odak: [0.62, 0.5], alt: "Sabah ışığında şehre bakan bir genç" }),
  etiket("Açılış"),
  baslik("10 yıl sonra sıradan bir salı sabahı…", M, 0.88, 6.0, 1.4, { s: 36 }),
  ...["Hangi şehirde uyanıyorsun?", "İşe gittiğinde seni nasıl bir gün bekliyor?", "Günün sonunda neyi başarmış olmak istersin?"].map((m, i) => {
    const y = 2.62 + i * 1.12;
    return [
      kutu(M, y, 6.0, 0.94, { dolgu: R.acik, r: 0.14, tik: i + 1, ad: `soru-${i + 1}-zemin` }),
      elips(M + 0.2, y + 0.22, 0.5, 0.5, { dolgu: R.yesil, tik: i + 1, ad: `soru-${i + 1}-no-zemin` }),
      yazi(M + 0.2, y + 0.22, 0.5, 0.5, String(i + 1), { f: "B", s: 16, b: true, c: R.lac, al: "m", va: "o", tik: i + 1, ad: `soru-${i + 1}-no` }),
      yazi(M + 0.92, y, 4.95, 0.94, m, { s: 20, c: R.lac, b: true, va: "o", ls: 1.0, tik: i + 1, ad: `soru-${i + 1}` }),
    ];
  }),
  sure(M, 6.15, "10 saniye düşün", { tik: 3 }),
], `MELİSA: “Mesleğinizin adını şimdilik söylemeyin. O gün ne yaptığınızı düşünün. Bir hastayla mı konuşuyorsunuz, bir bina mı tasarlıyorsunuz, bir sahnede misiniz? Aklına gelen bir ayrıntıyı paylaşmak isteyen var mı?”
Sahne: Sorular tıklamayla sırayla gelir. Öğrencilere düşünmeleri için 10 saniye bırak, iki kısa yanıt al.`);

// 03 Tanışalım
ekle("01–03 Açılış ve tanışma", [
  kutu(8.62, 1.38, 4.1, 5.12, { dolgu: R.yesil, r: 0.24, ad: "portre-cerceve" }),
  foto("s03-melisa-gecici", 8.32, 1.08, 4.1, 5.12, { r: 0.24, odak: [0.5, 0.45], alt: "Melisa Polat" }),
  etiket("Açılış"),
  baslik("Tanışalım", M, 0.88, 7, 0.75, { s: 38 }),
  yazi(M, 2.15, 7.2, 0.7, "Melisa Polat", { f: "B", s: 34, b: true, c: R.mavi }),
  yazi(M, 2.88, 7.0, 0.95, "Yurt Dışı Eğitim Danışmanı & Uzman Psikolojik Danışman", { s: 22, c: R.lac, ls: 1.0 }),
  ...[["hedef", "Kariyer ve meslek seçimi"], ["takvim", "Eğitim planlaması"], ["dunya", "Yurt dışı başvuruları"]].map(([ik, m], i) => {
    const y = 4.3 + i * 0.82;
    return [ikonDaire(ik, M, y, 0.62), yazi(M + 0.85, y, 6.2, 0.62, m, { s: 22, c: R.murekkep, va: "o" })];
  }),
  logoKose("sag-ust"),
], `MELİSA: “Kariyer ofisinde bazen bir öğrenci bana ‘Hocam, ne istediğimi bilmiyorum’ diyor. İlk görüşmeye tam da bu cümleyle gelebilirsiniz. Nereden başlayacağınızı birlikte buluyoruz.”
(Portre geçicidir: onaylı portre gelince aynı yere konacak.)`);

// 04 SANSE olarak ne yapıyoruz?
ekle("04–06 Öğrenciyi tanımak", [
  foto("s04-danisman", 0, 0, 5.55, H, { r: 0, odak: [0.45, 0.5], alt: "Öğrenciyle program inceleyen danışman" }),
  etiket("Öğrenciyi tanımak", 6.15),
  logo(W - M - 1.3, 0.45, 1.3),
  baslik("SANSE olarak ne yapıyoruz?", 6.15, 0.88, 4.75, 1.35, { s: 34 }),
  ...[
    ["kisi", [{ m: "Seni " }, { m: "tanıyoruz.", b: true, c: R.mavi }]],
    ["ara", [{ m: "Sana uygun bölümleri " }, { m: "araştırıyoruz.", b: true, c: R.mavi }]],
    ["dunya", [{ m: "Türkiye’deki ve yurt dışındaki seçenekleri birlikte " }, { m: "değerlendiriyoruz.", b: true, c: R.mavi }]],
  ].map(([ik, runs], i) => {
    const y = 2.72 + i * 1.32;
    return [ikonDaire(ik, 6.15, y + 0.06, 0.82), yazi(7.25, y, 5.48, 1.0, [runs], { s: 22, c: R.lac, va: "o", ls: 1.0 })];
  }),
], `MELİSA: “Biriniz ailesine yakın kalmak, diğeriniz başka bir ülkede yaşamak isteyebilir. Sizi dinleyip hangi programın, ülkenin ve üniversitenin size uygun olabileceğini birlikte araştırıyoruz. Kararı verirken sizin önceliklerinizi esas alıyoruz.”`);

// 05 Mesleğini seçerken
{
  const fw = (W - 2 * M - 0.3) / 2;
  const satir1 = ["Çalışma ortamın", "Günlük düzenin", "Birlikte çalıştığın insanlar"], satir2 = ["Gelir beklentin", "Yaşamak istediğin yer"];
  const dizi = (liste, y) => { let x = M; return liste.map(m => { const w = cipGenislik(m, 19); const o = cip(x, y, m, { s: 19, w, h: 0.6, dolgu: R.yesilT, b: true }); x += w + 0.2; return o; }); };
  ekle("04–06 Öğrenciyi tanımak", [
    etiket("Öğrenciyi tanımak"),
    baslik("Mesleğini seçerken başka neleri seçiyorsun?", M, 0.88, 11.0, 0.75, { s: 32 }),
    logoKose("sag-ust"),
    foto("s05a-saha-muhendis", M, 1.9, fw, 3.05, { odak: [0.5, 0.45], alt: "Sahada çalışan mühendisler" }),
    foto("s05b-ofis-muhendis", M + fw + 0.3, 1.9, fw, 3.05, { odak: [0.5, 0.5], alt: "Bilgisayar başında tasarım yapan mühendis" }),
    cip(M + 0.2, 2.1, "A  ·  Sahada", { s: 15, b: true, dolgu: R.beyaz, h: 0.46, w: 1.85 }),
    cip(M + fw + 0.5, 2.1, "B  ·  Ofiste", { s: 15, b: true, dolgu: R.beyaz, h: 0.46, w: 1.75 }),
    dizi(satir1, 5.32), dizi(satir2, 6.12),
  ], `MELİSA: “İki mühendis düşünün. Biri sahada ekiplerle çalışıyor, diğeri bilgisayar başında tasarım yapıyor. Aynı bölümden mezun olsalar da günleri farklı geçebilir. Sizin hayal ettiğiniz güne hangisi daha yakın?”
Sahne: Kısa bir duraklama; öğrenciler A ya da B için el kaldırsın.`);
}

// 06 Kendini ne kadar tanıyorsun?
ekle("04–06 Öğrenciyi tanımak", [
  etiket("Öğrenciyi tanımak"),
  baslik("Kendini ne kadar tanıyorsun?", M, 0.88, 6.4, 1.35, { s: 34 }),
  ...["Neyi yaparken zamanı unutuyorum?", "Arkadaşlarım hangi konuda benden destek istiyor?", "Bir işte benim için en önemli şey ne?"].map((m, i) => {
    const y = 2.55 + i * 1.18;
    return [ikonDaire("soru", M, y + 0.1, 0.7), yazi(M + 0.95, y, 5.6, 0.9, m, { s: 22, c: R.lac, va: "o", ls: 1.0 })];
  }),
  foto("s06-yazan-ogrenci", 7.55, 0.6, W - M - 7.55, 3.25, { odak: [0.6, 0.5], alt: "Defterine yazan öğrenci" }),
  kutu(7.55, 4.1, W - M - 7.55, 1.72, { dolgu: R.beyaz, cizgi: R.cizgi, r: 0.16, golge: true, ad: "brosur-satiri" }),
  yazi(7.85, 4.28, 4.6, 0.28, "BROŞÜRÜNÜN ARKASINDA", { f: "B", s: 10.5, b: true, c: R.gri, cs: 1.5 }),
  ikon("kalem", R.mavi, 7.85, 4.73, 0.36),
  yazi(8.35, 4.66, 4.1, 0.5, "Keyif aldığım bir uğraş", { s: 19, b: true, c: R.lac, va: "o" }),
  cizgi(7.85, 5.42, W - M - 0.3, 5.42, { renk: R.mavi, k: 1.5, kesik: "nokta" }),
  sure(7.55, 6.15, "15 saniye yaz"),
  logoKose("sol-alt"),
], `MELİSA: “Broşürünüzün arkasındaki ilk satıra yapmaktan keyif aldığınız bir işi yazın. Mesela ‘Arkadaşlarıma zor bir konuyu anlatmayı seviyorum.’ Bu bize hangi becerilerinizin sizi heyecanlandırdığına dair bir ipucu verir.”
Sahne: Yazmaları için 15 saniye ver. Henüz haritayı açtırma.`);

// 07 Bu karar kimin?
ekle("07–09 Meslekten programa", [
  foto("s07-dusunen-ogrenci", 6.9, 0, W - 6.9, 5.62, { r: 0, odak: [0.62, 0.4], alt: "Düşünen öğrenci" }),
  etiket("Meslekten programa"),
  baslik("Bu karar kimin?", M, 0.88, 6, 0.75, { s: 38 }),
  ...[["“Puanım yetiyor.”", M, 2.02, 3.7], ["“Ailem istiyor.”", 1.75, 3.08, 3.4], ["“Herkes bu bölümü yazıyor.”", M, 4.14, 5.4]].map(([m, x, y, w]) => [
    kutu(x, y, w, 0.84, { dolgu: R.tint, r: 0.42, ad: "balon" }),
    ikon("sohbet", R.mavi, x + 0.25, y + 0.24, 0.36),
    yazi(x + 0.75, y, w - 0.9, 0.84, m, { s: 21, i: true, c: R.lac, va: "o" }),
  ]),
  kutu(0, 5.62, W, H - 5.62, { dolgu: R.lac, ad: "soru-bandi" }),
  yazi(M, 5.62, W - 2 * M - 1.2, H - 5.62, [[{ m: "Peki, bu bölümün hangi yönü seni " }, { m: "heyecanlandırıyor?", c: R.yesil }]], { f: "B", s: 27, b: true, c: R.beyaz, va: "o", ls: 1.0 }),
  logo(W - M - 0.85, 5.62 + (H - 5.62 - 0.85 * LOGO_ORAN) / 2, 0.85, true),
], `MELİSA: “Ailenizin görüşünü, puanınızı ve kazanç beklentinizi dikkate alabilirsiniz. Bir de kendinize şunu sorun. Bu bölümün derslerine dört yıl boyunca ilgiyle devam edebilir miyim? Cevabı bulmak için ne öğrenmem gerekiyor?”`);

// 08 Önce üniversite mi, bölüm mü?
{
  const adimlar = [["kalp", "İlgi alanım"], ["canta", "Hedef mesleğim"], ["kitap", "Bölüm"], ["dunya", "Ülke"], ["bina", "Üniversite"]];
  const d = 1.3, ara = (W - 2 * M - d) / 4, yc = 3.05;
  ekle("07–09 Meslekten programa", [
    etiket("Meslekten programa"),
    baslik("Önce üniversite mi, bölüm mü?", M, 0.88, 11, 0.75, { s: 34 }),
    logoKose("sag-ust"),
    cizgi(M + d / 2, yc + d / 2, W - M - d / 2, yc + d / 2, { renk: R.mavi, k: 2.5, kesik: "nokta", ad: "rota" }),
    ...adimlar.map(([ik, m], i) => {
      const x = M + i * ara, ana = i === 2, t = i + 1;
      return [
        elips(x - 0.08, yc - 0.08, d + 0.16, d + 0.16, { dolgu: R.beyaz, tik: t, ad: `adim-${t}-hale` }),
        elips(x, yc, d, d, { dolgu: ana ? R.yesil : R.tint, cizgi: ana ? undefined : R.mavi, cizgiK: 2, tik: t, ad: `adim-${t}` }),
        ikon(ik, ana ? R.lac : R.mavi, x + d * 0.28, yc + d * 0.28, d * 0.44, { tik: t }),
        elips(x + d - 0.36, yc - 0.06, 0.42, 0.42, { dolgu: ana ? R.lac : R.mavi, tik: t, ad: `adim-${t}-no-zemin` }),
        yazi(x + d - 0.36, yc - 0.06, 0.42, 0.42, String(t), { f: "B", s: 12, b: true, c: R.beyaz, al: "m", va: "o", tik: t, ad: `adim-${t}-no` }),
        yazi(x - 0.6, yc + d + 0.18, d + 1.2, 0.5, m, { f: "B", s: 20, b: true, c: ana ? R.yesilK : R.lac, al: "m", tik: t, ad: `adim-${t}-yazi` }),
      ];
    }),
    kutu(M, 5.5, W - 2 * M, 1.12, { dolgu: R.yesilT, r: 0.16, tik: 6, ad: "not-zemin" }),
    ikon("ampul", R.yesilK, M + 0.35, 5.5 + 0.3, 0.52, { tik: 6 }),
    yazi(M + 1.15, 5.5, W - 2 * M - 1.4, 1.12, "Aynı adı taşıyan iki programın dersleri farklı olabilir.", { s: 22, b: true, c: R.lac, va: "o", tik: 6, ad: "not" }),
  ], `MELİSA: “Diyelim ki teknolojiyle ilgileniyorsunuz. Bir uygulamanın kodunu yazmak mı, kullanıcıların o uygulamayı nasıl kullandığını araştırmak mı ilginizi çeker? Önce yapmak istediğiniz işi düşünün. Ardından derslere, projelere ve staj imkânlarına bakın.”
Sahne: Beş adım tıklamayla gelir; yeşil “Bölüm” adımında dur. Altıncı tıklama alttaki notu açar.`);
}

// 09 Bir mesleği bir günde
ekle("07–09 Meslekten programa", [
  foto("s09-mimarlik-studyo", 0, 0, 6.0, H, { r: 0, odak: [0.45, 0.5], alt: "Mimarlık stüdyosunda maket üzerinde çalışan mimar" }),
  etiket("Meslekten programa", 6.6),
  logoKose("sag-ust"),
  baslik("Bir mesleği bir günde nasıl araştırırsın?", 6.6, 0.88, 5.3, 1.35, { s: 32 }),
  ...[["kitap", "DERS PLANI", "Bir ders planı incele."], ["sohbet", "MEZUN GÖRÜŞMESİ", "Bir mezunun deneyimini dinle."], ["canta", "İŞ İLANI", "Bir iş ilanında aranan becerileri bul."]].map(([ik, et, m], i) => {
    const y = 2.62 + i * 1.5;
    return [
      kutu(6.6, y, W - M - 6.6, 1.28, { dolgu: R.acik, r: 0.16, ad: "etiket-kart" }),
      ikonDaire(ik, 6.85, y + 0.24, 0.8, { zemin: R.beyaz }),
      yazi(7.9, y + 0.17, 4.6, 0.3, et, { f: "B", s: 11, b: true, c: R.mavi, cs: 1.5 }),
      yazi(7.9, y + 0.45, 4.7, 0.72, m, { s: 20, b: true, c: R.lac, va: "o", ls: 1.0 }),
    ];
  }),
], `MELİSA: “Bir mimara ‘Mesleğinizi seviyor musunuz?’ diye sormak yerine ‘Dün sabah işe geldiğinizden akşama kadar neler yaptınız?’ diye sorun. Aldığınız cevabı ilk slaytta hayal ettiğiniz günle karşılaştırın.”`);

// 10 Beceriler
ekle("10–12 Beceriler ve ilk lise yılları", [
  etiket("Beceriler"),
  baslik("Meslekler değişirken hangi beceriler işe yarar?", M, 0.88, 6.9, 1.35, { s: 32 }),
  ...[["hedef", "Bir sorunu tanımlamak"], ["kalkan", "Bilgiyi doğrulamak"], ["ekip", "Ekipte çalışmak"], ["dil", "Yabancı dilde iletişim kurmak"], ["cip", "Teknolojiyi bilinçli kullanmak"]].map(([ik, m], i) => {
    const y = 2.5 + i * 0.86;
    return [ikonDaire(ik, M, y, 0.66), yazi(M + 0.9, y, 6.0, 0.66, m, { s: 22, c: R.lac, va: "o" })];
  }),
  foto("s10-proje-ekibi", 7.75, 0.6, W - M - 7.75, 3.45, { odak: [0.5, 0.45], alt: "Proje üzerinde çalışan gençler" }),
  kutu(7.75, 4.3, W - M - 7.75, 2.6, { dolgu: R.acik, r: 0.16, ad: "roller-kart" }),
  yazi(8.05, 4.45, 4.6, 0.32, "BİR PROJEDE ÜÇ ROL", { f: "B", s: 11, b: true, c: R.gri, cs: 1.5 }),
  ...["Veriyi inceleyen", "Çözüm tasarlayan", "Okul yönetimine anlatan"].map((m, i) => cip(8.05, 4.88 + i * 0.64, `${i + 1}   ${m}`, { s: 17, b: true, h: 0.52, w: 4.38, dolgu: R.beyaz, tik: i + 1 })),
], `MELİSA: “Bir okulun enerji tüketimini azaltmak istesek kimlere ihtiyacımız olurdu? Veriyi inceleyen, çözüm tasarlayan ve bunu okul yönetimine anlatan bir ekip düşünün. Yapay zekâdan sürdürülebilir enerjiye kadar farklı alanlarda hangi rolü üstlenmek isterdiniz?”
Sahne: Üç rol tıklamayla sırayla vurgulanır. Meslek sıralaması veya iş garantisi verme.`);

// 11–14 Sınıf düzeyi slaytları (salondaki sınıflara göre gizlenebilir)
function sinifSlayti(bolum, no, alt, maddeler, soru, sag, not, o = {}) {
  const ms = o.ms || 22, ara = o.ara || 1.0;
  ekle(bolum, [
    etiket(o.etiket || "Lise yılları"),
    elips(M, 1.0, 1.2, 1.2, { dolgu: R.yesil, ad: "sinif-rozet" }),
    yazi(M, 1.08, 1.2, 0.72, no, { f: "B", s: 40, b: true, c: R.lac, al: "m", va: "o", ad: "sinif-no" }),
    yazi(M, 1.72, 1.2, 0.3, "sınıf", { s: 12, b: true, c: R.lac, al: "m", ad: "sinif-yazi" }),
    yazi(M + 1.45, 1.0, 5.4, 1.2, alt, { f: "B", s: 32, b: true, c: R.lac, va: "o", ls: 0.95, ad: "baslik" }),
    ...maddeler.map((m, i) => {
      const y = 2.6 + i * ara;
      return [
        elips(M + 0.12, y + 0.17, 0.2, 0.2, { dolgu: R.mavi, ad: "madde-nokta" }),
        yazi(M + 0.55, y, 6.2, ara - 0.1, m, { s: ms, c: R.murekkep, ls: 1.0 }),
      ];
    }),
    sag,
    soru ? [
      kutu(M, 6.05, W - 2 * M, 0.95, { dolgu: R.lac, r: 0.16, ad: "soru-bandi" }),
      ikon("soru", R.yesil, M + 0.3, 6.05 + 0.24, 0.47),
      yazi(M + 1.0, 6.05, W - 2 * M - 2.3, 0.95, soru, { f: "B", s: 22, b: true, c: R.beyaz, va: "o" }),
      logo(W - M - 0.95, 6.05 + (0.95 - 0.68 * LOGO_ORAN) / 2, 0.68, true),
    ] : logoKose("sol-alt"),
  ], not);
}
sinifSlayti("10–12 Beceriler ve ilk lise yılları", "9", "Kendini keşfet",
  ["Bir kulüp dene.", "Yabancı dile düzenli zaman ayır.", "Keyif aldığın dersleri ve etkinlikleri not et."],
  "Bu ay neyi deneyeceğim?",
  [foto("s11-ogrenci-kulubu", 7.55, 0.6, W - M - 7.55, 5.15, { odak: [0.5, 0.45], alt: "Fotoğraf kulübündeki öğrenciler" })],
  `MELİSA: “Her şeyi şimdiden bilmeniz gerekmiyor. Bu ay daha önce denemediğiniz bir etkinliğe katılın. Sonunda en çok hangi kısmını sevdiğinizi yazın. Belki sahneye çıkmaktan çok organizasyonu planlamak hoşunuza gidecek.”
(11–14. slaytlardan yalnızca salondaki sınıf düzeylerini açın; diğerlerini Slayt Gösterisi > Slaytı Gizle ile gizleyin. Karma grupta toplam üç dakikayı sınıflar arasında paylaştırın.)`,
  { ara: 0.95 });
sinifSlayti("10–12 Beceriler ve ilk lise yılları", "10", "Alanını bilinçli seç",
  ["Sevdiğin ve başarılı olduğun dersleri karşılaştır.", "İlgini çeken iki bölümün derslerine ve giriş koşullarına bak."],
  "Alan seçimim hangi hedeflerimi destekliyor?",
  [
    foto("s12-acik-defter", 7.55, 0.6, W - M - 7.55, 5.15, { odak: [0.55, 0.5], alt: "Ders karşılaştırması için açık defter" }),
    cip(8.0, 4.95, "Bölüm A", { s: 15, b: true, dolgu: R.beyaz, h: 0.46, w: 1.5 }),
    cip(9.7, 4.95, "Bölüm B", { s: 15, b: true, dolgu: R.yesil, h: 0.46, w: 1.5 }),
  ],
  `MELİSA: “Bir alanı seçmeden önce sizi hangi derslerin beklediğini öğrenin. Kariyer envanterlerini ve öğretmenlerinizin gözlemlerini görüşmelerimizde birlikte değerlendirebiliriz. Bir test sonucunun tek başına mesleğinizi belirlemesini beklemeyin.”`,
  { ara: 1.25 });

// 13 — 11. sınıf: haftalık plan grafiği
{
  const x0 = 7.55, w0 = W - M - x0, gunler = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt"];
  const renk = { Ders: R.mavi, Dil: R.yesil, Proje: R.lac };
  const plan = { Pzt: ["Ders", "Dil"], Sal: ["Ders"], Çar: ["Ders", "Dil"], Per: ["Ders"], Cum: ["Ders", "Dil"], Cmt: ["Proje"] };
  const kw = (w0 - 0.5) / 6;
  const sag = [
    foto("s13-haftalik-plan", x0, 0.6, w0, 2.25, { odak: [0.5, 0.45], alt: "Haftalık plan defteri" }),
    kutu(x0, 3.05, w0, 2.7, { dolgu: R.acik, r: 0.16, ad: "plan-kart" }),
    yazi(x0 + 0.25, 3.18, 3, 0.3, "BU HAFTAKİ PLANIM", { f: "B", s: 10.5, b: true, c: R.gri, cs: 1.5 }),
    ...gunler.map((g, i) => {
      const x = x0 + 0.25 + i * kw;
      return [
        yazi(x, 3.55, kw, 0.3, g, { s: 12, b: true, c: R.lac, al: "m" }),
        kutu(x + 0.06, 3.9, kw - 0.12, 1.15, { dolgu: R.beyaz, r: 0.08, ad: "gun" }),
        ...plan[g].map((t, j) => elips(x + kw / 2 - 0.13, 4.05 + j * 0.42, 0.26, 0.26, { dolgu: renk[t], ad: "isaret-" + t })),
      ];
    }),
    ...Object.entries(renk).map(([t, c], i) => [elips(x0 + 0.3 + i * 1.55, 5.27, 0.22, 0.22, { dolgu: c }), yazi(x0 + 0.6 + i * 1.55, 5.18, 1.2, 0.4, t, { s: 14, b: true, c: R.lac, va: "o" })]),
  ];
  sinifSlayti("13–15 Üniversiteye hazırlanırken", "11", "Bugünden ne yapabilirsin?",
    ["Alan derslerini ve AYT konularını sağlam öğren.", "TYT’yi düzenli çalış.", "Dilini geliştir.", "Bir projeye katıl ve üretimlerini portfolyona ekle."],
    "Bu hafta hangi alışkanlığa başlıyorum?", sag,
    `MELİSA: “12. sınıfın takvimi yoğunlaşmadan bu dönemi iyi değerlendirin. Örneğin her hafta bir AYT konu tekrarı ve düzenli dil çalışması planlayın. Bir projede görev alıyorsanız ne yaptığınızı ve ne öğrendiğinizi kaydedin.”`,
    { ms: 20, ara: 0.84, etiket: "Üniversiteye hazırlanırken" });
}

// 14 — 12. sınıf: iki satırlı takvim
{
  const x0 = 7.55, w0 = W - M - x0;
  const sag = [
    foto("s14-takvim-yazan", x0, 0.6, w0, 2.05, { odak: [0.5, 0.5], alt: "Takvime not alan öğrenci" }),
    kutu(x0, 2.9, w0, 3.0, { dolgu: R.acik, r: 0.16, ad: "takvim-kart" }),
    yazi(x0 + 0.25, 3.04, 4, 0.3, "12. SINIF  ·  TEK TAKVİM", { f: "B", s: 10.5, b: true, c: R.gri, cs: 1.5 }),
    ikon("kep", R.mavi, x0 + 0.25, 3.55, 0.4),
    yazi(x0 + 0.78, 3.5, 3.5, 0.5, "TYT ve AYT", { s: 17, b: true, c: R.lac, va: "o" }),
    kutu(x0 + 0.25, 4.08, w0 - 0.5, 0.36, { dolgu: R.mavi, r: 0.18, ad: "serit-yks" }),
    ikon("dil", R.yesilK, x0 + 0.25, 4.7, 0.4),
    yazi(x0 + 0.78, 4.65, 4.0, 0.5, "Dil sınavı ve başvuru hazırlığı", { s: 17, b: true, c: R.lac, va: "o" }),
    kutu(x0 + 0.25, 5.23, (w0 - 0.5) * 0.48, 0.36, { dolgu: R.yesil, r: 0.18, ad: "serit-dil" }),
    kutu(x0 + 0.25 + (w0 - 0.5) * 0.52, 5.23, (w0 - 0.5) * 0.48, 0.36, { dolgu: R.yesilK, r: 0.18, ad: "serit-basvuru" }),
  ];
  sinifSlayti("13–15 Üniversiteye hazırlanırken", "12", "İki takvimi birlikte yönet",
    ["YKS çalışmalarını sürdür.", "Dil hazırlığına devam et.", "Sınav, belge ve başvuru tarihlerini tek takvimde topla."],
    null, sag,
    `MELİSA: “İngilizce bir bölüm ya da yurt dışında eğitim düşünüyorsanız dil koşulunu ne zaman sağlamanız gerektiğine bakın. Her programın son başvuru ve belge teslim tarihini ayrı ayrı yazın. Son günden geriye doğru plan yapın.”
(Takvimde ülkeye özel tarih yok; tarihler programa göre değişir.)`,
    { ara: 1.2, etiket: "Üniversiteye hazırlanırken" });
}

// 15 Diplomanın yanına
ekle("13–15 Üniversiteye hazırlanırken", [
  foto("s15-proje-sunumu", 7.35, 0, W - 7.35, H, { r: 0, odak: [0.6, 0.5], alt: "Projesini sunan öğrenciler" }),
  etiket("Üniversiteye hazırlanırken"),
  baslik("Diplomanın yanına ne ekleyeceksin?", M, 0.88, 6.3, 1.35, { s: 34 }),
  ...[["katman", "Bir proje"], ["canta", "Bir staj"], ["dil", "Bir yabancı dil"], ["kalp", "Bir gönüllülük deneyimi"]].map(([ik, m], i) => {
    const x = M + (i % 2) * 3.2, y = 2.45 + Math.floor(i / 2) * 1.55;
    return [kutu(x, y, 3.0, 1.4, { dolgu: R.acik, r: 0.16, ad: "kart" }), ikon(ik, R.mavi, x + 0.25, y + 0.2, 0.42), yazi(x + 0.25, y + 0.68, 2.6, 0.62, m, { s: 18, b: true, c: R.lac, ls: 0.95 })];
  }),
  yazi(M, 5.62, 6.3, 0.9, "Mezun olduğunda hangi çalışmanı anlatmak isterdin?", { s: 22, i: true, b: true, c: R.mavi, ls: 1.0 }),
  // katlanmış broşür simgesi (son tıklama)
  kutu(M, 6.62, 0.36, 0.5, { dolgu: R.mavi, tik: 1, ad: "brosur-simge-sol" }),
  kutu(M + 0.38, 6.62, 0.36, 0.5, { dolgu: R.tint, cizgi: R.mavi, cizgiK: 1, tik: 1, ad: "brosur-simge-sag" }),
  elips(M + 0.5, 6.74, 0.1, 0.1, { dolgu: R.yesil, tik: 1 }), elips(M + 0.12, 6.88, 0.1, 0.1, { dolgu: R.yesil, tik: 1 }),
  yazi(M + 0.9, 6.62, 4, 0.5, "Broşürünü hazırla", { s: 15, b: true, c: R.mavi, va: "o", tik: 1, ad: "brosur-simge-yazi" }),
], `MELİSA: “Bir mülakatta size ‘Bir ekipte hangi sorunu çözdün?’ diye sorulsa ne anlatırdınız? Üniversite seçerken hangi deneyimleri yaşayabileceğinizi de düşünün. Şimdi o deneyimi dünyanın neresinde yaşamak istediğinize bakalım.”
Sahne: Son tıklamada katlanmış broşür simgesi görünür; öğrencilerden broşürlerini almalarını iste.`);

// 16 Harita
{
  const d = dunyaHaritasi(0.3, 2.22, 8.45, { avrupaCerceve: true });
  const ax = 9.05, ay = 2.62, aw = 3.68;
  const a = avrupaHaritasi(ax, ay, aw, { baslik: "AVRUPA", baslikH: 0.3, kaydir: { 14: [-0.24, 0.14] } });
  const [cx0, cy0, cx1, cy1] = d.cerceve;
  ekle("16–18 Haritayı aç, bir yer seç", [
    d.ogeler,
    cizgi(cx1, cy0 + (cy1 - cy0) / 2, ax - 0.12, ay + 0.6, { renk: R.mavi, k: 1.25, kesik: "nokta", ad: "avrupa-baglanti" }),
    a.ogeler,
    etiket("Broşürü aç"),
    baslik("Dünya senin elinde!", M, 0.88, 7.5, 0.75, { s: 38 }),
    yazi(M, 1.64, 11.5, 0.45, "Sen nerede okumak isterdin? Haritada merak ettiğin bir yeri işaretle.", { s: 19, c: R.murekkep }),
    sure(W - M - 2.55, 0.98, "20 saniye sessizlik"),
    logoKose("sag-alt"),
  ], `MELİSA: “Şimdi broşürünüzü iki yana açın. Elinizde ne var? Bir dünya haritası. Bir an için bütçeyi, sınavları ve yabancı dil seviyenizi bir kenara bırakalım. Dünyanın istediğiniz bir yerinde üniversite okuyabilseydiniz nereyi seçerdiniz? Kaleminizi alın ve işaretleyin. Türkiye de olabilir. Henüz kararsızsanız merak ettiğiniz iki yeri seçin.”
Sahne: 20 saniye sessiz kal. Öğrenciler kalemlerini bıraktığında: “Peki, orada bir sabah derse yetiştiğinizi hiç düşündünüz mü? Gelin, birlikte hayal edelim.”`);
}

// 17 Video
{
  const d = dunyaHaritasi(0, 0, W, { koyu: true, avrupaCerceve: false, pinBoy: 0.3 });
  ekle("16–18 Haritayı aç, bir yer seç", [
    d.ogeler,
    kutu(0, 0, W, H, { dolgu: R.lac, saydam: 0.35, ad: "karartma" }),
    etiket("Video", M, 4.62, R.yesil),
    yazi(M, 4.98, 7.2, 1.45, "Bir dakikada dünya kampüsleri", { f: "B", s: 40, b: true, c: R.beyaz, ls: 0.95, ad: "baslik" }),
    yazi(M, 6.42, 7.6, 0.6, "Dünyanın neresinde bir üniversite sabahına uyanmak isterdin?", { s: 20, c: R.yesil, b: true, va: "o" }),
    elips(10.2, 3.75, 1.5, 1.5, { dolgu: R.yesil, golge: true, ad: "oynat-dugme" }),
    ikon("oynat", R.lac, 10.2 + 0.42, 3.75 + 0.4, 0.7),
    yazi(9.45, 5.35, 3, 0.4, "60 saniye  ·  sesli", { s: 13, b: true, c: R.beyaz, al: "m" }),
    logo(W - M - 0.9, H - 0.4 - 0.9 * LOGO_ORAN, 0.9, true),
  ], `MELİSA: “İzlerken dikkatinizi çeken bir anı aklınızda tutun.”
Sahne: Videoyu tek tıklamayla başlat. Müzik boyunca konuşma. Son kareyi iki saniye tut ve öğrencilere dön.
Video açılmazsa: haritada iki kampüs seç ve “Hangisinde bir gün geçirmek isterdin?” sorusuyla 18. slayta geç.
(Bu kapak, video dosyası hazır olunca aynı slayta yerleştirilecek: 60 sn, tam ekran, sesli, döngü kapalı.)`, { zemin: R.lac });
}

// 18 Heyecan
{
  const mw = 8.3, mx = W - mw - 0.2, my = 1.95;
  const d = dunyaHaritasi(mx, my, mw, { buyuk: ["06", "02", "09", "10"], buyukSol: ["06", "10"], buyukTik: { "06": 1, "02": 1, "09": 1, "10": 1 }, pinBoy: 0.28, istanbulYazi: false });
  ekle("16–18 Haritayı aç, bir yer seç", [
    d.ogeler,
    etiket("Haritaya dön"),
    baslik("O görüntüde seni ne heyecanlandırdı?", M, 0.88, 12, 0.75, { s: 34 }),
    yazi(M, 2.05, 4.3, 3.6, [
      "Bir laboratuvar mı, kampüs hayatı mı, yeni bir şehir mi?",
      "Yeni bir dil, uluslararası bir ekip, farklı bir ülkede staj…",
      [{ m: "Sen hangi deneyimi yaşamak isterdin?", b: true, c: R.mavi }],
    ], { s: 19, c: R.murekkep, ls: 1.0, ps: 12 }),
    ...[["dil", "Dil"], ["para", "Burs"], ["canta", "Staj"], ["ev", "Kampüs yaşamı"]].map(([ik, m], i) => {
      const x = M + [0, 1.45, 2.95, 4.45][i], w = [1.3, 1.35, 1.35, 2.75][i];
      return [kutu(x, 6.35, w, 0.6, { dolgu: R.yesil, r: 0.3, tik: 2 + i, ad: `etiket-${m}` }), ikon(ik, R.lac, x + 0.17, 6.35 + 0.15, 0.3, { tik: 2 + i }), yazi(x + 0.52, 6.35, w - 0.6, 0.6, m, { s: 17, b: true, c: R.lac, va: "o", tik: 2 + i })];
    }),
    sure(8.5, 6.45, "15 saniye yaz"),
    logoKose("sag-ust"),
  ], `MELİSA: “Şimdi yeniden elinizdeki haritaya bakın. Seçiminiz değişti mi? Biri nedenini anlatmak ister mi? Yurt dışında eğitim size başka bir dilde proje yürütme, farklı kültürlerden insanlarla çalışma ve yeni bir şehirde kendi düzeninizi kurma fırsatı verebilir. Broşürünüzün arkasına o şehirde okumak istediğiniz bölümü ve ilk sorunuzu yazın. Örneğin ‘Bu bölümde İngilizce okuyabilir miyim?’ Gelin, o soruların cevaplarını nasıl bulacağımıza bakalım.”
Sahne: 1. tıklama dört şehri büyütür; sonraki tıklamalar “Dil • Burs • Staj • Kampüs yaşamı” etiketlerini açar. Yazmaları için 15 saniye ver.`);
}

// 19 Doğru mu, yanlış mı?
{
  const satirlar = [
    ["Her program IELTS ister.", "Dil koşulunu kontrol et", "dil"],
    ["Yurt dışındaki her üniversite ücretlidir.", "Toplam bütçeyi hesapla", "para"],
    ["Başvuruyu araştırmak için mezuniyeti beklemeliyim.", "Takvimi erken çıkar", "takvim"],
  ];
  ekle("19–21 Hayalden araştırmaya", [
    etiket("Hayalden araştırmaya"),
    baslik("Doğru mu, yanlış mı?", M, 0.88, 7, 0.75, { s: 38 }),
    foto("s19-el-kaldiran", 8.55, 0.42, W - M - 8.55, 1.32, { odak: [0.5, 0.35], alt: "El kaldıran öğrenciler" }),
    cip(M, 1.68, "El kaldırarak oy ver", { s: 15, b: true, h: 0.44, w: 2.6, dolgu: R.yesilT, c: R.yesilK }),
    ...satirlar.map(([ifade, yanit, ik], i) => {
      const y = 2.42 + i * 1.53;
      return [
        kutu(M, y, 7.45, 1.28, { dolgu: R.acik, r: 0.16, tik: i * 2 + 1, ad: `ifade-${i + 1}-zemin` }),
        yazi(M + 0.3, y, 0.6, 1.28, String(i + 1), { f: "B", s: 26, b: true, c: R.mavi, va: "o", tik: i * 2 + 1 }),
        yazi(M + 0.85, y, 6.4, 1.28, `“${ifade}”`, { s: 21, c: R.lac, va: "o", ls: 1.0, tik: i * 2 + 1, ad: `ifade-${i + 1}` }),
        kutu(8.3, y, W - M - 8.3, 1.28, { dolgu: R.lac, r: 0.16, tik: i * 2 + 2, ad: `yanit-${i + 1}-zemin` }),
        kutu(8.55, y + 0.2, 1.25, 0.38, { dolgu: R.beyaz, r: 0.19, tik: i * 2 + 2, ad: `yanit-${i + 1}-etiket` }),
        yazi(8.55, y + 0.2, 1.25, 0.38, "YANLIŞ", { f: "B", s: 11, b: true, c: R.lac, al: "m", va: "o", cs: 1.5, tik: i * 2 + 2 }),
        ikon(ik, R.yesil, 8.55, y + 0.72, 0.36, { tik: i * 2 + 2 }),
        yazi(9.05, y + 0.66, W - M - 9.15, 0.5, yanit, { s: 18, b: true, c: R.beyaz, va: "o", tik: i * 2 + 2, ad: `yanit-${i + 1}` }),
      ];
    }),
  ], `MELİSA: “Her cümle için el kaldırarak oy verelim.” Üçü de genelleme olduğu için yanlış. “Programın eğitim dilini, kabul ettiği belgeleri ve teslim tarihini kontrol ediyoruz. Bazı programlarda dil belgesini daha sonra sunmak mümkün. Öğrenim ücreti alınmayan programlarda da yaşam giderlerini planlıyoruz. Araştırmaya bugünden başlayabiliriz.”
Sahne: Her cümle tıklamayla açılır; oylamadan sonra bir tıklama yanıtını gösterir (cümle, yanıt, cümle, yanıt…).`);
}

// 20 Türkiye'de mi, yurt dışında mı?
{
  const kx = [M, 4.75, 8.85], kw = [4.0, 3.9, W - M - 8.85];
  const satirlar = [["kitap", "Öğrenim ve hazırlık"], ["ev", "Barınma ve yaşam"], ["otobus", "Ulaşım ve sigorta"], ["takvim", "Eğitim süresi"], ["canta", "Staj"], ["kep", "Mezuniyet sonrası seçenekler"]];
  const y0 = 3.42, sh = 0.56;
  ekle("19–21 Hayalden araştırmaya", [
    etiket("Hayalden araştırmaya"),
    baslik("Türkiye’de mi, yurt dışında mı?", M, 0.88, 11, 0.75, { s: 34 }),
    logoKose("sag-ust"),
    yazi(M, 1.65, 3.9, 1.5, "Aynı bölümü iki şehirde karşılaştır.", { s: 20, b: true, c: R.mavi, ls: 1.0 }),
    foto("s20a-istanbul", kx[1], 1.65, kw[1], 1.2, { odak: [0.5, 0.55], alt: "İstanbul" }),
    foto("s20b-amsterdam", kx[2], 1.65, kw[2], 1.2, { odak: [0.5, 0.5], alt: "Yurt dışında bir üniversite şehri" }),
    yazi(kx[1], 2.92, kw[1], 0.42, "Türkiye’de seçtiğim program", { s: 16, b: true, c: R.lac, va: "o" }),
    yazi(kx[2], 2.92, kw[2], 0.42, "Yurt dışında seçtiğim program", { s: 16, b: true, c: R.lac, va: "o" }),
    ...satirlar.map(([ik, m], i) => {
      const y = y0 + i * sh + (i >= 3 ? 0.18 : 0);
      return [
        kutu(M, y + 0.04, W - 2 * M, sh - 0.08, { dolgu: i % 2 ? R.beyaz : R.acik, r: 0.1, ad: "satir" }),
        ikon(ik, R.mavi, M + 0.15, y + 0.13, 0.3),
        yazi(M + 0.6, y, kw[0] - 0.6, sh, m, { s: 15, b: true, c: R.lac, va: "o" }),
        cizgi(kx[1] + 0.15, y + sh - 0.15, kx[1] + kw[1] - 0.2, y + sh - 0.15, { renk: R.cizgi, k: 1.25, kesik: "nokta" }),
        cizgi(kx[2] + 0.15, y + sh - 0.15, kx[2] + kw[2] - 0.2, y + sh - 0.15, { renk: R.cizgi, k: 1.25, kesik: "nokta" }),
      ];
    }),
  ], `MELİSA: “Bir şehirde aile yanında, diğerinde yurtta kaldığınızı düşünün. Bütçeniz nasıl değişir? Her yılın ücretini ve yaşam giderini toplayıp tek seferlik masrafları ekleyelim. Yalnızca kesinleşen bursu düşelim. Ardından eğitimin içeriğine, staja ve mezuniyet sonrası çalışma koşullarına bakalım.”
(Örnek fiyat kullanılacaksa yıl, para birimi ve kaynak ekleyin. Otomatik çalışma hakkı vaat etmeyin.)`);
}

// 21 Başvuru adımları
{
  const adim = [["ara", "Bölüm ve ülke seçimi"], ["hedef", "Kabul koşulları"], ["dil", "Dil ve sınavlar"], ["belge", "Belgeler"], ["kalem", "Başvuru"], ["kep", "Kabul ve kayıt"], ["vize", "Vize ve konaklama"]];
  const cw = 2.78, ara = (W - 2 * M - 4 * cw) / 3, ch = 1.75;
  ekle("19–21 Hayalden araştırmaya", [
    etiket("Hayalden araştırmaya"),
    baslik("Yurt dışında üniversiteye nasıl başvurulur?", M, 0.88, 11, 0.75, { s: 32 }),
    logoKose("sag-ust"),
    cizgi(M + cw / 2, 2.05 + 0.5, W - M - cw / 2, 2.05 + 0.5, { renk: R.mavi, k: 2, kesik: "nokta" }),
    cizgi(M + cw / 2, 4.3 + 0.5, M + 2 * (cw + ara) + cw / 2, 4.3 + 0.5, { renk: R.mavi, k: 2, kesik: "nokta" }),
    ...adim.map(([ik, m], i) => {
      const x = M + (i % 4) * (cw + ara), y = i < 4 ? 2.05 : 4.3;
      return [
        kutu(x, y + 0.25, cw, ch, { dolgu: i === 6 ? R.yesilT : R.acik, r: 0.16, ad: `adim-${i + 1}-kart` }),
        elips(x + 0.22, y, 0.62, 0.62, { dolgu: R.mavi, cizgi: R.beyaz, cizgiK: 3, ad: `adim-${i + 1}-no-zemin` }),
        yazi(x + 0.22, y, 0.62, 0.62, String(i + 1), { f: "B", s: 17, b: true, c: R.beyaz, al: "m", va: "o" }),
        ikon(ik, R.mavi, x + cw - 0.72, y + 0.45, 0.42),
        yazi(x + 0.25, y + 0.95, cw - 0.4, 0.95, m, { s: 18, b: true, c: R.lac, va: "o", ls: 1.0 }),
      ];
    }),
    foto("s21-basvuru-laptop", M + 3 * (cw + ara), 4.3 + 0.25, cw, ch, { odak: [0.5, 0.45], alt: "Bilgisayardan başvuru yapan öğrenci" }),
    yazi(M, 6.45, W - 2 * M, 0.5, [[{ m: "Resmî program sayfasında üç şeyi not et:  ", b: true, c: R.mavi }, { m: "Kimler başvurabilir?  ·  Hangi belgeler isteniyor?  ·  Son gün ne zaman?" }]], { s: 16, c: R.lac, va: "o" }),
  ], `MELİSA: “Bir programın resmî sayfasını açıp üç şeyi not edin. Kimler başvurabiliyor, hangi belgeler isteniyor ve son gün ne zaman? Diploma, not dökümü ve dil belgesi istenebilir. Çeviri ve sınav sonucu için gereken zamanı da takvime ekleyin.”
Not: Başvuru, kayıt ve vize takvimleri ülkeye göre değişebilir.`);
}

// 22 SANSE ile nasıl ilerliyoruz?
{
  const cw = 3.75, ara = (W - 2 * M - 3 * cw) / 2, yr = 4.82;
  const duraklar = [["s22a-gorusme", "Tanışma ve kariyer envanterleri", [0.5, 0.45]], ["s22b-takvim", "Bölüm, ülke ve üniversite araştırması", [0.5, 0.5]], ["s22c-universite", "Kişisel takvim, başvuru takibi ve kabul sonrası hazırlık", [0.5, 0.4]]];
  ekle("22–24 Kapanış ve görüşme daveti", [
    etiket("Kapanış"),
    baslik("SANSE ile nasıl ilerliyoruz?", M, 0.88, 10, 0.75, { s: 34 }),
    logoKose("sag-ust"),
    cizgi(M + cw / 2, yr, W - M - cw / 2, yr, { renk: R.mavi, k: 2.5, kesik: "nokta", ad: "rota" }),
    ...duraklar.map(([f, m, od], i) => {
      const x = M + i * (cw + ara), xc = x + cw / 2;
      return [
        foto(f, x, 1.88, cw, 2.42, { odak: od }),
        elips(xc - 0.25, yr - 0.25, 0.5, 0.5, { dolgu: R.beyaz, cizgi: R.mavi, cizgiK: 2.25, ad: `durak-${i + 1}` }),
        yazi(xc - 0.25, yr - 0.25, 0.5, 0.5, String(i + 1), { f: "B", s: 13, b: true, c: R.mavi, al: "m", va: "o" }),
        elips(xc - 0.36, yr - 0.36, 0.72, 0.72, { dolgu: R.yesil, cizgi: R.beyaz, cizgiK: 3, golge: true, tik: i + 1, ad: `isaret-${i + 1}` }),
        ikon("pin", R.lac, xc - 0.19, yr - 0.2, 0.38, { tik: i + 1 }),
        yazi(x, 5.42, cw, 1.3, m, { s: 20, b: true, c: R.lac, al: "m", ls: 1.0 }),
      ];
    }),
  ], `MELİSA: “Önce sizi dinliyoruz. İlgi alanlarınızı, güçlü yönlerinizi ve beklentilerinizi görüşmelerimizde ele alıyoruz. İhtiyaç duyduğumuzda kariyer envanterlerinden yararlanıyoruz. Ailenizle birlikte seçenekleri ve bütçeyi konuşuyor, başvurudan sonraki adımları da planlıyoruz.”
Sahne: Yeşil işaret tıklamayla üç durakta ilerler.`);
}

// 23 Bu hafta ilk adım
istek.qr.push({ veri: QR_ADRES, hedef: path.join(HAZIR, "qr-gorusme.png") });
ekle("22–24 Kapanış ve görüşme daveti", [
  foto("s23-telefon-ogrenci", 9.95, 0, W - 9.95, H, { r: 0, odak: [0.5, 0.5], alt: "Telefonuna bakan öğrenci" }),
  kutu(6.55, 1.3, 3.0, 3.95, { dolgu: R.beyaz, cizgi: R.cizgi, r: 0.22, golge: true, ad: "qr-kart" }),
  { tur: "resim", x: 6.75, y: 1.5, w: 2.6, h: 2.6, dosya: path.join(HAZIR, "qr-gorusme.png"), ad: "qr-kod", alt: "Ücretsiz ön görüşme QR kodu" },
  yazi(6.55, 4.25, 3.0, 0.45, "Ücretsiz ön görüşme", { f: "B", s: 16, b: true, c: R.lac, al: "m" }),
  yazi(6.55, 4.68, 3.0, 0.4, "sansekariyer.com/tr", { s: 12, c: R.gri, al: "m" }),
  etiket("Kapanış"),
  baslik("Bu hafta ilk adımın ne olacak?", M, 0.88, 5.7, 1.35, { s: 34 }),
  ...[["kalem", "Broşürüne bir adım ve tarih yaz."], ["telefon", "Ücretsiz ön görüşme için QR kodu okut."], ["ekip", "Dilersen ailenle birlikte katılabilirsin."]].map(([ik, m], i) => {
    const y = 2.62 + i * 1.12;
    return [ikonDaire(ik, M, y, 0.78), yazi(M + 1.0, y - 0.05, 4.75, 0.88, m, { s: 21, c: R.lac, va: "o", ls: 1.0 })];
  }),
  sure(M, 6.15, "20 saniye"),
], `MELİSA: “Şu an aklınızda bir ülke olmayabilir. Belki iki bölüm arasında kaldınız. Bu hafta yapabileceğiniz tek bir şey yazın. Örneğin cuma günü iki bölümün ders planını karşılaştıracağım. Birlikte değerlendirmek isterseniz görüşmeye ilk sorunuzu getirin.”
Sahne: Öğrencilere 20 saniye tanı. Telefon kullanılamıyorsa kodu evde aileleriyle açabileceklerini söyle.
(QR kod şimdilik sansekariyer.com/tr adresini açıyor; onaylı görüşme formu bağlantısı gelince broşürle birlikte değiştirilecek.)`);

// 24 Kapanış
{
  const d = dunyaHaritasi(2.2, 0.55, W - 2.2, { koyu: true, pinBoy: 0.3 });
  ekle("22–24 Kapanış ve görüşme daveti", [
    d.ogeler,
    logo(M, 0.55, 1.55, true),
    yazi(M, 2.95, 6.6, 1.0, "Dünya senin elinde.", { f: "B", s: 46, b: true, c: R.beyaz, ad: "baslik" }),
    yazi(M, 4.05, 5.6, 1.0, "Bugün haritada işaretlediğin yer, birkaç yıl sonra eğitim aldığın şehir olabilir.", { s: 20, c: "DCE6F2", ls: 1.0 }),
    yazi(M, 5.12, 6.2, 0.5, "Hayalin nerede olursa olsun, SANSE yanında.", { s: 20, b: true, c: R.yesil }),
    kutu(10.15, 4.45, 2.58, 2.65, { dolgu: R.beyaz, r: 0.18, ad: "qr-kart" }),
    { tur: "resim", x: 10.39, y: 4.6, w: 2.1, h: 2.1, dosya: path.join(HAZIR, "qr-gorusme.png"), ad: "qr-kod", alt: "Ücretsiz ön görüşme QR kodu" },
    yazi(10.15, 6.66, 2.58, 0.34, "Ücretsiz ön görüşme", { s: 12, b: true, c: R.lac, al: "m" }),
    cip(M, 6.35, "Sorular", { s: 16, b: true, h: 0.5, w: 1.6, dolgu: R.yesil }),
  ], `MELİSA: “Başta size on yıl sonraki sıradan bir salı gününü sormuştum. O güne dair bugün yeni bir ayrıntı keşfettiniz mi? Her şeyi bugün kararlaştırmanız gerekmiyor. Elinizde bir harita, aklınızda bir soru var. Şimdi nereden başlayacağınızı birlikte konuşabiliriz. Kim sormak ister?”
Sahne: Harita, logo ve QR kod ekranda kalır. Müzik kapalı. Sorulara 10 dakika ayır. Öğrencinin kişisel bilgilerini topluluk önünde isteme.`, { zemin: R.lac });
}

module.exports = { slaytlar: S, istek, HAZIR, R };
