// SANSE seminer sunumu üretimi.
// Kullanım: node uret.js            -> cikti/sanse-seminer-sunum.pptx + .pdf (+ onizleme/ PNG)
//           node uret.js --onizleme -> ayrıca slayt PNG'leri (kontrol için)
const { execFileSync } = require("child_process");
const fs = require("fs");
const path = require("path");
const { pptxYaz, htmlYaz } = require("./motor");
const { slaytlar, istek, HAZIR } = require("./slaytlar");

const KOK = path.join(__dirname, "..");
const CIKTI = path.join(KOK, "cikti");
fs.mkdirSync(CIKTI, { recursive: true });
const PY = process.env.PY || path.join(process.env.HOME, "tools/venv-img/bin/python");
const CHROME = process.env.CHROMIUM || path.join(process.env.HOME, "tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium");
const AD = "sanse-seminer-sunum";

(async () => {
  // 1) görseller
  const ij = path.join(HAZIR, "istek.json");
  fs.writeFileSync(ij, JSON.stringify(istek));
  console.log(execFileSync(PY, [path.join(__dirname, "gorsel.py"), ij]).toString().trim());

  // 2) PPTX + animasyon
  const pptx = path.join(CIKTI, AD + ".pptx");
  await pptxYaz(slaytlar, { baslik: "Dünya senin elinde! — SANSE okul semineri", fBaslik: "Montserrat", fGovde: "Open Sans" }, pptx);
  console.log(execFileSync("python3", [path.join(__dirname, "animasyon.py"), pptx]).toString().trim());

  // 3) HTML -> PDF (Chromium)
  const html = path.join(HAZIR, AD + ".html");
  htmlYaz(slaytlar, { baslik: "Dünya senin elinde! — SANSE okul semineri" }, html, path.join(KOK, "..", "ortak", "fontlar"));
  const pdf = path.join(CIKTI, AD + ".pdf");
  execFileSync(CHROME, ["--headless=old", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf-no-header", "--virtual-time-budget=8000",
    `--print-to-pdf=${pdf}`, "file://" + html], { stdio: "ignore" });
  console.log("pdf:", pdf, (fs.statSync(pdf).size / 1e6).toFixed(1) + " MB");
  console.log("pptx:", pptx, (fs.statSync(pptx).size / 1e6).toFixed(1) + " MB");

  // 4) önizleme PNG (kontrol için)
  if (process.argv.includes("--onizleme")) {
    const od = path.join(HAZIR, "onizleme");
    fs.mkdirSync(od, { recursive: true });
    execFileSync(PY, ["-c", `
import fitz,sys
d=fitz.open(sys.argv[1])
for i,p in enumerate(d):
    p.get_pixmap(dpi=110).save(sys.argv[2]+f"/s{i+1:02d}.png")
print(len(d),"sayfa")`, pdf, od]);
    console.log("önizleme:", od);
  }
})().catch(e => { console.error(e); process.exit(1); });
