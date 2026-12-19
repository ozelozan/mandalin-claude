# YDS Academy Gaziosmanpaşa — Bursluluk A5 broşür (ön + arka)

19 Aralık 2026. GOP Fen Bilimleri bursluluk broşürünün (`marka/GOP Fen Bilimleri/bursluluk-2027-ocak/brosur-a5`) aynı düzeni; YDS sarı (#FFCD00) – siyah renkleri.

- Ölçü: A5 148x210 mm + 2 mm taşma = 152x214 mm. Yazılar kesimden en az 6 mm içeride.
- Baskı: `cikti/YDS_bursluluk_brosur_A5_baski.pdf` (2 sayfa). Önizlemeler 300 dpi PNG.
- Ön yüz: Ozan'ın 4:5 bursluluk görseli (`girdi/on-orijinal.jpg`, 300 dpi). `kaynak/on_a5.py` görseli 149 mm'ye indirir (yan 1,5 mm taşmada kalır, soldaki karekod/yazı kesimden ≥6 mm), üste 12 mm düz sarı ekler, beyaz iletişim bandını kalan beyaz alanda dikey ortalar → `girdi/on-a5.png` (300 dpi). İçerik değiştirilmedi.
- Arka yüz: YDS logosu (PDF'ten vektör SVG), "Dünyaya açılan yolda / güçlü İngilizce", tanıtım metni, bina fotoğrafı (yalnız YDS tabelası; alttaki başka kurum afişleri kadraj dışı, ~135 dpi), danışma + Atatürk köşesi (GOP broşüründeki ortak alan fotoğrafları), 6 madde, siyah panelde karekod + iletişim.
- 6 madde tabeladan ve ön görselden alındı: YKS Dil, YDS/YÖKDİL, Genel İngilizce, Kids, Yurt dışı eğitim, Cambridge English yetkili sınav merkezi. Alt yazılar ("11-12. sınıf YDT hazırlık", "Danışmanlık desteği" vb.) teyit edilmeli.
- Karekod: Ozan'ın SVG'si aynen (adres `https://1.yds.li/149RD?ref=qrcode`), okutma testi geçti.
- Telefon/adres ön görseldeki gibi: 0 (535) 103 61 65 · Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5 Gaziosmanpaşa Meydan. Web adresi bilinmediği için yazılmadı.
- Kaynak: `kaynak/on_a5.py` → `kaynak/brosur.js` (Node + playwright-core + @fontsource/urbanist).

## v2 (19 Aralık 2026)
- Ozan: bina fotoğrafı tam görünsün. Kolaj 58 mm genişlikte dikey kareye çevrildi (60 mm yükseklik), bina tabeladan zemine kadar görünüyor; sağda danışma + Atatürk köşesi.
- Tam binada Justenglish / English Time / Çocuk İngilizcesi afişleri de görünüyor (aynı binadaki başka kurumlar). Sağ kenardaki Çağdaş Bilgi dikey tabelası kadraj dışı.
- Bloklar arası boşluk 4,9 mm eşit. Eski tabela kırpımlı arka yüz: `cikti/alternatif/YDS_arka_v1-tabela-kirpim.png`.
- "GAZİOSMANPAŞA MEYDAN" etiketi tabelanın üstünden fotoğrafın altına (sokak seviyesi) alındı.
