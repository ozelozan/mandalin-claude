// SANSE seminer ortak dünya haritası: kara zemini (SVG) + noktaların piksel konumu (JSON).
// Sunum, video ve broşür aynı izdüşümü ve aynı numaraları kullanır.
// Kullanım: node harita.js  ->  ../harita/*.svg + ../harita/konumlar.json
const fs = require("fs");
const path = require("path");
const d3 = require("d3-geo");
const topo = require("topojson-client");

const OUT = path.join(__dirname, "..", "harita");
fs.mkdirSync(OUT, { recursive: true });
const U = JSON.parse(fs.readFileSync(path.join(__dirname, "universiteler.json"), "utf8"));
const world50 = require("world-atlas/countries-50m.json");
const ulkeler = topo.feature(world50, world50.objects.countries);
const sinirlar = topo.mesh(world50, world50.objects.countries, (a, b) => a !== b);
const kara = topo.feature(world50, world50.objects.land);

// Görünümler: ad, boyut (px), izdüşüm, kapsanacak kutu
const GORUNUM = {
  // 16:9 tam ekran dünya (sunum 16/17/18, video)
  dunya: { w: 3840, h: 2160, proj: () => d3.geoEqualEarth().rotate([-12, 0]),
           kutu: [[-128, 72], [160, -46]], pay: [120, 120, 120, 120] },
  // Avrupa detay
  avrupa: { w: 2000, h: 1600, proj: () => d3.geoAzimuthalEqualArea().rotate([-10, -49]),
            kutu: [[-7, 61.3], [30.5, 39.6]], pay: [60, 60, 60, 60] },
};

function kutuOzelligi([[lon0, lat0], [lon1, lat1]]) {
  const pts = [];
  for (let i = 0; i <= 40; i++) {
    const lon = lon0 + (lon1 - lon0) * i / 40;
    pts.push([lon, lat0], [lon, lat1]);
  }
  for (let i = 0; i <= 40; i++) {
    const lat = lat0 + (lat1 - lat0) * i / 40;
    pts.push([lon0, lat], [lon1, lat]);
  }
  return { type: "MultiPoint", coordinates: pts };
}

const PALET = {
  "": { kara: "#D9E6F4", sinir: "#FFFFFF", ag: "#E6EEF7", turkiye: "#C9E08A" },        // açık zemin (sunum, broşür)
  "-koyu": { kara: "#1C467F", sinir: "#0E2D5C", ag: "#163A6B", turkiye: "#AAD03E" },   // lacivert zemin (kapanış, video)
};

const konumlar = {};
for (const [ad, g] of Object.entries(GORUNUM)) {
  const p = g.proj().fitExtent([[g.pay[3], g.pay[0]], [g.w - g.pay[1], g.h - g.pay[2]]], kutuOzelligi(g.kutu));
  const yol = d3.geoPath(p);
  const ag = d3.geoGraticule().step([15, 15])();
  const tr = ulkeler.features.find(f => f.id === "792");
  for (const [ek, RENK] of Object.entries(PALET)) {
    let svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${g.w}" height="${g.h}" viewBox="0 0 ${g.w} ${g.h}">\n`;
    svg += `<g id="ag"><path d="${yol(ag)}" fill="none" stroke="${RENK.ag}" stroke-width="${g.w / 1600}"/></g>\n`;
    svg += `<g id="kara"><path d="${yol(kara)}" fill="${RENK.kara}"/></g>\n`;
    svg += `<g id="turkiye"><path d="${yol(tr)}" fill="${RENK.turkiye}"/></g>\n`;
    svg += `<g id="sinirlar"><path d="${yol(sinirlar)}" fill="none" stroke="${RENK.sinir}" stroke-width="${g.w / 1400}" stroke-linejoin="round"/></g>\n`;
    svg += `</svg>\n`;
    fs.writeFileSync(path.join(OUT, `${ad}-zemin${ek}.svg`), svg);
  }
  const k = { w: g.w, h: g.h, noktalar: {} };
  for (const u of U.liste) { const [x, y] = p([u.lon, u.lat]); k.noktalar[u.no] = [+x.toFixed(1), +y.toFixed(1)]; }
  const [ix, iy] = p([U.istanbul.lon, U.istanbul.lat]); k.istanbul = [+ix.toFixed(1), +iy.toFixed(1)];
  // Avrupa kutusunun dünya haritasındaki çerçevesi
  if (ad === "dunya") {
    const b = yol.bounds(kutuOzelligi(GORUNUM.avrupa.kutu));
    k.avrupaCercevesi = b.flat().map(v => +v.toFixed(1));
  }
  konumlar[ad] = k;
}
fs.writeFileSync(path.join(OUT, "konumlar.json"), JSON.stringify(konumlar, null, 1));
console.log("tamam:", Object.keys(konumlar).join(", "));
