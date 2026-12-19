# GOP Fen Bilimleri — Maarif Deneme Kulübü (ön) + LGS Premium Lig (arka) A5 broşür

19 Aralık 2026.

- Ölçü: A5 148x210 mm + 2 mm taşma = 152x214 mm. Yazılar kesimden en az 6 mm içeride.
- Baskı: `cikti/GOP_maarif-premium-lig_brosur_A5_baski.pdf` (2 sayfa, fontlar gömülü). Önizlemeler 300 dpi PNG.
- Ön yüz (`kaynak/on.js`): Instagram Maarif postunun (seri 1, GOP_01 v4) A5 uyarlaması. ChatGPT zemini (`girdi/maarif-zemin.png`, 1080 px ≈ 180 dpi) üstte 10 mm krem uzatılarak A5 oranına getirildi (`girdi/maarif-zemin-a5.png`). Hap, 4 madde (Seçkin Yayınlar dahil), veli notu ve logo bandı vektör; bloklar arası 5,6 mm eşit.
- Arka yüz (`kaynak/brosur.py`): Ozan'ın Illustrator dosyası `girdi/premium-lig.ai` (1. artboard, post 1080x1350) vektör olarak yerleştirildi. Düz renkli satırlardan üç parçaya kesildi (başlık 0-440 / ızgara+kupa 440-1190 / logo bandı 1190-1350 pt), üste 7 mm ve başlık-ızgara arasına 10 mm turuncu eklendi, logo bandı uzayan koyu alanda ortalandı. Hiçbir öğe yeniden çizilmedi; yayınevi logoları AI'daki yüksek çözünürlüklü görseller.
- Üretim: `node kaynak/on.js` → `python kaynak/brosur.py`.

## v2 (19 Aralık 2026) — adres + web
- İki yüzün alt bandına ince hardal çizgi + "Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5 · Gaziosmanpaşa / İstanbul | gopfenbilimleri.com" satırı eklendi (vektör). Satır kesimden ~8 mm içeride.
- Yer açmak için: ön yüzde üst krem 10→6 mm (`kaynak/zemin_a5.py`), bloklar arası 4,4 mm eşit, bant 181 mm'den başlıyor; arka yüzde üst/ara turuncu 4/7 mm, AI logo bandı düz kenarları kırpılarak (1210-1328 pt) yerleştirildi, adres şeridi altında.
