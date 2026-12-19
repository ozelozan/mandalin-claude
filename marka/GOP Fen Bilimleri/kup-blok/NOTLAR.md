# GOP Fen Bilimleri — küp blok (dış kutu + bloknot sayfası)

19 Aralık 2026. Ozan'ın örnek şablonu (`girdi/kup-blok-sablon.ai`, Otorite tasarımı) bıçak/kırım çizgileri birebir korunarak, karton dosyayla aynı içerik ve kimlikle uyarlandı.

## Dış kutu (80x80x80 mm küp, artboard 356x336 mm)
- 1. yüz: kömür kart, silik G, ters dikey logo, "Hedefe giden yolda premium eğitim".
- 2. yüz (ön): krem, renkli dikey logo, 0535 103 61 65, gopfenbilimleri.com, köşede hedef halkaları.
- 3. yüz: kömür kart, "Bizi takip edin" + Instagram karekodu (@gopfenbilimleripremium, okutma testi geçti).
- 4. yüz (çekme oyuklu): oyuğun altında web + telefon.
- Kapak ön yarısı: kömür kart + ters yatay logo; arka yarısı: örnekteki gibi ters basılmış renkli yatay logo. Kanatlar/dil sade krem.
- Krem zemin bıçak hattının 3 mm dışına taşar. Yazılar yüz kırımlarına en az ~8 mm (4. yüzde oyuk ile kırım arası 18 mm olduğu için web satırı ~6-7 mm).
- Bıçak: magenta (kesim), yeşil (kırım) — şablondaki renklerle.

## Bloknot sayfası (85x85 mm, 79x79 net + 3 mm taşma)
- Üstte kömür bant + hardal çizgi: ters yatay logo, sağda "Hedefe giden yolda / premium eğitim / 0535 103 61 65 / gopfenbilimleri.com". Yazı alanı beyaz.
- v2 (19 Aralık): telefon eklendi; bant 14,6 → 17,6 mm (görünen) büyütüldü, logo ve sağ blok bantta dikey ortalı (sağ blok üst/alt 3,2 mm).

## Çıktılar (`cikti/`)
- `GOP_kup_blok_kutu_baski.pdf` (bıçaklı), `GOP_kup_blok_kutu_baski_bicaksiz.pdf`, `GOP_kup_blok_kutu_bicak.svg`
- `GOP_kup_blok_sayfa_baski.pdf`
- Önizleme PNG'leri. PDF'lerde raster yok, tamamen vektör, Urbanist gömülü. Renkler RGB; matbaa CMYK'ya çevirir.
- Üretim: `NODE_PATH=<playwright-core + @fontsource/urbanist> node kaynak/kup.js`.
