// Tek slayt tanımından iki çıktı: düzenlenebilir PPTX (pptxgenjs) ve HTML (Chromium ile PDF/PNG).
// Öğeler inç cinsinden. Tür: kutu | elips | yazi | resim | cizgi
// Ortak alanlar: ad (nesne adı), tik (tıklamayla görünme sırası, 1..n)
const fs = require("fs");
const path = require("path");
const PptxGenJS = require("pptxgenjs");

const W = 13.333, H = 7.5;

// ---------- PPTX ----------
function pptxYaz(slaytlar, tema, dosya) {
  const pres = new PptxGenJS();
  pres.layout = "LAYOUT_WIDE";
  pres.title = tema.baslik;
  pres.author = "SANSE Global Education &amp; Career";
  pres.company = "SANSE Global Education &amp; Career";
  pres.theme = { headFontFace: tema.fBaslik, bodyFontFace: tema.fGovde };
  let sonBolum = null;
  slaytlar.forEach((s, si) => {
    if (s.bolum !== sonBolum) { pres.addSection({ title: s.bolum }); sonBolum = s.bolum; }
    const sl = pres.addSlide({ sectionTitle: s.bolum });
    sl.background = { color: s.zemin || "FFFFFF" };
    let sayac = 0;
    for (const o of s.ogeler) {
      sayac++;
      const ad = (o.tik ? `k${o.tik}_` : "") + (o.ad || `${o.tur}${sayac}`);
      if (o.tur === "kutu" || o.tur === "elips") {
        const sekil = o.tur === "elips" ? pres.ShapeType.ellipse : (o.r ? pres.ShapeType.roundRect : pres.ShapeType.rect);
        const op = { x: o.x, y: o.y, w: o.w, h: o.h, objectName: ad };
        op.fill = o.dolgu ? { color: o.dolgu, transparency: o.saydam ? Math.round(o.saydam * 100) : 0 } : { type: "none" };
        op.line = o.cizgi ? { color: o.cizgi, width: o.cizgiK || 1, dashType: o.kesik ? "dash" : "solid" } : { type: "none" };
        if (o.r && o.tur === "kutu") op.rectRadius = Math.min(o.r, Math.min(o.w, o.h) / 2);
        if (o.golge) op.shadow = { type: "outer", color: "0E2D5C", opacity: 0.16, blur: 10, offset: 3, angle: 90 };
        sl.addShape(sekil, op);
      } else if (o.tur === "cizgi") {
        sl.addShape(pres.ShapeType.line, {
          x: Math.min(o.x1, o.x2), y: Math.min(o.y1, o.y2), w: Math.abs(o.x2 - o.x1) || 0.0001, h: Math.abs(o.y2 - o.y1) || 0.0001,
          flipV: (o.y2 < o.y1) !== (o.x2 < o.x1) && o.x1 !== o.x2 && o.y1 !== o.y2,
          line: { color: o.renk, width: o.k || 1.5, dashType: o.kesik ? (o.kesik === "nokta" ? "sysDot" : "dash") : "solid" }, objectName: ad,
        });
      } else if (o.tur === "resim") {
        sl.addImage({ path: o.dosya, x: o.x, y: o.y, w: o.w, h: o.h, objectName: ad, altText: o.alt || "" });
      } else if (o.tur === "yazi") {
        const paragraflar = Array.isArray(o.p) ? o.p : [o.p];
        const parcalar = [];
        paragraflar.forEach((par, pi) => {
          const kosular = typeof par === "string" ? [{ m: par }] : par;
          kosular.forEach((k, ki) => {
            const son = ki === kosular.length - 1;
            parcalar.push({
              text: k.m,
              options: {
                color: k.c || o.c, bold: k.b !== undefined ? k.b : !!o.b, italic: !!(k.i || o.i),
                fontSize: k.s || o.s, fontFace: (k.f || o.f) === "B" ? tema.fBaslik : tema.fGovde,
                charSpacing: k.cs !== undefined ? k.cs : o.cs,
                breakLine: son && pi < paragraflar.length - 1,
                paraSpaceAfter: o.ps || 0,
              },
            });
          });
        });
        const op = {
          x: o.x, y: o.y, w: o.w, h: o.h, margin: o.ic ? o.ic.map(v => v * 72) : 0, valign: { u: "top", o: "middle", a: "bottom" }[o.va || "u"],
          align: { s: "left", m: "center", g: "right" }[o.al || "s"], lineSpacingMultiple: o.ls || 1.1, isTextBox: true, objectName: ad,
          fit: "none", wrap: true,
        };
        if (o.dolgu) { op.fill = { color: o.dolgu }; }
        if (o.r && o.dolgu) { op.shape = pres.ShapeType.roundRect; op.rectRadius = Math.min(o.r, Math.min(o.w, o.h) / 2); }
        sl.addText(parcalar, op);
      }
    }
    if (s.not) sl.addNotes(s.not);
  });
  return pres.writeFile({ fileName: dosya });
}

// ---------- HTML ----------
const esc = t => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const hex = (c, a) => {
  if (a === undefined || a === 0) return "#" + c;
  const n = parseInt(c, 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${(1 - a).toFixed(3)})`;
};

function htmlYaz(slaytlar, tema, dosya, fontKlasoru) {
  const fx = path.relative(path.dirname(dosya), fontKlasoru);
  let h = `<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>${esc(tema.baslik)}</title><style>
@font-face{font-family:"Montserrat";src:url("${fx}/Montserrat-VF.ttf");font-weight:100 900}
@font-face{font-family:"Open Sans";src:url("${fx}/OpenSans-VF.ttf");font-weight:300 800}
@page{size:${W}in ${H}in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#888}
.s{position:relative;width:${W}in;height:${H}in;overflow:hidden;page-break-after:always;break-after:page;background:#fff}
.s>*{position:absolute}
.y{display:flex;flex-direction:column;overflow:visible;white-space:pre-wrap;overflow-wrap:break-word;-webkit-font-smoothing:antialiased;font-kerning:normal}
.y p{margin:0}
@media screen{.s{margin:0 auto 20px}}
</style></head><body>\n`;
  for (const s of slaytlar) {
    h += `<section class="s" style="background:#${s.zemin || "FFFFFF"}">\n`;
    for (const o of s.ogeler) {
      const kon = `left:${o.x}in;top:${o.y}in;width:${o.w}in;height:${o.h}in;`;
      if (o.tur === "kutu" || o.tur === "elips") {
        const rad = o.tur === "elips" ? "50%" : (o.r ? `${Math.min(o.r, Math.min(o.w, o.h) / 2)}in` : "0");
        const dolgu = o.dolgu ? `background:${hex(o.dolgu, o.saydam)};` : "";
        const cz = o.cizgi ? `border:${(o.cizgiK || 1)}pt ${o.kesik ? "dashed" : "solid"} #${o.cizgi};` : "";
        const gl = o.golge ? "box-shadow:0 0.04in 0.14in rgba(14,45,92,.16);" : "";
        h += `<div style="${kon}${dolgu}${cz}${gl}border-radius:${rad}"></div>\n`;
      } else if (o.tur === "cizgi") {
        const x = Math.min(o.x1, o.x2), y = Math.min(o.y1, o.y2), w = Math.abs(o.x2 - o.x1), hh = Math.abs(o.y2 - o.y1);
        const ters = (o.y2 < o.y1) !== (o.x2 < o.x1);
        const dash = o.kesik ? (o.kesik === "nokta" ? `stroke-dasharray="${(o.k || 1.5)} ${(o.k || 1.5) * 2}"` : `stroke-dasharray="${(o.k || 1.5) * 4} ${(o.k || 1.5) * 3}"`) : "";
        h += `<svg style="left:${x}in;top:${y}in;width:${Math.max(w, 0.01)}in;height:${Math.max(hh, 0.01)}in;overflow:visible" viewBox="0 0 ${Math.max(w, 0.01) * 72} ${Math.max(hh, 0.01) * 72}"><line x1="0" y1="${ters ? hh * 72 : 0}" x2="${w * 72}" y2="${ters ? 0 : hh * 72}" stroke="#${o.renk}" stroke-width="${o.k || 1.5}" ${dash} stroke-linecap="${o.kesik === "nokta" ? "round" : "butt"}"/></svg>\n`;
      } else if (o.tur === "resim") {
        h += `<img src="${path.relative(path.dirname(dosya), o.dosya)}" style="${kon}">\n`;
      } else if (o.tur === "yazi") {
        const paragraflar = Array.isArray(o.p) ? o.p : [o.p];
        const jc = { u: "flex-start", o: "center", a: "flex-end" }[o.va || "u"];
        const al = { s: "left", m: "center", g: "right" }[o.al || "s"];
        const pad = o.ic ? `padding:${o.ic.map(v => v + "in").join(" ")};` : "";
        const dolgu = o.dolgu ? `background:#${o.dolgu};` : "";
        const rad = o.r && o.dolgu ? `border-radius:${Math.min(o.r, Math.min(o.w, o.h) / 2)}in;` : "";
        let ic = "";
        paragraflar.forEach((par, pi) => {
          const kosular = typeof par === "string" ? [{ m: par }] : par;
          const mb = pi < paragraflar.length - 1 && o.ps ? `margin-bottom:${o.ps}pt;` : "";
          ic += `<p style="${mb}">` + kosular.map(k => {
            const f = (k.f || o.f) === "B" ? "Montserrat" : "Open Sans";
            const b = (k.b !== undefined ? k.b : o.b) ? 700 : ((k.f || o.f) === "B" ? 500 : 400);
            const cs = (k.cs !== undefined ? k.cs : o.cs) ? `letter-spacing:${k.cs !== undefined ? k.cs : o.cs}pt;` : "";
            return `<span style="font-family:'${f}';font-weight:${b};font-size:${k.s || o.s}pt;color:#${k.c || o.c};${(k.i || o.i) ? "font-style:italic;" : ""}${cs}">${esc(k.m)}</span>`;
          }).join("") + `</p>`;
        });
        h += `<div class="y" style="${kon}${pad}${dolgu}${rad}justify-content:${jc};text-align:${al};line-height:${((o.ls || 1.1) * (o.f === "B" ? 1.22 : 1.36)).toFixed(3)}">${ic}</div>\n`;
      }
    }
    h += `</section>\n`;
  }
  h += `</body></html>\n`;
  fs.writeFileSync(dosya, h);
}

module.exports = { pptxYaz, htmlYaz, W, H };
