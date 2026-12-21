# SANSE · "Dünya senin elinde" seminer paketi

Okul seminerleri için üç bağlantılı iş: **sunum** (hazır), **60 sn video** ve **A4→A5 broşür** (sırada).
İçerik kaynağı: `girdi/SANSE dünya senin elinde tasarım ekibine notlar.docx`.

## Ortak parçalar (`ortak/`)
- `kaynak/universiteler.json` — 16 üniversite; numaralar broşür, ekran ve videoda aynı (01–10 videoda, 11–16 yalnız haritada).
- `kaynak/harita.js` → `harita/*.svg` + `konumlar.json`; `kaynak/png-al.sh` → saydam PNG. Açık ve koyu (`-koyu`) zemin, Avrupa yakın plan.
- `fontlar/` — Montserrat ve Open Sans (OFL). **Sunumu açacak bilgisayarda ikisi de kurulu olmalı**; yoksa PowerPoint başka yazı tipi kullanır, PDF etkilenmez.
- `sanse-logo.png` — onaylı logo.

## Sunum (`sunum/`)
- Çıktı: `cikti/sanse-seminer-sunum.pptx` (düzenlenebilir, tıklamalı animasyonlu, konuşmacı notlu) ve `cikti/sanse-seminer-sunum.pdf`.
- Yeniden üretmek: `cd sunum/kaynak && npm install && node uret.js --onizleme` (Node, Python + Pillow/PyMuPDF/segno, Chromium gerekir).
- Slayt içeriği `kaynak/slaytlar.js`, fotoğraflar `gorseller/` (Pexels, ticari kullanım serbest; kimlikler `kaynak/gorsel-listesi.txt`).
- 11–14. slaytlar (sınıf sınıf) süre kısaysa PowerPoint'te "Slaydı gizle" ile atlanabilir.
- Her okul için 1. slayttaki "Okul adı • Tarih" etiketi güncellenir.

## Geçici olanlar
- 3. slayt portresi videodan alınmış geçici kare (`s03-melisa-gecici.jpg`) → onaylı portre gelince aynı adla değiştir.
- QR kod şimdilik `https://sansekariyer.com/tr/` adresine gidiyor → ön görüşme formu bağlantısı gelince `slaytlar.js` içinde `QR_ADRES` değişir.
- 17. slayt video kapağı; video bitince slayta gömülecek.
